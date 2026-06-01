# Chapter 3 SITING OF MONITORING SYSTEMS

The main objective of a siting program is to identify potentially windy areas that also possess other desirable qualities of a wind energy development site. There are three steps in the siting effort:

* Identification of potential wind development areas;
* Inspection and ranking of candidate sites; and
* Selection of actual tower location(s) within the candidate sites.

Since the initial analysis region can be quite large, such as a utility service territory or even an entire state, the siting process should be designed so it efficiently focuses on the most suitable areas.

The next two sections discuss several industry accepted siting techniques and tools. These include the use of existing wind data and the analysis of topographic maps. The final three sections outline steps to be taken following initial site identification. These include site surveys, choosing an appropriate tower location, and obtaining necessary permits before the tower is installed.

The following documents contain more detailed discussions of general siting techniques:

* Recommended Practice for the Siting of Wind Energy Conversion Systems
* Siting Guidelines for Utility Application of Wind Turbines
* The Meteorological Aspects of Siting Large Wind Turbines
* A Siting Handbook for Small Wind Energy Conversion Systems

See Appendix B for ordering information.

## 3.1 USE OF WIND DATA SOURCES

Wind data are useful in the early stage of the siting process. These data represent records of actual wind conditions, so they must be evaluated before the windiest areas of a particular region are sought. Unfortunately, most historical wind data were not collected for wind energy assessment purposes. Thus the results often represent the mean conditions near population centers in relatively flat terrain or low elevation areas. Their primary benefit to the analyst, therefore, is to provide a general description of the wind resource within the analysis area, not to pinpoint the windiest locales.

Common sources of wind information include the National Climatic Data Center (which archives weather data from all National Weather Service stations), universities, air quality monitoring networks, electric utilities, the U.S. Forest Service, and various other government and private organizations. Wind information from many of these sources has been synthesized by the Pacific Northwest Laboratory on behalf of the U.S. Department of Energy. You should contact several data sources, as no one particular organization likely possesses full data coverage for the area(s) of interest or provide all statistics used in the wind resource characterization. For example, wind shear data are generally not available from National Weather Service stations because these stations do not use multi-level towers. A better source of information in this instance may be a utility’s air quality monitoring tower if it is in a representative location.

## A. Regional Wind Resource Data

Regional wind resource estimates can be obtained from the Wind Energy Resource Atlas of the United States. The atlas integrated pre-1979 wind measurements with topography and landform characteristics to arrive at its wind resource estimates. Data from approximately 270 post-1979 sites, including nearly 200 that were instrumented specifically for wind energy purposes, were used to verify or update the original wind resource values. The updated wind resource values are depicted on gridded maps, 1/4° latitude by 1/3° longitude resolution for the 48 contiguous states. Different resolutions were used for Alaska, Hawaii, and the U.S. territories. Estimates of the wind resource are expressed in wind power classes ranging from Class 1 to Class 7, with each class representing a range of mean wind power density or equivalent mean wind speed at specified heights above the ground. Table 3.1 defines the wind power classes in terms of the upper limits of mean wind power density and mean wind speed at 30 m (98 ft) and 50 m (164 ft) above ground level.

Grid cells designated as Class 4 or greater are generally considered to be suitable for most wind turbine applications. Class 3 areas are suitable for wind energy development using tall (e.g., 50 m hub height) turbines. Class 2 areas are marginal and Class 1 areas are unsuitable for wind energy development. The gridded wind resource estimates were not meant to address the variability in mean wind speed on a local scale but to indicate broad areas where a high wind resource is possible. Therefore, in approaching an area designated as Class 2, for example, the analyst should not rule out the possibility that it may contain smaller-scale features possessing a more energetic (Class 3 or greater) wind resource.

Certainty ratings were also generated for each grid cell to depict a confidence level in the wind resource estimate. The degree of certainty depends on the following three factors:

* The abundance and quality of wind data
* The complexity of the terrain
* The geographical variability of the wind resource.

The highest degree of confidence (rating 4) was assigned to grid cells containing abundant historical data and relatively simple terrain; the lowest certainty (rating 1) was assigned to data-sparse regions or those within complex terrain.

### Table 3.1 Classes of Wind Power Density

| Wind Power Class | 30 m (98 ft) Wind Power Density (W/m²) | 30 m (98 ft) Wind Speed m/s (mph) | 50 m (164 ft) Wind Power Density (W/m²) | 50 m (164 ft) Wind Speed m/s (mph) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | ≤ 160 | ≤ 5.1 (11.4) | ≤ 200 | ≤ 5.6 (12.5) |
| 2 | ≤ 240 | ≤ 5.9 (13.2) | ≤ 300 | ≤ 6.4 (14.3) |
| 3 | ≤ 320 | ≤ 6.5 (14.6) | ≤ 400 | ≤ 7.0 (15.7) |
| 4 | ≤ 400 | ≤ 7.0 (15.7) | ≤ 500 | ≤ 7.5 (16.8) |
| 5 | ≤ 480 | ≤ 7.4 (16.6) | ≤ 600 | ≤ 8.0 (17.9) |
| 6 | ≤ 640 | ≤ 8.2 (18.3) | ≤ 800 | ≤ 8.8 (19.7) |
| 7 | ≤ 1600 | ≤ 11.0 (24.7) | ≤ 2000 | ≤ 11.9 (26.6) |

## B. Site-Specific Wind Data

If you wish to closely examine wind data from selected stations, several attributes about the data should be determined including:

* Station location
* Local topography
* Anemometer height and exposure
* Type of observation (instantaneous or average)
* Duration of record.

