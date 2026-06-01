# Chapter 9 DATA VALIDATION, PROCESSING, AND REPORTING 

After the field data are collected and transferred to your office computing environment, the next steps are to validate and process data, and generate reports . The sequence and roles of these steps are as follows :

*   Raw Data Files 
*   Develop Data Validation Routines 
*   General System and Measured Parameter Checks 
    *   Range tests 
    *   Relational tests 
    *   Trend tests 
*   Fine-tune Routines with Experience 
*   Validate Data 
    *   Subject all data to validation 
    *   Print validation report of suspect values 
    *   Manually reconcile suspect values 
    *   Insert validation codes 
    *   Alert site operator to suspected measurement problems 
*   Create Valid Data Files 
*   Process Data and Generate Reports 

Data validation is defined as the inspection of all the collected data for completeness and reasonableness, and the elimination of erroneous values . This step transforms raw data into validated data, which are then processed to produce summary reports for analysis . This step is also crucial to maintaining high rates of data completeness; therefore, data must be validated as soon as possible, within one to two days after transfer. The sooner the site operator is notified of a potential measurement problem, the lower the risk of data loss .

## 9.1 DATA VALIDATION METHODS 

Data can be validated either manually or automatically (computer-based) . The latter is preferred for power and speed, although some manual review will always be required . Validation software may be purchased, created in-house using spreadsheet programs like Microsoft Excel, Quatro Pro, or Lotus 123, or adapted from other utility projects . Spreadsheet programs are advantageous as they can also process data and generate reports, typically requiring an ASCII file format .

There are essentially two parts to data validation: data screening and data verification .

*   Data Screening: The first part uses validation routines or algorithms to screen all data for suspect (questionable and erroneous) values . A suspect value deserves scrutiny but is not necessarily erroneous, such as an unusually high wind speed from a thunderstorm . This results in a data validation report listing suspect values and the failed routines .
*   Data Verification: The second part requires a case-by-case decision to retain, reject, or replace suspect values with redundant valid values . This requires judgment by a qualified person familiar with the equipment and local meteorology .

Limitations of data validation include the inability to catch all subtle errors, such as an intermittently loose wire . Properly exercising quality assurance components reduces the chances of data problems . To preserve original data, always apply validation steps to a copy of the raw data set .

### A. Validation Routines 

Validation routines screen parameters before they are archived and used for analysis .

1. General System Checks 
*   Data Records: The number of data fields must equal the expected parameters per record .
*   Time Sequence: Checks for missing sequential data values based on time and date stamps .

2. Measured Parameter Checks 
These consist of range, relational, and trend tests .

*   Range Tests: Compare data to upper and lower limiting values . For example, average wind speeds typically range from 0 to 25 m/s . Negative values indicate problems, while high speeds should be verified . Limits should be fine-tuned with experience and adjusted seasonally .

Table 9.1 Sample Range Test Criteria 

| Parameter | Validation Criteria |
| :--- | :--- |
| Wind Speed: Horizontal | |
| Average | `offset < Avg. < 25 m/s` |
| Standard Deviation | `0 < Std. Dev. < 3 m/s` |
| Maximum Gust | `offset < Max. < 30 m/s` |
| Wind Direction | |
| Average | `0° < Avg. ≤ 360°` |
| Standard Deviation | `3° < Std. Dev. < 75°` |
| Maximum Gust | `0° < Max. ≤ 360°` |
| Temperature (Summer) | `5°C < Avg. < 40°C` |
| Solar Radiation (Optional) | `offset ≤ Avg. < 1100 W/m²` |
| Wind Speed: Vertical | |
| Average (F/C) | `offset < Avg. < ± (2/4) m/s` |
| Standard Deviation | `offset < Std. Dev. < ± (1/2) m/s` |
| Maximum Gust | `offset < Max. < ± (3/6) m/s` |
| Barometric Pressure | `94 kPa < Avg. < 106 kPa` |
| ∆T (Optional) | `> 1.0° C (Day); < -1.0° C (Night)` |

