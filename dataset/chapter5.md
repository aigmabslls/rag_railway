# Chapter 5 MONITORING STATION INSTRUMENTATION

The instrumentation used in a wind resource assessment program should meet all your data monitoring objectives . For example, the equipment should reliably measure the selected parameters at the prescribed heights for the full monitoring duration and at the specified levels of data recovery and accuracy. It should also be tailored to the environment of the intended location (e.g., weather extremes, dust, salt) and the remoteness (i.e., whether data will be retrieved manually or via communication link). The equipment should also be proven, affordable, and user-friendly. Complete monitoring systems can be purchased from a single vendor or components combined from different ones (see Appendix A).

This chapter describes the instrumentation components of a wind resource monitoring station . It provides details on a station's major components (sensors, tower, and data logger) as well as the peripheral parts such as power supplies, wiring, earth grounding, data storage devices, software, and communication systems . All guidelines are consistent with accepted industry standards for *meteorological monitoring (see `AWEA Standard 8.1 - 1986`: Standard Procedures for Meteorological Measurements at a Potential Wind Turbine Site).

## 5.1 BASIC SENSORS
Meteorological sensors are designed to monitor specific environmental parameters . This section describes instruments for measuring wind speed, wind direction, and air temperature . Table 5.1 lists the nominal specifications for these sensors .

A. Wind Speed
Cup or propeller anemometers are the sensor types most commonly used for the measurement of near-horizontal wind speed .

1. Cup anemometer: This instrument consists of a cup assembly (three or four cups) centrally connected to a vertical shaft for rotation . At least one cup always faces the oncoming wind . The aerodynamic shape of the cups converts wind pressure force to rotational torque . The cup rotation is nearly linearly proportional to the wind speed over a specified range . A transducer in the anemometer converts this rotational movement into an electrical signal, which is sent through a wire to a data logger . The data logger then uses known multiplier (or slope) and offset (or intercept) constants to calculate the actual wind speed .

2. Propeller anemometer: This instrument consists of a propeller (or prop) mounted on a horizontal shaft that is oriented into the wind through the use of a tail vane . The propeller anemometer also generates an electrical signal proportional to wind speed .

Although the two sensor types differ somewhat in their responsiveness to wind speed fluctuations, there is no clear advantage of one type over the other . In practice, the cup type is most commonly used for resource assessment .

Table 5.1 Specifications for Basic Sensors 

| Specification | Anemometer (Wind Speed) | Wind Vane (Wind Direction) | Temperature Probe |
| :--- | :--- | :--- | :--- |
| Measurement Range | 0 to 50 m/s | 0° to 360° (≤8° deadband) | -40° to 60°C |
| Starting Threshold | ≤1.0 m/s | ≤1.0 m/s | N/A |
| Distance Constant | ≤4.0 m | N/A | N/A |
| Operating Temperature Range | -40° to 60°C | -40° to 60°C | -40° to 60°C |
| Operating Humidity Range | 0% to 100% | 0% to 100% | 0% to 100% |
| System Error | ≤3% | ≤5° | ≤1°C |
| Recording Resolution | ≤0.1 m/s | ≤1° | ≤0.1°C |

When selecting an anemometer model, the following should be considered:

*   Intended Application: Anemometers intended for low wind speed applications, such as air pollution studies, are usually made from lightweight materials . These are probably not suited for very windy or icy environments .
*   Starting Threshold: This is the minimum wind speed at which the anemometer starts and maintains rotation . For wind resource assessment purposes, it is more important for the anemometer to survive a 25 m/s wind gust than to be responsive to winds under 1 m/s .
*   Distance Constant: This is the distance the air travels past the anemometer during the time it takes the cups or propeller to reach 63% of the equilibrium speed after a step change in wind speed . This is the “response time” of the anemometer to a change in wind speed . Longer distance constants are usually associated with heavier anemometers; inertia causes them to take longer to slow down when the wind decreases . Anemometers with larger distance constants may overestimate the wind speed .
*   Reliability and Maintenance: Wind sensors are mechanical and eventually wear out, although most have special long-life (two years +) bearings .