Data are more representative of the surrounding area where the terrain is relatively flat. In complex terrain, the ability to reliably extrapolate the information beyond a station's immediate vicinity is limited. In recent decades, most airport measurements have been taken adjacent to the runways where the surrounding area is open and unobstructed. Measurements taken from rooftops may be unreliable due to the building’s influence on the wind flow and should be used with caution.

Typical airport anemometer heights are in the 6 m to 15 m (20-50 ft) range. When comparing data with other stations, all wind speed data should be extrapolated to a common reference height (e.g., 30 m or 40 m). Wind speeds can be adjusted to another height using the following form of the power law equation:

`v2 = v1 * (z2 / z1)^α`

where

`v2` = the unknown speed at height `z2`
`v1` = the known wind speed at the measurement height `z1`
`α` = the wind shear exponent.

As a first approximation, the wind shear exponent is often assigned a value of 0.143, known as the 1/7th power law, to predict wind profiles in a well-mixed atmosphere over flat, open terrain. However, higher exponent values are normally observed over vegetated surfaces and when wind speeds are light to moderate (i.e., under 7 m/s or 16 mph).

Referenced data sets should be at least one year in duration and possess consistent data for at least 90 percent of that period. A useful format is a time series of hourly wind speed and wind direction measurements, which can be analyzed for a number of user-specified wind characteristics. In many instances, wind data summaries will already be available, which eliminates the need to process the data.

## 3.2 TOPOGRAPHIC INDICATORS

The analysis of topographic maps is an effective means of streamlining the siting process. Maps on a 1:24,000 scale (1 in = 2,000 ft) available from the U.S. Geological Survey (USGS) are the best source of information for identifying suitable terrain features. The topographic screening should attempt to identify features that are likely to experience a greater mean wind speed than the general surroundings. This process is especially important for areas containing little or no relevant historical wind speed data . Features that are likely to be windier include:

* Ridges oriented perpendicular to the prevailing wind direction
* Highest elevations within a given area
* Locations where local winds can funnel.

Features to be avoided include areas immediately upwind and downwind of higher terrain, the lee side of ridges, and excessively sloped terrain. In each of these situations, increased turbulence may occur.

Topographic maps also provide the analyst with a preliminary look at other site attributes, including:

* Available land area
* Positions of existing roads and dwellings
* Land cover (e.g., forests)
* Political boundaries
* Parks
* Proximity to transmission lines.

Following the topographic screening, a preliminary ranking can be assigned to the list of candidate sites based on their estimated wind resource and overall development potential.

## 3.3 FIELD SURVEYS AND SITE RANKING

Visits should be conducted to all potentially suitable areas with the main goal of verifying site conditions. Items of importance include:

* Available land area
* Land use
* Location of obstructions
* Trees deformed by persistent strong winds (flagged trees)
* Accessibility into the site
* Potential impact on local aesthetics
* Cellular phone service reliability for data transfers
* Possible wind monitoring locations.

The evaluator should use a USGS topographic map of the area to note the presence or absence of the above site characteristics. A Global Positioning System (GPS) receiver should be used to record the location coordinates (latitude, longitude, elevation) of the sites. A video or still camera record is useful for future reference and presentation purposes. While at the site, the evaluator should determine the soil conditions so the proper anchor type can be chosen if a guyed meteorological tower is to be installed.

An updated ranking of all candidate sites should be developed following the site visits. This can be obtained by constructing a matrix that assigns a score to each siting criterion. For example, suppose the siting criteria are similar to the bulleted features listed above. The evaluator assigns a numerical score (e.g., 1 to 10) to every criterion for each site that was visited. If some criteria are more important than others, their scores can be weighted accordingly. The weighted scores are then summed and sorted by magnitude to reach a composite ranking.

Field visits also provide an opportunity to make personal contact with landowners. The program’s objectives can be presented and questions answered in a friendly face-to-face conversation. The landowners’ concerns and interest in the monitoring program or the prospects of a wind turbine project can also be assessed.

While wind turbines are increasingly becoming an accepted part of the landscape, the issues of aesthetics can still present real obstacles to any project. There is no universal or consistent view of what is or is not pleasing to the eye, so the evaluator must rely on his or her judgment based on the character of the land and the proximity of public viewing areas. It is in the project’s best interests to investigate this topic in-depth during the evaluation process. A detailed examination of this issue is beyond the scope of this handbook. For more information, refer to the bibliography.

## 3.4 TOWER PLACEMENT

Two important guidelines should be followed when choosing an exact location for the monitoring tower:

* Place the tower as far away as possible from local obstructions to the wind
* Select a location that is representative of the majority of the site.

Siting a tower near obstructions such as trees or buildings can adversely affect the analysis of the site's wind characteristics. Figure 3.1 illustrates the effects of an undisturbed airflow that encountering an obstruction. The presence of these features can alter the perceived magnitude of the site's overall wind resource, wind shear, and turbulence levels. As a rule, if sensors must be near an obstruction, they should be located at a horizontal distance no closer than 10 times the height of the obstruction in the prevailing wind direction.

## 3.5 LAND LEASING AND PERMITTING

Inquiries must always be made to determine whether permits are required before a tower is installed. Tilt-up towers usually fall into the category of temporary structures, so permitting requirements are generally minimal. Jurisdictions normally require a standard building permit, which should be displayed at the site during the installation period. Building permits can be acquired from the town clerk or directly from the town building inspector. Fees are usually $10-$100 range.

Formal lease agreements should be negotiated between the utility and the landowner to protect the parties involved. They should include:

* The tower location
* Total area required for monitoring
* Duration of monitoring period
* Liability
* Insurance
* Title to data and equipment
* Access to premises
* Payment schedule.