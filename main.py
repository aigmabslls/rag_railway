"""
RAG Pipeline — Structure-Aware Recursive Chunking + FAQ Support
Deployed on Railway with Groq as LLM backend and FastAPI as web server.

Strategy:
  - Technical docs: recursive markdown-heading chunker
  - FAQ files: Q+A pair chunker (each Q+A = one self-contained chunk)
  - Catalog: JSON-based structured filter + LLM ranking (no embedding needed)
"""
import os
import re
import sys
import json
import time
import glob
import shutil
import hashlib
import pickle
from pathlib import Path
from typing import Optional
from contextlib import asynccontextmanager

try:
    import numpy as np
    from groq import Groq
    from sentence_transformers import SentenceTransformer
    import faiss
    from fastapi import FastAPI, HTTPException
    from pydantic import BaseModel
    import uvicorn
except ImportError as e:
    print(f"Missing dependency: {e}")
    print("\nRun: pip install groq sentence-transformers faiss-cpu fastapi uvicorn pypdf2 numpy")
    sys.exit(1)

try:
    import PyPDF2
except ImportError:
    PyPDF2 = None


# ─── Config ───────────────────────────────────────────────────────────────────

VOLUME_PATH  = Path(os.environ.get("VOLUME_PATH", "/dataset"))
CATALOG_PATH = VOLUME_PATH / "catalog.json"

def load_catalog():
    if CATALOG_PATH.exists():
        with open(CATALOG_PATH) as f:
            data = json.load(f)
        return data["catalog"], data["metadata"]
    return [], {}

CONFIG = {
    "groq_api_key": os.environ.get("groq_API"),
    "groq_model":   os.environ.get("GROQ_MODEL", "llama-3.1-8b-instant"),
    "embed_model":  "all-MiniLM-L6-v2",
    "docs_dir":     str(VOLUME_PATH),
    "index_path":   str(VOLUME_PATH / "index"),

    "chunk_min_chars": 150,
    "chunk_max_chars": 2500,
    "chunk_overlap":   100,
    "faq_max_chars":   1200,
    "faq_min_chars":   50,

    "top_k":       3,
    "temperature": 0.2,
    "max_tokens":  1500,
}


# ─── Split Patterns (technical docs) ──────────────────────────────────────────

_SPLIT_PATTERNS = [
    r"\n(?=#{1,4} )",
    r"\n{2,}",
    r"(?<=[.!?])\s+(?=[A-Z])",
]


# ═══════════════════════════════════════════════════════════════════════════════
# VOLUME BOOTSTRAP
# On first deploy the volume is empty — copy bundled dataset into it.
# ═══════════════════════════════════════════════════════════════════════════════

def bootstrap_volume():
    VOLUME_PATH.mkdir(parents=True, exist_ok=True)
    has_docs = (
        any(VOLUME_PATH.glob("**/*.md"))
        or any(VOLUME_PATH.glob("**/*.pdf"))
        or any(VOLUME_PATH.glob("**/*.txt"))
    )
    if not has_docs:
        bundled = Path("./dataset")
        if bundled.exists():
            print(f"[bootstrap] Volume empty — copying bundled dataset to {VOLUME_PATH}")
            shutil.copytree(bundled, VOLUME_PATH, dirs_exist_ok=True)
            print("[bootstrap] Done.")
        else:
            print("[bootstrap] WARNING: no bundled ./dataset folder found either.")


# ═══════════════════════════════════════════════════════════════════════════════
# CHUNKING LAYER
# ═══════════════════════════════════════════════════════════════════════════════

def _fixed_window_split(text: str, max_chars: int, overlap: int) -> list[str]:
    chunks, start = [], 0
    while start < len(text):
        end = start + max_chars
        chunks.append(text[start:end].strip())
        start += max_chars - overlap
    return [c for c in chunks if c]


def _recursive_split(text: str, patterns: list[str], max_chars: int, overlap: int) -> list[str]:
    if len(text) <= max_chars:
        return [text]
    if not patterns:
        return _fixed_window_split(text, max_chars, overlap)
    pattern = patterns[0]
    pieces  = re.split(pattern, text)
    result  = []
    for piece in pieces:
        piece = piece.strip()
        if not piece:
            continue
        if len(piece) <= max_chars:
            result.append(piece)
        else:
            result.extend(_recursive_split(piece, patterns[1:], max_chars, overlap))
    return result