*   Relational Tests: Based on expected physical relationships between parameters . For example, verifying that wind speeds at 40 m are generally higher than at 25 m .

Table 9.2 Sample Relational Test Criteria 

| Parameter | Validation Criteria |
| :--- | :--- |
| Wind Speed: Horizontal | |
| Max Gust vs. Average | `Max Gust ≤ 2.5 * Avg.` |
| 40 m/25 m Average ∆ | `≤ 2.0 m/s` |
| 40 m/10 m Average ∆ | `≤ 4 m/s` |
| Wind Speed: Redundant | |
| Average ∆ | `≤ 0.5 m/s` |
| Wind Direction | |
| 40 m/25 m Average ∆ | `≤ 20°` |

*   Trend Tests: Based on the rate of change over time, such as an air temperature change greater than 5°C in one hour .

Table 9.3 Sample Trend Test Criteria

| Parameter | Validation Criteria |
| :--- | :--- |
| Wind Speed Average | `1 Hour Change < 5.0 m/s` |
| Temperature Average | `1 Hour Change ≤ 5°C` |
| Barometric Pressure | `3 Hour Change ≤ 1 kPa` |
| ∆ Temperature | `3 Hour Change Changes sign twice` |

### B. Treatment of Suspect and Missing Data 

Guidelines for handling suspect data include :
1. Generate a validation report listing values, timestamps, and failed criteria.
2. Have a qualified person examine data; replace invalid data with a validation code.
3. Use redundant sensor data if available and valid.
4. Maintain a Site Data Validation Log including file names, parameters, codes, and sources of substitution.

Important: Maintain raw and validated files separately using extensions like `.raw` and `.ver`.

Table 9.4 Sample Validation Codes 

| Code | Rejection Criteria |
| :--- | :--- |
| -990 | Unknown event |
| -991 | Icing or wet snow event |
| -992 | Static voltage discharge |
| -993 | Wind shading from tower |
| -997 | Equipment malfunction |
| -999 | Missing data |

### C. Data Recovery

Defined as valid records collected versus those possible :
`Data Recovery Rate = (Data Records Collected / Data Records Possible) * 100` 

## 9.2 DATA PROCESSING AND REPORTING

This involves performing calculations and binning data into subsets for reports like summary tables and performance graphs . Hourly averages are standard, but care must be taken to exclude flagged `-900` series codes from calculations .

Table 9.5 Sample Monthly Data Reporting 

| Report Products | Presentation | Reporting Heights |
| :--- | :--- | :--- |
| Mean hourly diurnal wind speed | Graph/Table | All |
| Joint wind speed/direction frequency | Table | All |
| Mean hourly wind shear | Graph/Table | Between all heights |
| Mean turbulence intensity | Graph/Table | All |
| Wind rose | Graph | All |
| Mean hourly wind power density | Graph/Table | All |

### Parameters and Calculations

1.  Vertical wind shear exponent (α):
    `α = Log10(v2 / v1) / Log10(z2 / z1)` 
2.  Turbulence intensity (TI):
    `TI = σ / V` (where `σ` is standard deviation and `V` is mean speed) 
3.  Wind power density (WPD):
    `WPD = 1/(2n) * Σ (ρ * vi³)` 
    *WPD must be calculated using all individual values in an interval, not a single long-term average, to avoid underestimating power (up to 34% difference)*.
4.  Air Density (ρ):
    `ρ = P / (R * T)` or estimated by elevation: `ρ = (353.05 / T) * exp(-0.034 * z / T)`

## 9.3 QUALITY ASSURANCE REPORTING

Periodic reports (monthly or quarterly) should address :
*   Dates of site visits and activities.
*   Monitoring problems and corrective actions.
*   Equipment calibration records.
*   Data validation findings.
*   Data recovery rate.