The most popular wind sensor for wind resource measurements is the `NRG Maximum #40` three-cup anemometer . It has demonstrated long-term reliability and calibration stability . The cup assembly is made of molded black polycarbonate plastic . The assembly is attached to a hardened beryllium copper shaft that uses modified Teflon bearings for rotation . This bearing assembly requires no maintenance and remains accurate for at least two years in most environments .

The use of redundant anemometers at a given height is recommended for minimizing the risk of wind speed data loss due to a failed primary sensor . Redundant sensors are situated to not interfere with the wind the primary sensor measures . The redundant sensor can also be used to provide substitution data when the primary sensor is in the wake of the tower (i.e., when the wind direction places the primary sensor directly downwind of the tower, resulting in erroneous data) . Generally, it will be less expensive to provide sensor redundancy than to conduct an unscheduled site visit to replace or repair a failed sensor .

At the onset of the measurement program, the measurements from the redundant sensor should be compared with the primary sensor in a side-by-side field comparison of sequential recorded values . This test will determine the difference in readings attributed to the instruments themselves . To ensure that the collected sample size is sufficient and representative of a broad range of wind speeds, the test period should last at least one week . The wind direction should be noted during this period so that values taken when either sensor is downwind of the tower are not included in the comparison . A least-squares regression analysis of the valid data values will provide slope and offset calibration constants for the redundant sensor .

B. Wind Direction
A wind vane is used to measure wind direction . The most familiar type uses a fin connected to a vertical shaft . The vane constantly seeks a position of force equilibrium by aligning itself into the wind . Most wind vanes use a potentiometer type transducer that outputs an electrical signal relative to the position of the vane . This electrical signal is transmitted via wire to a data logger and relates the vane's position to a known reference point (usually true north) . Therefore, the alignment (or orientation) of the wind vane to a specified reference point is important .

The data logger provides a known voltage across the entire potentiometer element and measures the voltage where the wiper arm contacts a conductive element . The ratio between these two voltages determines the position of the wind vane . This signal is interpreted by the data logger system, which uses the ratio (a known multiplier) and the offset (a known correction for any misalignment to the standard reference point) to calculate the actual wind direction . Electrically the linear potentiometer element does not cover a full 360° . This “open” area is the deadband of the wind vane . When the wiper arm is in this area, the output signal is random . Some manufacturers compensate for the deadband in their data logger software to prevent random signals . Therefore, the deadband area should not be aligned into or near the prevailing wind direction .

When choosing a wind vane, you should use the same selection criteria as for the anemometer . Pay particular attention to the size of the open deadband area of the potentiometer; this should not exceed 8° . The resolution of the wind vane is also important . Some divide a complete 360° rotation into 16, 22.5° segments . This resolution is too coarse for optimizing the layout of a wind turbine array .

A popular wind vane model is the `NRG 200P` because of its simple design and low maintenance requirements . It is a passive potentiometer constructed of thermoplastic and stainless steel components . Other models offer enhanced performance, such as higher sensitivities, but this comes at a much higher price usually not warranted by the program objectives .

C. Air Temperature
A typical ambient air temperature sensor is composed of three parts: the transducer, an interface device, and a radiation shield . The transducer contains a material element (usually nickel or platinum) with a relationship between its resistance and temperature . Thermistors, resistance thermal detectors (RTDs), and semiconductors are common element types recommended for use . The resistance value is measured by the data logger (or an interface device), which uses a known equation to calculate the actual air temperature . The transducer is housed within a radiation shield to protect it from direct solar radiation . A common radiation shield is the Gill type, multi-layer, passive shield .

## 5.2 OPTIONAL SENSORS
In addition to the required measurements, you may wish to include optional sensors for solar radiation, vertical wind speed, ∆T, and barometric pressure . Table 5.2 lists the nominal specifications for these sensors .

Table 5.2 Specifications for Optional Sensors

