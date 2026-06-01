# Chapter 8 DATA COLLECTION AND HANDLING

The data collection and handling elements of the monitoring system must incorporate procedures that offer a high level of data protection . In general, the procedures should comply with those specified by the data logger manufacturer and reflect good common sense . This chapter highlights the key aspects of this task, including in-field data storage (raw data), data retrieval and frequency, data protection, and documentation .

## 8.1 RAW DATA STORAGE

Data that have not been subjected to a validation or verification process are commonly referred to as raw data which are typically stored by the data logger in binary format . The storage device should be non-volatile, whereby the ability to store data is not affected by a loss of system power .

### A. Data Storage Types
Each available data storage type and corresponding data transfer method has specific requirements with different advantages and disadvantages .

*   Solid State Devices: The data may be read at the central computer using software provided by the manufacturer.
*   Data Card: Special software and a data card reading device may be required to transfer data .
*   Magnetic Media: Special software and equipment are required to read and transfer the data from the tape to the central computer .
*   EEPROM Data Chip: Manufacturer’s software and an EEPROM reading device are required for data transfer .
*   Portable Computer: Special cabling, interface device, external power supply, and/or software may be required .

### B. Data Storage Capacity
The storage capacity required depends on the averaging interval, the number of active data logger channels, and any additional logger processing such as the supplemental parameters presented in Section 4.4 . Manufacturers usually provide tables or methods to calculate the approximate available storage capacity in days for various memory configurations . Table 8.1 presents examples of storage capacity information for a 256 KB data card for recording intervals of either ten-minutes or hourly .

According to the table, a monitoring station configuration of seven active channels (three for wind speed, three for wind direction, and one for temperature) processed at a ten-minute averaging interval has an approximate storage capacity of 58 days . If an optional pyranometer and one redundant anemometer are included, the storage capacity decreases to 49 days . Remember these are approximate storage capacities; do not arrive on day 48 to download data . To be safe, consult with the data logger manufacturer as to your capacity needs and assume a reduction in the expected storage capacity of at least one week .

Table 8.1 256 kB Card Storage Capacity in Days

| Averaging Interval (min) | 6 Channels | 7 Channels | 8 Channels | 9 Channels |
| :--- | :--- | :--- | :--- | :--- |
| 10 | 65 | 58 | 53 | 49 |
| 60 | 337 | 308 | 284 | 264 |


The minimum storage capacity requirements depend on the maximum time span between data transfers . Capacity estimates should also provide for delays in retrieving a site’s raw data . The minimum data logger storage capacity should be 40 days . This reflects a one-month data transfer interval (31 days) with an additional nine day cushion to respond to and correct problems . Plan accordingly and wisely .

## 8.2 DATA RETRIEVAL

The selection of a data transfer and handling process (manual or remote), and thus the data logger model, will depend on your requirements . The following points should be considered during the selection process:

*   Personnel availability 
*   Travel time to site 
*   Year-round site accessibility 
*   Availability of cellular phone service 
*   Equipment cost 
*   On-site power needs 
*   Ease of use 
*   Support systems required (computers, modems, analysis and presentation software, etc.) .

## 8.3 DATA RETRIEVAL FREQUENCY

A key factor in achieving a high level of data completeness is the ability to identify potential problems and to quickly initiate a response . Data transfer and review are the first-order means of achieving this end . A schedule of regular site data transfers, or downloads, should be developed and maintained . The maximum recommended manual download interval is bi-weekly . For remote data transfer systems, a weekly retrieval rate may suffice but a shorter interval, such as two-day, may be required to successfully transfer the large datasets associated with ten-minute data averaging .

Situations may arise that warrant additional data transfers . For example, sensor data irregularities may become apparent during the review of site data . Weather patterns, such as icing or severe thunderstorms, which pose a risk to a site, merit a follow-up data transfer and review . To better assess each situation a field crew could be dispatched to conduct a visual inspection or, if using cellular phone systems, a current data set could be remotely downloaded for inspection to determine whether a problem has arisen .

## 8.4 DATA PROTECTION AND STORAGE

There is a risk of data loss or alteration during the measurement program . The following components and procedures are highlighted to offer guidance on minimizing the risk .

### A. Electronic Data Collection Subsystem
Aside from the data logger programming requirements, the actual data collection process requires minimal technician input . Data are protected by following installation procedures, including grounding all equipment and the use of spark gaps .

### B. Computer Hardware
Field data will eventually be transferred to a personal computer for analysis . This will be the primary location of the working database, but should not be the storage area for the archived database. Electrical surges and static discharges may damage hard drives and floppy disks . Follow the manufacturer’s instructions and recommendations for all electrical connections .

### C. Data Handling Procedures
Improper data handling procedures may represent the highest risk for data loss . The technical staff will be the handling medium and in constant contact with significant numbers of raw and processed databases . Ensure that all personnel are fully trained and understand the following:

*   Data retrieval software and computer operating system (be aware of all instances in which data can be accidentally over-written or erased) 
*   Good handling practices of all data storage media including RAM cards, tapes, EEPROMs, and floppy disks (protect from static charge, magnetic fields and temperature extremes) 
*   Computer operations and safety practices, including grounding requirements .

To reduce the risk of data loss, maintain multiple copies of the database, or backups, and store each copy in a separate location (not in the same building) . Back up the data on a schedule equal to the data retrieval interval . The three common data backup media available are floppy disk, tape, and CD ROM . The manufacturers provide guidelines for backup strategies that will best suit specific needs . Based on ease of use and price, the tape backup system is the method of choice .

## 8.5 DOCUMENTATION

Additional paperwork is not a welcome task, but detailed database related records must be maintained . A Site Data File Log should be developed to serve as the master raw data file log for each site . With the selection of pertinent information, the log’s function can be expanded to allow personnel to track the success of data transfers, especially those that use telecommunication technology, and document the data protection plan (file backups) as presented in the preceding section . The basic information to include in the Site Data File Log, an example of which is presented at the end of this chapter, follows:

*   Site designation 
*   File names of `binary` and `ASCII` data sets 
*   Start and end dates and times of the data set 
*   Date and time of data transfer 
*   Data transfer method: manual or remote 
*   Confirmation of a valid data transfer: are data present? 
*   Confirmation that data file was appended to archived database 
*   Date of database backup 
*   Comments: problems, actions taken, etc .

In addition to the obvious organizational benefits, this documentation will provide valuable and almost immediate quality control feedback on equipment performance and data completeness . For example, suppose a Site Data File Log entry indicates that the next data set should start on June 1 at 1300 hours . After downloading the data, the time and date stamp of the first data record indicates 1000 hours on June 6 . The discrepancy shows an obvious problem . Or, suppose recent entries show that, although data have been successfully retrieved, establishing and maintaining site communication are becoming increasingly difficult . This may be the first indication of an impending failure of the system’s telecommunication or power supply . It is time to visit the site and investigate before data are lost .