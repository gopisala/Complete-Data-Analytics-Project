"""
STEP 4 – EXPLORATORY DATA ANALYSIS (EDA)
Project: Smart City 311 Operations & Civic Service Intelligence

Input:
    nyc_311_cleaned_data.csv

Run this file from the same folder as the cleaned CSV.
The script creates EDA charts and prints summary tables.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ------------------------------------------------------------
# STEP 4.0 – LOAD CLEANED DATA
# ------------------------------------------------------------
df = pd.read_csv("nyc_311_cleaned_data.csv")

# Convert date columns when available
for column in ["created_date", "closed_date"]:
    if column in df.columns:
        df[column] = pd.to_datetime(df[column], errors="coerce")

# Make text columns consistent for analysis
for column in ["borough", "complaint_type", "agency", "agency_name", "status"]:
    if column in df.columns:
        df[column] = df[column].astype("string").str.strip()

sns.set_theme(style="whitegrid")


def require_column(column):
    """Stop with a clear message if a required column is missing."""
    if column not in df.columns:
        raise KeyError(
            f"Required column '{column}' was not found. "
            f"Available columns: {list(df.columns)}"
        )


def bar_chart(series, title, xlabel, ylabel, rotation=45, top_n=None):
    """Display a readable bar chart from a pandas Series."""
    if top_n is not None:
        series = series.head(top_n)
    if series.empty:
        print(f"No data available for: {title}")
        return
    plt.figure(figsize=(11, 6))
    series.plot(kind="bar")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=rotation, ha="right")
    plt.tight_layout()
    plt.show()


# ------------------------------------------------------------
# STEP 4.1 – COMPLAINTS BY BOROUGH
# ------------------------------------------------------------
require_column("borough")
borough_counts = df["borough"].dropna().value_counts()
print("\nSTEP 4.1 – Complaints by Borough")
print(borough_counts)
bar_chart(
    borough_counts,
    "Complaints by Borough",
    "Borough",
    "Number of Complaints"
)

# ------------------------------------------------------------
# STEP 4.2 – TOP 10 COMPLAINT TYPES
# ------------------------------------------------------------
require_column("complaint_type")
top_complaints = df["complaint_type"].dropna().value_counts().head(10)
print("\nSTEP 4.2 – Top 10 Complaint Types")
print(top_complaints)
bar_chart(
    top_complaints,
    "Top 10 Complaint Types",
    "Complaint Type",
    "Number of Complaints"
)

# ------------------------------------------------------------
# STEP 4.3 – COMPLAINTS BY AGENCY
# ------------------------------------------------------------
agency_column = "agency_name" if "agency_name" in df.columns else "agency"
require_column(agency_column)
agency_counts = df[agency_column].dropna().value_counts().head(15)
print("\nSTEP 4.3 – Complaints by Agency (Top 15)")
print(agency_counts)
bar_chart(
    agency_counts,
    "Complaints by Agency (Top 15)",
    "Agency",
    "Number of Complaints"
)

# ------------------------------------------------------------
# STEP 4.4 – COMPLAINTS BY STATUS
# ------------------------------------------------------------
require_column("status")
status_counts = df["status"].dropna().value_counts()
print("\nSTEP 4.4 – Complaints by Status")
print(status_counts)
bar_chart(
    status_counts,
    "Complaint Status Distribution",
    "Status",
    "Number of Complaints",
    rotation=30
)

# ------------------------------------------------------------
# STEP 4.5 – AVERAGE RESOLUTION TIME
# ------------------------------------------------------------
if "resolution_hours" in df.columns:
    resolution = pd.to_numeric(df["resolution_hours"], errors="coerce")
elif {"created_date", "closed_date"}.issubset(df.columns):
    resolution = (
        (df["closed_date"] - df["created_date"]).dt.total_seconds() / 3600
    )
else:
    resolution = None

if resolution is not None:
    valid_resolution = resolution[(resolution >= 0) & resolution.notna()]
    print("\nSTEP 4.5 – Average Resolution Time")
    print(f"Average resolution time: {valid_resolution.mean():.2f} hours")
    print(f"Records with valid resolution time: {valid_resolution.count()}")
else:
    valid_resolution = pd.Series(dtype="float64")
    print("\nSTEP 4.5 – Resolution-time columns are not available.")

# ------------------------------------------------------------
# STEP 4.6 – AVERAGE RESOLUTION TIME BY AGENCY
# ------------------------------------------------------------
if resolution is not None:
    resolution_df = df.copy()
    resolution_df["analysis_resolution_hours"] = resolution
    agency_resolution = (
        resolution_df[
            resolution_df["analysis_resolution_hours"].ge(0)
        ]
        .groupby(agency_column)["analysis_resolution_hours"]
        .mean()
        .dropna()
        .sort_values(ascending=False)
        .head(15)
    )
    print("\nSTEP 4.6 – Average Resolution Time by Agency (Top 15)")
    print(agency_resolution)
    bar_chart(
        agency_resolution,
        "Average Resolution Time by Agency (Top 15)",
        "Agency",
        "Average Resolution Time (Hours)"
    )

# ------------------------------------------------------------
# STEP 4.7 – BOROUGH VS COMPLAINT TYPE
# ------------------------------------------------------------
borough_type = pd.crosstab(df["borough"], df["complaint_type"])
print("\nSTEP 4.7 – Borough vs Complaint Type")
print(borough_type.head())
plt.figure(figsize=(14, 7))
sns.heatmap(borough_type, cmap="Blues")
plt.title("Borough vs Complaint Type")
plt.xlabel("Complaint Type")
plt.ylabel("Borough")
plt.tight_layout()
plt.show()

# ------------------------------------------------------------
# STEP 4.8 – TOP 5 COMPLAINT TYPES BY BOROUGH
# ------------------------------------------------------------
print("\nSTEP 4.8 – Top 5 Complaint Types by Borough")
for borough in df["borough"].dropna().unique():
    borough_top5 = (
        df.loc[df["borough"] == borough, "complaint_type"]
        .dropna()
        .value_counts()
        .head(5)
    )
    print(f"\n{borough}")
    print(borough_top5)

# ------------------------------------------------------------
# STEP 4.9 – MONTHLY COMPLAINT TREND
# ------------------------------------------------------------
if "created_date" in df.columns:
    monthly_counts = (
        df.dropna(subset=["created_date"])
        .set_index("created_date")
        .resample("MS")
        .size()
    )
    print("\nSTEP 4.9 – Monthly Complaint Trend")
    print(monthly_counts)
    plt.figure(figsize=(12, 6))
    monthly_counts.plot(kind="line", marker="o")
    plt.title("Monthly Complaint Trend")
    plt.xlabel("Month")
    plt.ylabel("Number of Complaints")
    plt.tight_layout()
    plt.show()

    # STEP 4.9.1 – CHECK DATASET DATE RANGE
    print("\nSTEP 4.9.1 – Dataset Date Range")
    print("Start date:", df["created_date"].min())
    print("End date:", df["created_date"].max())

    # STEP 4.10 – YEAR-WISE COMPLAINT COUNT
    yearly_counts = df["created_date"].dropna().dt.year.value_counts().sort_index()
    print("\nSTEP 4.10 – Year-wise Complaint Count")
    print(yearly_counts)
    bar_chart(
        yearly_counts,
        "Year-wise Complaint Count",
        "Year",
        "Number of Complaints",
        rotation=0
    )

    # STEP 4.11 – DAILY COMPLAINT TREND
    daily_counts = (
        df.dropna(subset=["created_date"])
        .set_index("created_date")
        .resample("D")
        .size()
    )
    print("\nSTEP 4.11 – Daily Complaint Trend")
    print(daily_counts.head())
    plt.figure(figsize=(13, 6))
    daily_counts.plot()
    plt.title("Daily Complaint Trend")
    plt.xlabel("Date")
    plt.ylabel("Number of Complaints")
    plt.tight_layout()
    plt.show()
else:
    print("\nDate trend analysis skipped: 'created_date' column is missing.")

# ------------------------------------------------------------
# STEP 4.12 – BOROUGH COMPLAINT PERCENTAGE
# ------------------------------------------------------------
borough_percentage = (
    df["borough"].dropna().value_counts(normalize=True).mul(100)
)
print("\nSTEP 4.12 – Borough Complaint Percentage")
print(borough_percentage.round(2))
plt.figure(figsize=(9, 6))
borough_percentage.plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.title("Borough Complaint Percentage")
plt.ylabel("")
plt.tight_layout()
plt.show()

# ------------------------------------------------------------
# STEP 4.13 – FINAL EDA SUMMARY
# ------------------------------------------------------------
print("\nSTEP 4.13 – FINAL EDA SUMMARY")
print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("Unique boroughs:", df["borough"].nunique())
print("Unique complaint types:", df["complaint_type"].nunique())
print("Unique agencies:", df[agency_column].nunique())
print("Complaint status counts:")
print(df["status"].value_counts(dropna=False))
if resolution is not None:
    print("Average valid resolution time (hours):",
          round(valid_resolution.mean(), 2))

# ------------------------------------------------------------
# STEP 5 – EDA VISUALIZATION SUMMARY
# Additional visualizations corresponding to the project notebook.
# ------------------------------------------------------------

# STEP 5.1 – TOP 10 COMPLAINT TYPES BAR CHART
bar_chart(top_complaints, "Top 10 Complaint Types",
          "Complaint Type", "Number of Complaints")

# STEP 5.2 – COMPLAINTS BY BOROUGH CHART
bar_chart(borough_counts, "Complaints by Borough",
          "Borough", "Number of Complaints")

# STEP 5.3 – COMPLAINTS BY AGENCY CHART
bar_chart(agency_counts, "Complaints by Agency",
          "Agency", "Number of Complaints")

# STEP 5.4 – COMPLAINT STATUS DISTRIBUTION PIE CHART
if not status_counts.empty:
    plt.figure(figsize=(8, 8))
    status_counts.plot(kind="pie", autopct="%1.1f%%", startangle=90)
    plt.title("Complaint Status Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.show()

# STEP 5.5 – AVERAGE RESOLUTION TIME BY AGENCY CHART
if resolution is not None:
    bar_chart(agency_resolution, "Average Resolution Time by Agency",
              "Agency", "Average Resolution Time (Hours)")

# STEP 5.6 – DAILY COMPLAINT TREND LINE CHART
if "created_date" in df.columns:
    plt.figure(figsize=(13, 6))
    daily_counts.plot()
    plt.title("Daily Complaint Trend")
    plt.xlabel("Date")
    plt.ylabel("Number of Complaints")
    plt.tight_layout()
    plt.show()

# STEP 5.7 – BOROUGH COMPLAINT PERCENTAGE CHART
plt.figure(figsize=(9, 6))
borough_percentage.plot(kind="bar")
plt.title("Borough Complaint Percentage")
plt.xlabel("Borough")
plt.ylabel("Percentage of Complaints")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.show()

# STEP 5.8 – TOP 10 COMPLAINT TYPES BY BOROUGH
top10_by_borough = (
    df.groupby(["borough", "complaint_type"])
    .size()
    .rename("complaint_count")
    .reset_index()
)
top10_by_borough = top10_by_borough.sort_values(
    ["borough", "complaint_count"], ascending=[True, False]
)
print("\nSTEP 5.8 – Top Complaint Types by Borough")
for borough, group in top10_by_borough.groupby("borough"):
    print(f"\n{borough}")
    print(group.head(10)[["complaint_type", "complaint_count"]])

# STEP 5.9 – RESOLUTION TIME DISTRIBUTION HISTOGRAM
if resolution is not None and not valid_resolution.empty:
    plt.figure(figsize=(10, 6))
    valid_resolution.clip(upper=valid_resolution.quantile(0.99)).hist(
        bins=30
    )
    plt.title("Resolution Time Distribution (up to 99th percentile)")
    plt.xlabel("Resolution Time (Hours)")
    plt.ylabel("Number of Complaints")
    plt.tight_layout()
    plt.show()

# STEP 5.10 – FINAL EDA VISUALIZATION SUMMARY
print("\nSTEP 5.10 – EDA VISUALIZATION SUMMARY")
print("EDA charts and summary tables have been generated.")
print("Analysis complete.")