| Specification | Pyranometer (Solar Radiation) | W Anemometer (Vertical Wind Speed) | ∆T Sensors (Delta Temperature) | Barometer (Atmospheric Pressure) |
| :--- | :--- | :--- | :--- | :--- |
| Measurement Range | 0 to 1500 W/m2 | 0 to 50 m/s | -40 to 60°C | 94 to 106 kPa (sea level equivalent) |
| Starting Threshold | N/A | ≤1.0 m/s | N/A | N/A |
| Distance Constant | N/A | ≤4.0 m | N/A | N/A |
| Operating Temperature Range | -40 to 60°C | -40 to 60°C | -40 to 60°C | -40 to 60°C |
| Operating Humidity Range | 0 to 100% | 0 to 100% | 0 to 100% | 0 to 100% |
| System Accuracy | ≤5% | ≤3% | ≤0.1°C | ≤1 kPa |
| Recording Resolution | ≤1 W/m2 | ≤0.1 m/s | ≤0.01° | ≤0.2 kPa |

A. Global Solar Radiation
A pyranometer is used to measure global, or total, solar radiation, which combines direct sunlight and diffuse sky radiation . One common type uses a photodiode that generates a small voltage (millivolts) across a fixed resistance proportional to the amount of solar radiation (insolation) . The recommended pyranometer, the `LI-COR Model LI-200S`, is a photodiode sensor . Another common type uses a thermopile, a group of thermal sensors that react to radiant energy and produce a voltage proportional to temperature .

An output current is measured from both types by the data logger (or interface device), which uses a known multiplier and offset to calculate the global solar radiation . The current output is usually very small (microamps or less) . Normally, the measuring instrument will have a “dropping” resistor and an amplifier that conditions the signal to obtain adequate output range .

The pyranometer must be horizontally level in its final mounting position to measure accurately . It should be located above any obstructions or with its boom arm extending southward (in the Northern Hemisphere) to prevent or minimize any shading .

B. “W” Anemometer
The propeller anemometer is especially suited for measuring the vertical wind component . It consists of a propeller mounted on a fixed vertical arm . The sensor requires a transducer that can electrically relate both the rotational direction (indicative of upward or downward motion) and the speed of the propeller . This signal is usually a polarized DC voltage that is interpreted by the data logging system (or interface device) . The polarity indicates rotational direction; the magnitude indicates rotational speed . The data logger then uses a known multiplier and offset to calculate the actual vertical wind speed .

C. Delta Temperature Sensors
The parameter ∆T is used to determine atmospheric stability and is defined as the temperature difference between a matched pair of temperature sensing subsystems located at different heights . The sensor types previously cited are applicable and are usually tested over a specified range and matched by the manufacturer . Identical subsystems are required because of the inherent errors in the method and *equipment used. If you want to conform to the rigorous guidelines cited in the `EPA Quality Assurance Handbook (1989)`, the maximum allowable ∆T error is 0.003°C/m* . Using the monitoring configuration of 10 m and 40 m levels, the allowable error would be approximately 0.1°C, which is quite small . To minimize errors caused by environmental factors such as direct sunlight, both monitoring heights should use identical equipment (e.g., radiation shield, mounting hardware, etc.) so they similarly respond to the ambient conditions . When the difference between the two values is taken, both errors are about the same and cancel each other out in the equation . To reduce radiation errors during all conditions, a radiation shield that uses either forced (mechanical) or natural (passive) aspiration is required . To meet EPA guidelines, forced aspiration is normally required . You should consult with the data logger manufacturer to determine a compatible sensor type and model .

D. Barometric Pressure Sensors
A barometer measures atmospheric (barometric) pressure . Several barometric pressure sensors are commercially available . Most models use a piezoelectric transducer that provides a standard output to a data logger . This may require an external power source to operate properly . Again, consult with the data logger manufacturer to determine a compatible sensor model .

## 5.3 DATA LOGGERS
Data loggers (or data recorders) come in a variety of types and have evolved from simple strip chart recorders to integrated electronic on-board cards for personal computers . Many manufacturers offer complete data logging systems that include peripheral storage and data transfer devices .

Data loggers can be grouped by their method of data transfer, either in-field or remote . Those that feature remote phone modem or cellular phone data transfer capabilities allow you to obtain and inspect stored data without making frequent site visits . Section 5.5 provides detailed information on data transfer equipment options .