def _attach_parent_heading(chunks: list[str]) -> list[str]:
    enriched, heading_stack = [], []
    for chunk in chunks:
        first_line = chunk.split("\n")[0].strip()
        if re.match(r"^#{1,4} ", first_line):
            level = len(first_line) - len(first_line.lstrip("#"))
            heading_stack = [h for h in heading_stack if len(h) - len(h.lstrip("#")) < level]
            heading_stack.append(first_line)
            enriched.append(chunk)
        else:
            if heading_stack:
                enriched.append(heading_stack[-1] + "\n\n" + chunk)
            else:
                enriched.append(chunk)
    return enriched


def chunk_text(text: str,
               min_chars: int = CONFIG["chunk_min_chars"],
               max_chars: int = CONFIG["chunk_max_chars"],
               overlap:   int = CONFIG["chunk_overlap"]) -> list[str]:
    raw_chunks = _recursive_split(text.strip(), _SPLIT_PATTERNS, max_chars, overlap)
    enriched   = _attach_parent_heading(raw_chunks)
    return [c for c in enriched if len(c) >= min_chars]


def is_faq_file(path: str) -> bool:
    if "faq" in Path(path).name.lower():
        return True
    try:
        with open(path, "r", encoding="utf-8") as f:
            head = f.read(1000)
        return len(re.findall(r"^# .+\?", head, re.MULTILINE)) >= 2
    except Exception:
        return False


def chunk_faq(text: str,
              min_chars: int = CONFIG["faq_min_chars"],
              max_chars: int = CONFIG["faq_max_chars"]) -> list[str]:
    chunks, current_q, current_a = [], None, []

    def _flush(q, a_lines):
        if not q or not a_lines:
            return
        answer   = " ".join(a_lines).strip()
        qa_chunk = f"Q: {q}\nA: {answer}"
        if len(qa_chunk) <= max_chars:
            if len(qa_chunk) >= min_chars:
                chunks.append(qa_chunk)
        else:
            paragraphs = re.split(r"\n{2,}", answer)
            buffer = ""
            for para in paragraphs:
                candidate = f"Q: {q}\nA: {buffer} {para}".strip()
                if len(candidate) <= max_chars:
                    buffer = (buffer + " " + para).strip()
                else:
                    if buffer and len(f"Q: {q}\nA: {buffer}") >= min_chars:
                        chunks.append(f"Q: {q}\nA: {buffer}")
                    buffer = para
            if buffer and len(f"Q: {q}\nA: {buffer}") >= min_chars:
                chunks.append(f"Q: {q}\nA: {buffer}")

    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        if line.startswith("# ") and not line.startswith("## "):
            _flush(current_q, current_a)
            current_q, current_a = line[2:].strip(), []
        elif line.startswith("## "):
            current_a.append("\n" + line[3:].strip() + ":")
        elif line.startswith("### "):
            current_a.append(line[4:].strip() + ":")
        elif re.match(r"^[-*•]\s+", line):
            current_a.append(re.sub(r"^[-*•]\s+", "", line))
        elif re.match(r"^\d+\.\s+", line):
            current_a.append(re.sub(r"^\d+\.\s+", "", line))
        else:
            current_a.append(line)

    _flush(current_q, current_a)
    return chunks


# ═══════════════════════════════════════════════════════════════════════════════
# DOCUMENT LOADERS
# ═══════════════════════════════════════════════════════════════════════════════

