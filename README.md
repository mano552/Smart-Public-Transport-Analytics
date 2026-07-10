# Smart Public Transport Analytics & Business Intelligence Dashboard

**Teyzix Core Internship — Task DA-3 (Data Analytics)**

## Overview

This project presents an end-to-end **Data Analytics and Business Intelligence** solution for analyzing public transport operations using an **original, self-generated synthetic dataset** (no Kaggle, UCI, GitHub, or other public datasets were used, as required by the internship guidelines).

The project demonstrates the complete analytics lifecycle, including:

- Dataset Creation
- Data Cleaning & Validation
- Exploratory Data Analysis (EDA)
- KPI Development
- Interactive Power BI Dashboard
- Business Insights
- Decision-Making Recommendations
- Professional Documentation

---

# Folder Contents

| File | Description |
|------|-------------|
| `raw_transport_data.csv` | Original raw dataset (635 records) containing intentionally injected duplicates, missing values, and outliers |
| `cleaned_transport_data.csv` | Final cleaned dataset (623 records) after preprocessing and validation |
| `data_dictionary.csv` / `Data_Dictionary.xlsx` | Data dictionary describing each dataset field |
| `kpi_summary.csv` | Calculated business KPIs |
| `route_performance_summary.csv` | Route-wise performance summary |
| `daily_summary.csv` | Daily passenger, revenue, and delay summary |
| `correlation_matrix.csv` | Correlation matrix of numerical variables |
| `chart_*.png` | Exported EDA visualizations |
| `Transport_BI_Dashboard.pbix` | Interactive Power BI Dashboard |
| `Transport_BI_Dashboard.pdf` | Dashboard exported as PDF |
| `Business_Analytics_Report.docx` | Complete Business Analytics Report |
| `dashboard_screenshot_1.png` | Dashboard Page 1 Screenshot |
| `dashboard_screenshot_2.png` | Dashboard Page 2 Screenshot |
| `generate_dataset.py` | Python script used to generate the synthetic dataset |
| `clean_and_eda.py` | Python script for data cleaning, validation, KPI calculation, and EDA |

---

# Dataset Creation Method

The dataset was **originally created using Python (Pandas and NumPy)** to simulate realistic public transportation operations over a period of **120 days (1 March 2026 – 28 June 2026)**.

The simulation includes:

- 12 Bus Routes
- 80 Buses
- 40 Drivers
- 4 Bus Types
- Weather Conditions
- Peak Hour Passenger Demand
- Route-wise Passenger Distribution
- Fuel Consumption
- Delay Simulation
- Revenue Generation
- Vehicle Capacity Constraints

To demonstrate the data cleaning process, realistic missing values, duplicate records, inconsistent text formatting, and outliers were intentionally introduced before preprocessing.

---

# Dashboard Features

The interactive Power BI dashboard includes:

- Executive KPI Cards
- Passenger Trend Analysis
- Revenue Trend Analysis
- Revenue by Route
- Passenger Distribution by Route
- Peak Travel Hours
- Fuel Consumption Analysis
- Trip Status Distribution
- Weather vs Delay Analysis
- Route Performance Table
- Interactive Slicers (Date, Route, Bus Type, Weather, Day Type)

---

# Key Performance Indicators (KPIs)

- Total Trips
- Total Passengers
- Total Revenue
- Average Daily Passengers
- Average Delay Time
- Average Occupancy Rate
- Trip Completion Rate
- Peak Travel Hour
- Most Profitable Route
- Least Performing Route

---

# Key Results

- **623** cleaned trip records
- **20,651** total passengers
- **PKR 908,665** total ticket revenue
- **55.4%** average occupancy rate
- **98.88%** trip completion rate
- **Peak Travel Hour:** 08:00
- **Highest Revenue Route:** Wapda Town – Data Darbar

---

# Business Insights

- Wapda Town – Data Darbar generated the highest ticket revenue.
- Passenger demand was highest during the morning peak hours (7 AM – 9 AM).
- Heatwave weather resulted in the highest average trip delays.
- Electric buses consumed no fuel, making them the most fuel-efficient vehicles.
- The transport network achieved a trip completion rate of over **98%**, indicating strong operational reliability.

---

# Technologies Used

- Power BI
- Python
- Pandas
- NumPy
- Power Query
- DAX
- Matplotlib
- Microsoft Excel

---

# Reproducing the Analysis

```bash
python generate_dataset.py
python clean_and_eda.py
```

Then,

1. Open **Transport_BI_Dashboard.pbix** in Power BI Desktop.
2. Refresh the dataset if required.
3. Explore the dashboard using the available slicers.

---

# Future Improvements

- Real-time GPS integration
- Live dashboard publishing using Power BI Service
- Machine Learning-based delay prediction
- Passenger demand forecasting
- Route optimization using AI
- Mobile-friendly dashboard
- SQL database integration

---

# Submission Checklist

- ✅ Original Dataset (CSV)
- ✅ Cleaned Dataset (CSV)
- ✅ Power BI Dashboard (.pbix)
- ✅ Dashboard PDF
- ✅ Business Analytics Report
- ✅ Data Dictionary
- ✅ Dashboard Screenshots
- ✅ README.md

---

# Author

**Minahil Samreen**

BS Data Science

University of Engineering and Technology (UET) Lahore

Teyzix Core Internship — Data Analytics (DA-3)