The data logger should be electronic and compatible with the sensor types, number of sensors, measurement parameters, and desired sampling and recording intervals . It should be mounted in a non-corrosive, water-tight, lockable electrical enclosure to protect itself and peripheral equipment from the environment and vandalism . It should also:

*   Be capable of storing data values in a serial format with corresponding time and date stamps 
*   Contribute negligible errors to the signals received from the sensors 
*   Have an internal data storage capacity of at least 40 days 
*   Operate in the same environmental extremes as those listed in Table 5.1 
*   Offer retrievable data storage media 
*   Operate on battery power .

A number of electronic data loggers that meet these criteria are commercially available . A vendor’s list is provided in Appendix A .

## 5.4 DATA STORAGE DEVICES
Every electronic data logger has some type of operating software that includes a small internal data buffer to temporarily store incremental (e.g., once per second) data . Internal algorithms use this buffer to calculate and record the desired data parameters . The data values are stored in one of two memory formats . Some data loggers have a fixed internal program that cannot be altered; others are user-interactive and can be programmed for a specific task . This program, and the data buffer, are usually stored in volatile memory . Their drawback is that they need a continuous power source to retain data . Data loggers that incorporate the use of internal backup batteries or use non-volatile memory are available . They are preferred because data cannot be lost due to low battery voltage .

A. Data Processing and Storage
Data processing and storage methods depend on the data logger chosen . A basic understanding of how the logger processes data is important with respect to data protection issues (refer to Chapter 8) . There are two commonly used formats for recording and storing data, ring memory and fill and stop .

*   Ring Memory: In this format, data archiving is continuous . However, once the available memory is filled to capacity, the newest data record is written over the oldest . The data set must be retrieved before the memory capacity of the storage device is reached .
*   Fill and Stop Memory: In this configuration, once the memory is filled to capacity, no additional data are archived . This effectively stops the data logging process until more memory becomes available . The device must be replaced or downloaded and erased before the data logger can archive new data .

## B. Storage Devices 

Most manufacturers offer several options for data storage devices.  The most common are presented in Table 5.3 below. 

| Storage Device | Description | Memory/Storage Configuration | Download Method/Needs |
| :--- | :--- | :--- | :--- |
| Solid State Module | Integrated electronic device that directly interfaces with the data logger. | Ring or Fill and Stop Volatile | Read and erased onsite or replaced.  Reading device and software required.  |
| Data Card | Programmable read write device that plugs into a special data logger socket. | Fill and Stop Volatile/Non-volatile | Read and erased on-site or replaced.  Reading device and software required.  |
| EEPROM Data Chip | An integrated circuit chip incorporating an electrically erasable and programmable read-only memory device. | Fill and Stop Non-volatile | EEPROM reading device and software required.  |
| Magnetic Media | Familiar floppy disk or magnetic tape (i.e., cassette). | Fill and Stop Volatile/Non-volatile | Software required to read data from the media. |
| Portable Computer | Laptop or notebook type computer. | Magnetic Media Type | Special cabling, interface device, and/or software may be required.  |

# 5.5 DATA TRANSFER EQUIPMENT 

Your selection of a data transfer and handling process and data logger model, will depend on your resources and requirements.  As a rule, work with the manufacturer when selecting your equipment.  Some vendors may allow you to test their system before you purchase it.  Data are typically retrieved and transferred to a computer either manually or remotely. 

## A. Manual Data Transfer 

This method requires site visits to transfer data.  Typically this involves two steps: (1) remove and replace the current storage device (e.g., data card) or transfer data directly to a laptop computer; and (2) upload the data to a central computer in an office.  The advantage of the manual method is that it promotes a visual on-site inspection of the equipment.  Disadvantages include additional data handling steps (thus increasing potential data loss) and frequent site visits. 

## B. Remote Data Transfer 

