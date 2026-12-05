"""Smart City 311 - Data Collection and Cleaning
Extracted from the original project notebook. Run from a Python environment with internet access.
Creates: nyc_311_raw_data.csv and nyc_311_cleaned_data.csv
"""
# STEP 1.1 - Environment Setup

import sys

print("===================================")
print("SMART CITY 311 ANALYTICS PROJECT")
print("===================================")

print("Python Version:", sys.version)
print("Environment: Google Colab")
print("Project Status: Started")

print("===================================")

# STEP 1.2 - Import Required Libraries

import pandas as pd
import numpy as np
import requests
import sqlite3
import matplotlib.pyplot as plt

print("Pandas Version:", pd.__version__)
print("NumPy Version:", np.__version__)

print("All Required Libraries Imported Successfully!")

# STEP 2.1 - Test NYC 311 API Connection

import requests

# NYC 311 API URL
url = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"

# Send request to API
response = requests.get(
    url,
    params={"$limit": 10},
    timeout=30
)

# Check API response
print("Status Code:", response.status_code)

if response.status_code == 200:
    print("API Connection Successful!")
else:
    print("API Connection Failed!")

# STEP 2.2 - Fetch 10,000 Records with Retry

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

session = requests.Session()

retry_strategy = Retry(
    total=5,
    backoff_factor=2,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"]
)

adapter = HTTPAdapter(max_retries=retry_strategy)

session.mount("https://", adapter)

params = {
    "$limit": 10000,
    "$order": "created_date DESC"
}

response = session.get(
    url,
    params=params,
    timeout=120
)

response.raise_for_status()

data = response.json()

print("Total Records Fetched:", len(data))
# STEP 2.3 - Convert JSON into Pandas DataFrame

import pandas as pd

df = pd.DataFrame(data)

print("DataFrame Created Successfully!")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

display(df.head(10))


# STEP 2.4 - Dataset Structure Inspection

print("========== DATASET OVERVIEW ==========")

print("Total Rows:", df.shape[0])

print("Total Columns:", df.shape[1])

print("\nColumn Names:")

print(df.columns.tolist())

print("\nData Types:")

print(df.dtypes)

print("======================================")


# STEP 2.5 - Dataset Information

print("DATASET INFORMATION")

df.info()


# STEP 2.6 - Statistical Summary

print("NUMERICAL DATA SUMMARY")

display(df.describe())


# STEP 2.7 - Save Original Raw Dataset

file_name = "nyc_311_raw_data.csv"

df.to_csv(file_name, index=False)

print("Raw Data Saved Successfully!")
print("File Name:", file_name)
print("Total Records Saved:", len(df))


# STEP 3.1 - Check Missing Values

print("========== MISSING VALUES REPORT ==========")

missing_values = df.isnull().sum()

display(missing_values)

print("===========================================")


# STEP 3.2 - Create a Working Copy

clean_df = df.copy()

print("Working Copy Created Successfully!")

print("Original Dataset Rows:", len(df))
print("Working Dataset Rows:", len(clean_df))

# STEP 3.3 - Check Duplicate Records

duplicate_count = clean_df.duplicated(
    subset="unique_key"
).sum()

print("Total Duplicate Records:", duplicate_count)

# STEP 3.4 - Remove Duplicate Records

clean_df = clean_df.drop_duplicates(
    subset="unique_key",
    keep="first"
)

print("Duplicate Records Removed Successfully!")

print("Total Records After Removing Duplicates:", len(clean_df))


# STEP 3.5 - Text Data Cleaning

text_columns = [
    "agency",
    "agency_name",
    "complaint_type",
    "descriptor",
    "borough",
    "status"
]

for column in text_columns:
    clean_df[column] = (
        clean_df[column]
        .astype("string")
        .str.strip()
        .str.upper()
    )

print("Text Data Cleaning Completed!")

display(clean_df[text_columns].head(10))


