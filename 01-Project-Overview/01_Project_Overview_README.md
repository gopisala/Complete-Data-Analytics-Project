# Smart City 311 Operations & Civic Service Intelligence

## Project Overview
This project analyzes NYC 311 service requests to understand civic complaints, service demand, agency performance, and resolution times.

## Business Problem
City service teams need a clear view of:
- Which boroughs receive the most complaints
- Which complaint types occur most often
- How complaint volume changes over time
- How agencies perform in resolving complaints
- How long complaints take to resolve
- Where location information is available for geographic analysis

## Dataset
- Source: NYC Open Data – 311 Service Requests
- Dataset ID: `erm2-nwe9`
- Project sample: up to 10,000 records retrieved through the NYC Open Data API

## Tools Used
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- SQLite
- Power BI

## Project Workflow
1. Retrieve and inspect NYC 311 data
2. Clean records, text fields, dates, and location values
3. Explore complaint patterns and trends
4. Create visual analysis
5. Analyze complaint and agency performance using SQL
6. Build an interactive Power BI dashboard
7. Present the final findings and report

## Repository Structure
- `01-Project-Overview` – project introduction and scope
- `02-Dataset` – raw and cleaned datasets
- `03-Data-Cleaning` – data-cleaning code
- `04-Exploratory-Data-Analysis` – EDA code and outputs
- `05-SQL-Analysis` – SQL queries and database
- `06-Power-BI-Dashboard` – Power BI dashboard
- `07-Final-Project-Report` – final report and conclusions

## Project Goal
Turn 311 service-request data into useful insights that can help understand public-service demand and monitor service performance.