Remote transfer requires a telecommunication system to link the in-field data logger to the central computer.  The communications system may incorporate direct wire cabling, modems, phone lines, cellular phone equipment, or RF telemetry equipment, or some combination thereof.  An advantage of this method is that you can retrieve and inspect data more frequently than you can conduct site visits.  This allows you to promptly identify and resolve site problems.  Disadvantages include the cost and time required to purchase and install the equipment.  This may prove worthwhile in the long term if data monitoring problems can be spotted early and quickly remedied. 

There are two basic remote data retrieval types: those that require the user to initiate the communications (call out) and others that contact the central computer via the link (phone home), both at prescribed intervals.  The first type requires you to oversee the telecommunication operation.  You initiate communications to the in-field data logger, download the data, verify data transfer, and erase the logger memory. Some call-out data logger models are compatible with computer-based terminal emulation software packages with batch calling features.  Batch calling automates the data transfer process by initiating the modem’s dialing sequence at a prescribed interval to sequence through the various monitoring sites.  Batch programs can also be written to include data verification routines.  You should consult with data logger manufacturers to determine compatibility of their equipment with this beneficial feature. 

The phone home type data logger automatically calls the central computer to transfer data.  A single personal computer can communicate with a larger number of sites in the call out mode compared to the phone home mode.  In the latter case, enough time must be allotted for each call to account for a normal data transfer time and several retries for unsuccessful transfer attempts. 

Cellular phone data loggers are gaining popularity today for their ease of use and reasonable cost.  You need to determine the minimum signal strength requirements of the data logger and relate that to actual field testing when researching this type of system.  A portable phone can be used at the proposed site to determine the signal strength and the cellular company.  Locations that experience weak signal strengths may be improved by selecting an antenna with higher gain.  Guidelines for establishing a cellular account are usually provided by the data logger supplier.  Work closely with your supplier and cellular telephone company to resolve any questions before you begin to monitor.  To avoid conflicts with local or regional cellular network use, you should schedule data transfers during off-peak hours.  This often has an economic advantage, as many cellular networks offer discounts for volume off-peak usage.  In addition, the ability to perform frequent data transfer will maximize your data recovery. 

# 5.6 POWER SUPPLIES 

All electronic data logger systems require a main power source that is sized to meet the total power requirements of the system.  A backup power supply should be included to minimize chances of data loss caused by power failure.  The backup system should be designed with the objective of saving the stored data.  This can be accomplished by shutting down peripheral devices (modems, cellular telephones, and other data transfer equipment) at a designated low voltage level, or isolating a particular power source that is dedicated to protecting the data. 

Most systems offer a variety of battery options including long-life lithium batteries or lead acid cells with various charging options (AC or solar powered).  Nickel cadmium batteries do not hold a charge well in cold temperatures.  Examples of power supplies are presented below. 

## A. AC Power 

AC power (through a power transformer) should be used as the direct source of system power only if a battery backup is available.  In this case, you should use AC power to trickle charge a storage battery that provides power to the data logger.  Be sure to install a surge/spike suppression device to protect the system from electrical transients.  In addition, ensure that both systems are properly tied to a common earth ground (see Section 5.9). 

## B. Lead Acid Battery 

A deep discharge, gel type lead acid storage battery is the preferred power source.  It withstands repeated discharge and recharge cycles without significantly affecting the energy storage capacity of the battery.  It also offers a margin of safety over a wet acid battery, because the acid is contained in a gel and cannot be easily spilled.  Always use caution when working with batteries to avoid a short circuit between the battery terminals. 

## C. Solar Power 

The solar recharge option is a convenient way to recharge a lead acid battery when AC power is unavailable.  The solar panel must supply enough wattage to recharge the battery and maintain system power during extended periods of low solar conditions (i.e., winter months).  As a precaution, the battery should be sized to provide at least a week of reserve capacity to power the entire system without recharging.  Be sure that the solar panel is reverse bias protected with a diode to prevent power drain from the battery at night.  In addition, the solar panel must include a voltage regulator to supply a voltage compatible with the battery and to prevent overcharging. 

# 5.7 TOWERS AND SENSOR SUPPORT HARDWARE 

## A. Towers 