# STEP 3.6 - Convert Date Columns

date_columns = [
    "created_date",
    "closed_date",
    "resolution_action_updated_date",
    "due_date"
]

for column in date_columns:
    clean_df[column] = pd.to_datetime(
        clean_df[column],
        errors="coerce",
        utc=True
    )

print("Date Columns Converted Successfully!")

print(clean_df[date_columns].dtypes)

display(clean_df[date_columns].head(10))

# STEP 3.7 - Convert Latitude and Longitude into Numeric Format

numeric_columns = [
    "latitude",
    "longitude",
    "x_coordinate_state_plane",
    "y_coordinate_state_plane"
]

for column in numeric_columns:
    clean_df[column] = pd.to_numeric(
        clean_df[column],
        errors="coerce"
    )

print("Numeric Conversion Completed!")

print(clean_df[numeric_columns].dtypes)

display(clean_df[numeric_columns].head(10))

# STEP 3.8 - Calculate Resolution Time

clean_df["resolution_hours"] = (
    clean_df["closed_date"] - clean_df["created_date"]
).dt.total_seconds() / 3600

print("Resolution Time Calculated Successfully!")

display(
    clean_df[
        ["created_date", "closed_date", "resolution_hours"]
    ].head(10)
)


# STEP 3.9 - Validate Resolution Time

total_records = len(clean_df)

closed_records = clean_df["closed_date"].notna().sum()

missing_closed_records = clean_df["closed_date"].isna().sum()

valid_resolution_records = clean_df["resolution_hours"].notna().sum()

negative_resolution_records = (
    clean_df["resolution_hours"] < 0
).sum()

print("========== RESOLUTION TIME REPORT ==========")

print("Total Complaints:", total_records)

print("Closed Date Available:", closed_records)

print("Missing Closed Date:", missing_closed_records)

print("Valid Resolution Records:", valid_resolution_records)

print("Negative Resolution Records:", negative_resolution_records)

print("============================================")


# STEP 3.10 - Identify Negative Resolution Records

negative_records = clean_df[
    clean_df["resolution_hours"] < 0
]

print("Negative Resolution Records:", len(negative_records))

display(
    negative_records[
        [
            "unique_key",
            "created_date",
            "closed_date",
            "resolution_hours",
            "agency",
            "complaint_type"
        ]
    ]
)


# STEP 3.11 - Handle Negative Resolution Values

clean_df.loc[
    clean_df["resolution_hours"] < 0,
    "resolution_hours"
] = np.nan

print("Negative Resolution Values Handled!")

print(
    "Remaining Negative Records:",
    (clean_df["resolution_hours"] < 0).sum()
)

print(
    "Missing Resolution Values:",
    clean_df["resolution_hours"].isna().sum()
)



# STEP 3.12 - Check Final Data Types

print("========== FINAL DATA TYPES ==========")

print(clean_df.dtypes)

print("======================================")


# STEP 3.13 - Final Data Cleaning Summary

print("======================================")
print("       DATA CLEANING SUMMARY")
print("======================================")

print("Original Records:", len(df))

print("Cleaned Records:", len(clean_df))

print(
    "Duplicate Records:",
    clean_df.duplicated(subset="unique_key").sum()
)

print(
    "Missing Values:",
    clean_df.isnull().sum().sum()
)

print(
    "Valid Resolution Records:",
    clean_df["resolution_hours"].notna().sum()
)

print(
    "Negative Resolution Records:",
    (clean_df["resolution_hours"] < 0).sum()
)

print("======================================")
print("DATA CLEANING COMPLETED!")
print("======================================")

# STEP 3.14 - Save Cleaned Dataset

clean_df.to_csv(
    "nyc_311_cleaned_data.csv",
    index=False
)

print("Cleaned Dataset Saved Successfully!")

print("File Name: nyc_311_cleaned_data.csv")

print("Total Cleaned Records:", len(clean_df))