def load_txt(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def load_pdf(path: str) -> str:
    if PyPDF2 is None:
        print(f"[warn] PyPDF2 not installed; skipping {path}")
        return ""
    text = []
    with open(path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text.append(page.extract_text() or "")
    return "\n".join(text)

def load_md(path: str) -> str:
    return load_txt(path)

LOADERS = {".txt": load_txt, ".pdf": load_pdf, ".md": load_md, ".py": load_txt}

def load_document(path: str) -> Optional[str]:
    ext    = Path(path).suffix.lower()
    loader = LOADERS.get(ext)
    if loader:
        try:
            return loader(path)
        except Exception as e:
            print(f"[error] loading {path}: {e}")
    return None


# ═══════════════════════════════════════════════════════════════════════════════
# VECTOR STORE
# ═══════════════════════════════════════════════════════════════════════════════

class VectorStore:
    def __init__(self, index_path: str, embed_model_name: str):
        self.index_path  = Path(index_path)
        self.index_path.mkdir(parents=True, exist_ok=True)
        self.faiss_path  = self.index_path / "index.faiss"
        self.chunks_path = self.index_path / "chunks.pkl"
        self.hash_path   = self.index_path / "hashes.json"

        print(f"[store] Loading embedding model: {embed_model_name}")
        self.embedder = SentenceTransformer(embed_model_name)
        self.dim      = self.embedder.get_sentence_embedding_dimension()

        self.index  = None
        self.chunks = []
        self.hashes = {}
        self._load()

    def _load(self):
        if self.faiss_path.exists() and self.chunks_path.exists():
            self.index = faiss.read_index(str(self.faiss_path))
            with open(self.chunks_path, "rb") as f:
                self.chunks = pickle.load(f)
            if self.hash_path.exists():
                with open(self.hash_path) as f:
                    self.hashes = json.load(f)
            print(f"[store] Loaded existing index: {len(self.chunks)} chunks")
        else:
            self.index = faiss.IndexFlatIP(self.dim)
            print("[store] Fresh index created.")

    def _save(self):
        faiss.write_index(self.index, str(self.faiss_path))
        with open(self.chunks_path, "wb") as f:
            pickle.dump(self.chunks, f)
        with open(self.hash_path, "w") as f:
            json.dump(self.hashes, f)

    def _file_hash(self, path: str) -> str:
        h = hashlib.md5()
        with open(path, "rb") as f:
            for block in iter(lambda: f.read(65536), b""):
                h.update(block)
        return h.hexdigest()

    def add_documents(self, docs_dir: str):
        docs_dir  = Path(docs_dir)
        all_files = []
        for ext in LOADERS:
            all_files.extend(glob.glob(str(docs_dir / f"**/*{ext}"), recursive=True))
        all_files = [f for f in all_files if Path(f).name != "catalog.json"]

        if not all_files:
            print(f"[store] No supported documents found in {docs_dir}")
            return

        new_chunks, updated = [], False

        for path in all_files:
            fhash = self._file_hash(path)
            if self.hashes.get(path) == fhash:
                print(f"  [skip] {Path(path).name} (unchanged)")
                continue
            print(f"  [index] {Path(path).name}")
            text = load_document(path)
            if not text or not text.strip():
                continue
            if is_faq_file(path):
                chunks   = chunk_faq(text, min_chars=CONFIG["faq_min_chars"], max_chars=CONFIG["faq_max_chars"])
                strategy = "FAQ Q+A pairs"
            else:
                chunks   = chunk_text(text, min_chars=CONFIG["chunk_min_chars"], max_chars=CONFIG["chunk_max_chars"], overlap=CONFIG["chunk_overlap"])
                strategy = "subsection chunks"
            print(f"    → {len(chunks)} {strategy}")
            for i, chunk in enumerate(chunks):
                first_line = chunk.split("\n")[0].strip()
                heading    = first_line if re.match(r"^#{1,4} |^Q: ", first_line) else "(no heading)"
                new_chunks.append({
                    "text":       chunk,
                    "source":     str(path),
                    "chunk_id":   i,
                    "heading":    heading,
                    "chunk_type": "faq" if is_faq_file(path) else "doc",
                })
            self.hashes[path] = fhash
            updated = True

        if not updated:
            print("[store] All documents up to date.")
            return

        if new_chunks:
            print(f"[store] Embedding {len(new_chunks)} chunks...")
            texts      = [c["text"] for c in new_chunks]
            embeddings = self.embedder.encode(texts, batch_size=32, show_progress_bar=True, normalize_embeddings=True)
            self.index.add(np.array(embeddings, dtype=np.float32))
            self.chunks.extend(new_chunks)
            self._save()
            print(f"[store] Index updated: {len(self.chunks)} total chunks")

    def search(self, query: str, top_k: int = 3) -> list[dict]:
        if self.index.ntotal == 0:
            return []
        q_emb = self.embedder.encode([query], normalize_embeddings=True)
        scores, indices = self.index.search(np.array(q_emb, dtype=np.float32), top_k)
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if 0 <= idx < len(self.chunks):
                chunk          = self.chunks[idx].copy()
                chunk["score"] = float(score)
                results.append(chunk)
        return sorted(results, key=lambda x: x["score"], reverse=True)


# ═══════════════════════════════════════════════════════════════════════════════
# RAG PIPELINE
# ═══════════════════════════════════════════════════════════════════════════════

class RAGPipeline:
    def __init__(self, config: dict):
        self.config = config
        self.store  = VectorStore(config["index_path"], config["embed_model"])
        self.client = Groq(api_key=config["groq_api_key"])
        print("[pipeline] Groq client ready.")

    def _call_llm(self, prompt: str, **kwargs) -> dict:
        response = self.client.chat.completions.create(
            model       = self.config["groq_model"],
            messages    = [{"role": "user", "content": prompt}],
            max_tokens  = kwargs.get("max_tokens", self.config["max_tokens"]),
            temperature = kwargs.get("temperature", self.config["temperature"]),
        )
        # return shape matches old llama.cpp response so nothing else needs to change
        return {"choices": [{"text": response.choices[0].message.content}]}

    def index_documents(self):
        self.store.add_documents(self.config["docs_dir"])

    def _build_prompt(self, query: str, context_chunks: list[dict]) -> str:
        context_parts = []
        for i, chunk in enumerate(context_chunks, 1):
            source     = Path(chunk["source"]).name
            heading    = chunk.get("heading", "")
            score      = chunk.get("score", 0)
            chunk_type = chunk.get("chunk_type", "doc")
            type_label = {"faq": "FAQ", "catalog": "CATALOG", "doc": "DOC"}.get(chunk_type, "DOC")
            context_parts.append(
                f"[Source {i} | {type_label} | {source} | {heading} | Relevance: {score:.2f}]\n"
                f"{chunk['text'].strip()}"
            )
        context = "\n\n---\n\n".join(context_parts)
        return (
            "<|begin_of_text|>"
            "<|start_header_id|>system<|end_header_id|>\n\n"
            "You are a precise and factual assistant for wind energy and turbine systems.\n\n"
            "You will receive retrieved passages from multiple sources such as:\n"
            "- technical documents\n- manuals\n- FAQ files\n- turbine catalogs\n- structured JSON data\n\n"
            "Rules:\n"
            "- ALWAYS answer in Indonesian (Bahasa Indonesia).\n"
            "- Use ALL retrieved passages that are relevant to the question.\n"
            "- FAQ, DOC, and CATALOG labels are only metadata labels.\n"
            "- Do NOT prioritize one source type over another automatically.\n"
            "- Combine information across multiple chunks when needed.\n"
            "- If multiple chunks contain complementary information, synthesize them into one coherent answer.\n"
            "- Use catalog data together with document explanations when relevant.\n"
            "- If the retrieved passages do not contain the answer, say:\n"
            "  'Maaf, informasi tidak ditemukan dalam dokumen referensi.'\n"
            "- Do not use outside knowledge beyond the retrieved passages.\n"
            "- Keep answers concise, factual, and directly relevant to the question.\n"
            "<|eot_id|>"
            "<|start_header_id|>user<|end_header_id|>\n\n"
            "=== Retrieved passages ===\n\n"
            f"{context}\n\n"
            "=== End of passages ===\n\n"
            f"Question: {query}"
            "<|eot_id|>"
            "<|start_header_id|>assistant<|end_header_id|>\n\n"
        )

    def query(self, question: str) -> dict:
        chunks = self.store.search(question, top_k=self.config["top_k"])
        if not chunks:
            return {"answer": "No documents indexed yet.", "sources": [], "chunks": []}
        prompt   = self._build_prompt(question, chunks)
        t0       = time.time()
        response = self._call_llm(prompt, max_tokens=self.config["max_tokens"], temperature=self.config["temperature"])
        elapsed  = time.time() - t0
        answer   = response["choices"][0]["text"].strip()
        sources  = list({c["source"] for c in chunks})
        return {"answer": answer, "sources": sources, "chunks": chunks, "elapsed": round(elapsed, 2)}

    def recommend(self, user_description: str, catalog: list[dict]) -> dict:
        extract_prompt = (
            "<|begin_of_text|>"
            "<|start_header_id|>system<|end_header_id|>\n\n"
            "Extract wind turbine site requirements from the user description. "
            "Return ONLY valid JSON, no explanation, no markdown.\n"
            "Schema: {\"segment\": \"onshore|offshore|null\", "
            "\"min_power_kw\": null, \"max_power_kw\": null, "
            "\"wind_class\": null, \"temp_min_c\": null, \"temp_max_c\": null, "
            "\"max_hub_height_m\": null, \"min_rotor_diameter_m\": null}"
            "<|eot_id|>"
            "<|start_header_id|>user<|end_header_id|>\n\n"
            f"{user_description}"
            "<|eot_id|>"
            "<|start_header_id|>assistant<|end_header_id|>\n\n"
        )
        raw = self._call_llm(extract_prompt, max_tokens=300, temperature=0.0)["choices"][0]["text"].strip()
        try:
            reqs = json.loads(raw)
        except json.JSONDecodeError:
            match = re.search(r"\{.*\}", raw, re.DOTALL)
            reqs  = json.loads(match.group()) if match else {}

        candidates = []
        for t in catalog:
            if reqs.get("segment") and t["segment"] != reqs["segment"]:
                continue
            if reqs.get("min_power_kw") and t["rated_power_kw"] < reqs["min_power_kw"]:
                continue
            if reqs.get("max_power_kw") and t["rated_power_kw"] > reqs["max_power_kw"]:
                continue
            if reqs.get("temp_min_c") and t["temp_min_c"] and t["temp_min_c"] > reqs["temp_min_c"]:
                continue
            if reqs.get("wind_class"):
                wc = reqs["wind_class"]
                if t["wind_class"] and not any(wc in w for w in t["wind_class"]):
                    continue
            candidates.append(t)
        if not candidates:
            candidates = catalog[:5]

        catalog_summary = json.dumps(
            [{"id": t["id"], "model": t["model"], "manufacturer": t["manufacturer"],
              "rated_power_kw": t["rated_power_kw"], "wind_class": t["wind_class"],
              "rotor_diameter_m": t["rotor_diameter_m"], "temp_min_c": t["temp_min_c"],
              "hub_heights_m": t["hub_heights_m"], "segment": t["segment"]}
             for t in candidates[:8]], indent=2)

        rank_prompt = (
            "<|begin_of_text|>"
            "<|start_header_id|>system<|end_header_id|>\n\n"
            "You are a wind turbine selection advisor. "
            "Rank the candidate turbines for the user's site and explain WHY each fits. "
            "Be specific — mention power, rotor size, wind class, temperature. "
            "Answer in Indonesian (Bahasa Indonesia)."
            "<|eot_id|>"
            "<|start_header_id|>user<|end_header_id|>\n\n"
            f"User site description:\n{user_description}\n\n"
            f"Extracted requirements:\n{json.dumps(reqs, indent=2)}\n\n"
            f"Candidate turbines:\n{catalog_summary}"
            "<|eot_id|>"
            "<|start_header_id|>assistant<|end_header_id|>\n\n"
        )
        answer = self._call_llm(rank_prompt, max_tokens=1000, temperature=0.2)["choices"][0]["text"].strip()
        return {"requirements": reqs, "candidates": candidates, "recommendation": answer}


# ═══════════════════════════════════════════════════════════════════════════════
# FASTAPI
# ═══════════════════════════════════════════════════════════════════════════════

class QueryRequest(BaseModel):
    question: str

class RecommendRequest(BaseModel):
    description: str

rag: Optional[RAGPipeline] = None
catalog: list = []

@asynccontextmanager
async def lifespan(app: FastAPI):
    global rag, catalog
    bootstrap_volume()
    catalog, _ = load_catalog()
    rag = RAGPipeline(CONFIG)
    rag.index_documents()
    print("[app] Ready.")
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/health")
def health():
    return {
        "status": "ok",
        "chunks": len(rag.store.chunks) if rag else 0,
        "catalog_items": len(catalog),
    }

@app.post("/query")
def query(req: QueryRequest):
    if not rag:
        raise HTTPException(503, "Pipeline not ready")
    return rag.query(req.question)

@app.post("/recommend")
def recommend(req: RecommendRequest):
    if not rag:
        raise HTTPException(503, "Pipeline not ready")
    return rag.recommend(req.description, catalog)

@app.post("/reindex")
def reindex():
    if not rag:
        raise HTTPException(503, "Pipeline not ready")
    for fname in ["index.faiss", "chunks.pkl", "hashes.json"]:
        p = Path(CONFIG["index_path"]) / fname
        if p.exists():
            p.unlink()
    rag.store._load()
    rag.index_documents()
    return {"status": "reindexed", "chunks": len(rag.store.chunks)}


# ═══════════════════════════════════════════════════════════════════════════════
# ENTRY POINT
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)