There are two basic tower types for sensor mounting: tubular and lattice.  For both, tilt-up, telescoping, and fixed versions are available.  In addition, these versions may be either guyed or self-supporting.  For new sites, tubular, tilt-up guyed types are recommended for their ease of installation (the tower can be assembled and sensors mounted and serviced at ground level), minimal ground preparation, and relative low cost.  Towers should: 

* Have an erected height sufficient to attain the highest measurement level 
* Be able to withstand wind and ice loading extremes expected for the location 
* Be structurally stable to minimize wind-induced vibration 
* Have guy wires secured with the proper anchor type, which must match the site’s soil conditions (see Section 6.6)
* Be equipped with lightning protection measures including lightning rod, cable, and grounding rod 
* Be secured against vandalism and unauthorized tower climbing 
* Have all ground-level components clearly marked to avoid collision hazards 
* Be protected against corrosion from environmental effects, including those found in marine environments 
* Be protected from cattle or other grazing animals. 

## B. Sensor Support Hardware 

The sensor support hardware includes the masts (vertical extensions) and mounting booms (horizontal extensions).  Both must position the sensor away from the support tower to minimize any influence on the measured parameter caused by the tower and the mounting hardware itself.  Sensor support hardware should: 

* Be able to withstand wind and ice loading extremes expected for the location 
* Be structurally stable to minimize wind-induced vibration 
* Be properly oriented into prevailing wind and secured to the tower 
* Be protected against corrosion from environmental effects, including those found in marine environments 
* Not block the sensor housing drainage hole.  Water accumulation and expansion during freezing conditions will likely damage the internal sensor components.  Tubular (hollow) sensor masts should be used instead of solid stock material. 

# 5.8 WIRING 

Here are some guidelines for selecting the proper electrical wire or cable type: 

* Use the proper class wire for the voltage level employed (typically low voltage) 
* Use wire with a UV resistant insulating jacket 
* Use insulation and conductor types that are flexible over the full temperature range expected at the site
* Use shielded and/or twisted pair cable.  Both prevent ambient electrical noise from affecting your measurements.  Normal practice is to tie only one end of a shielded cable's drain wire to earth ground. 

# 5.9 GROUNDING AND LIGHTNING PROTECTION 

Grounding equipment is especially important when using electronic data loggers and sensors.  Electrical surge type events, such as electrostatic discharge, lightning induced spikes or surges, or a difference in ground potential, will likely occur over an extended monitoring period.  For each event, the continuous data stream is at risk from individual sensor failures or a data logger meltdown.  Tower and data logger manufacturers may provide complete grounding kits designed to protect their systems.  Keep in mind that different monitoring areas may have different requirements.  Sites prone to lightning activity likely require a higher level of protection.  Protection against a direct strike cannot be guaranteed.  Each type of grounding need is presented below. 

The single point grounding system, presented in Figure 5.1, is the recommended configuration.  This setup will minimize the potential for developing an offset voltage by a grounding loop.  In this system, the down conductor wire (`≤10 gauge`) is directly connected to earth ground, via a grounding rod, buried ring or plate (or combination).  It is not routed through the data logger’s grounding stud.  The sensor drain or shield wires are electrically tied to the same earth ground via the data logger’s common grounding buss (terminal strip).  Earth ground is an electrical potential (voltage) level referenced to the earth.  Typically the grounding rod, ring and plates are copper-based to provide a low resistivity for charge dissipation.  Their dimensions will determine the contact surface area with the soil, a key element for proper system grounding. A combination of the three can be used to enhance the contact area if they are all electrically connected. 

It is helpful to know the resistivity characteristics of the soil to select the proper grounding system.  This is the electrical resistance to current flow within a unit volume of soil, usually located near the earth's surface.  It can be approximated by measuring the resistance between two conductive rods driven into the soil to a specified depth and distance apart.  In general the lower the resistivity of the earth, the better the earth ground it will provide.  Soils with low resistivity (e.g., moist dirt) will quickly dissipate any voltage potential that develops between two points and provide a better earth ground.  High resistivity soil (e.g., dry sand) builds up a large potential voltage and/or current that may be destructive.  The resistance between the grounding system and the earth should be less than 100 ohms.  Soil resistivity will likely change seasonally.  The value in early spring, following a winter thaw, may not reflect the soil conditions during the lightning season.  In addition, towers in arid climates may be prone to electrostatic discharge if system grounding is poorly done.  When in doubt, take the conservative approach and provide added protection.  It is, in the long run, the least costly route.  Section 6.7 presents additional means for improving a system’s earth ground. 

