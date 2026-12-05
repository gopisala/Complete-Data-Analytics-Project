# Smart City 311 Operations & Civic Service Intelligence

## Final Project Report

### 1. Project Overview
This project analyzes New York City 311 service requests to understand patterns in public complaints and explore how service-request data can support civic operations and decision-making.

The analysis uses a 10,000-record sample retrieved from the NYC Open Data 311 Service Requests dataset.

- **Dataset:** NYC 311 Service Requests
- **Dataset ID:** `erm2-nwe9`
- **Source:** NYC Open Data
- **Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, SQLite, and Power BI

### 2. Business Problem
City operations teams receive service requests across different boroughs, complaint categories, and responsible agencies. Without a clear view of these requests, it can be difficult to identify where demand is concentrated, which complaint types occur frequently, and how resolution performance varies.

This project explores the following questions:

1. Which boroughs generate the most service requests in the selected sample?
2. Which complaint types are most common?
3. How are requests distributed across agencies and statuses?
4. What does the available resolution-time information show?
5. How do complaint patterns change over time and across boroughs?

### 3. Data Source and Scope
The source data was retrieved from the NYC Open Data API using dataset ID `erm2-nwe9`. A 10,000-record sample was downloaded and saved as `nyc_311_raw_data.csv`.

The cleaned dataset was saved as `nyc_311_cleaned_data.csv`. The analysis is limited to the records retrieved for this project and should not be interpreted as a complete analysis of every NYC 311 request.

### 4. Data Preparation
The cleaning workflow was implemented in `03_data_cleaning.py`. It includes:

- Inspecting missing values and duplicate records
- Creating a working copy of the raw dataset
- Standardizing selected text fields
- Converting date fields to datetime values
- Converting latitude and longitude fields to numeric values
- Calculating resolution time where the required date fields are available
- Checking for invalid or negative resolution durations
- Exporting the cleaned data to CSV

The cleaned output is stored in `02-Dataset/nyc_311_cleaned_data.csv`, while the cleaning script is stored in `03-Data-Cleaning/`.

### 5. Exploratory Data Analysis
The EDA workflow is implemented in `04_eda_analysis.py`. It examines:

- Complaint volume by borough
- The most frequent complaint types
- Complaint volume by agency
- Complaint status distribution
- Average resolution time overall and by agency
- Borough and complaint-type combinations
- Monthly, yearly, and daily complaint trends
- Each borough's share of the records

Visualizations are used to make these patterns easier to compare. Exact rankings and values should be read from the generated charts and analysis output for the selected dataset sample.

### 6. SQL Analysis
SQL analysis is provided in `05_sql_analysis.sql` and is designed for a SQLite table named `311_complaints`.

The queries cover:

- Complaints by borough
- Top complaint types
- Agency-wise complaint analysis
- Complaint status analysis
- Average resolution time by agency
- Availability of resolution-time data

The SQL workflow supports repeatable querying of the cleaned dataset.

### 7. Power BI Dashboard
The Power BI report is saved as `Smart_City_311_Dashboard.pbix` in `06-Power-BI-Dashboard/`.

The dashboard is intended to provide an interactive view of complaint volume, borough and agency patterns, complaint categories, status, and resolution-related measures. It complements the Python EDA and SQL analysis by presenting key information in a visual reporting format.

### 8. Key Observations and Interpretation
The project establishes a repeatable approach for exploring service-request demand across boroughs, complaint categories, agencies, statuses, and time periods.

When interpreting the results, the following points are important:

- High request volume indicates where service demand is concentrated in the selected sample; it does not by itself prove poor service quality.
- Agency comparisons should account for differences in request types and the availability of valid resolution dates.
- Average resolution time should be interpreted alongside the number of records with usable resolution data.
- Time-based patterns describe the dates represented in the downloaded sample and may be affected by the API query and sample size.

### 9. Limitations
- The project uses a 10,000-record sample rather than the entire NYC 311 dataset.
- Some records may have missing or invalid values, including resolution dates or location coordinates.
- Resolution-time comparisons are only meaningful for records with valid date information.
- The analysis is descriptive and does not establish the causes of complaint patterns or service delays.
- The dashboard and findings should be refreshed when a newer or larger dataset is used.

### 10. Recommendations
1. Refresh the dataset regularly to monitor changing service-request demand.
2. Review high-volume complaint categories by borough to help prioritize operational attention.
3. Compare agency performance using both resolution time and data-coverage measures.
4. Investigate records with missing or invalid resolution dates before drawing performance conclusions.
5. Use the dashboard as a monitoring aid and combine its findings with operational context before making resource decisions.

### 11. Conclusion
The Smart City 311 project demonstrates an end-to-end data analytics workflow: collecting public data, cleaning and preparing records, performing exploratory analysis, querying the data with SQL, and presenting insights through Power BI.

The project provides a foundation for understanding civic service-request patterns and for developing more detailed operational monitoring as additional data becomes available.

---

## Repository Structure

```text
Complete-Data-Analytics-Project/
├── 01-Project-Overview/
├── 02-Dataset/
│   ├── nyc_311_raw_data.csv
│   └── nyc_311_cleaned_data.csv
├── 03-Data-Cleaning/
│   └── 03_data_cleaning.py
├── 04-Exploratory-Data-Analysis/
│   └── 04_eda_analysis.py
├── 05-SQL-Analysis/
│   └── 05_sql_analysis.sql
├── 06-Power-BI-Dashboard/
│   └── Smart_City_311_Dashboard.pbix
└── 07-Final-Project-Report/
    └── 07_Final_Project_Report.md
```