## A. Data Logger and Sensor Grounding 

Lightning protection devices, such as spark gaps, transorbs, and metal oxide varistors (MOVs), should be incorporated into the data logging system electronics to supplement grounding.  Anemometers and wind vanes are available with MOVs as part of their circuitry, and if not, can easily be outfitted.  Their primary purpose is to limit the peak surge current allowed to reach the protected equipment while diverting the destructive surge current.  You should inquire about the protection offered by each data logger manufacturer.  Additional protection equipment may be needed in lightning-prone areas. 

## B. Tower Grounding 

Lightning protection equipment must be installed on the tower and connected to the common ground.  An example of a lightning protection kit consists of an air terminal, sometimes referred to as a lightning rod, along with a length of heavy gauge (`≤10 gauge`), non-insulated copper wire referred to as the down conductor tied to the earth ground with a grounding rod or loop.  The air terminal should have at least one point, with several points preferred (streamer retardant air terminal). 

The protection equipment is designed to equalize any voltage potential that may develop between the soil and the air at the tower top.  This is accomplished by allowing a path for electrons to flow from the soil surface up through the down conductor and then be dispersed into the surrounding air by the air terminal.  This equipment is not intended as a path for lightning to travel. 

# 5.10 MEASUREMENT SYSTEM ACCURACY AND RELIABILITY 

Manufacturers use various definitions and methods to express their product’s accuracy and reliability.  With that in mind, how can you know that the system you assemble will meet the specifications cited in Table 5.1?  This section provides the basic information needed to select the proper equipment. 

## A. Accuracy 

The accuracy of any system is determined by its weakest link, or least accurate component.  It is also influenced by its complexity, the total number of components or links.  The measurement of wind speed, for example, requires that several components (sensor, cabling, and data logger), each potentially contributing an error (or inaccuracy) to the measured parameter, be interconnected.  The combination of these errors will determine the system error for that parameter.  Errors contributed by the physical subsystem (sensors) represent the main concern, because those associated with the electronic subsystem (data logger, signal conditioner, and associated wiring and connectors) are typically negligible (less than 0.1%). 

System error is the difference (or inaccuracy) between the measurement reported and the accepted standard (or true value).  Using wind speed again as an example, the system inaccuracy in the reported wind speed should be less than or equal to 3% of the true wind speed value at wind speeds of 4.5 m/s (10 mph) and greater.  This allows for a 6% error window (±3%) centered about the true wind speed. 

Accuracy is typically expressed in three ways:

1. As a difference (as in, for temperature, `≤1°C`), calculated as: 
```text
Measured Value - Accepted Standard Value
``` 

2. A difference stated as a percentage of the accepted standard value (as in, for wind speed, `≤3%`), calculated as: 
```text
((Measured Value - Accepted Standard Value) / Accepted Standard Value) * 100
``` 

3. An agreement ratio stated as a percentage of the accepted standard value (as in, 95% accuracy), calculated as: 
```text
(Measured Value / Accepted Standard Value) * 100
``` 

Accuracy is often confused with precision.  System precision (sometimes expressed in terms of standard deviation) is the measure of mutual agreement between repeated values under constant conditions. In other words, it is a comparison of a measured value against the average value. 

## B. Reliability 

System reliability is the measure of a system's ability to constantly provide valid data for a parameter over its measurement range.  Vendors usually test the reliability of their equipment to determine the product's life cycle.  They will often provide information in terms of a mean time between failures under certain conditions.  In general, the best indication of a product’s reliability is its performance history.  Ask the vendor for a few references.  Comprehensive quality assurance procedures and redundant sensors are two of the best ways to improve system reliability. 