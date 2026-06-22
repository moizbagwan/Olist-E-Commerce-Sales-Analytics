# 📊 Olist E-Commerce Sales Analytics

## Overview

This project presents an end-to-end Data Analytics workflow using the Brazilian E-Commerce Public Dataset by Olist.

The project demonstrates how raw transactional data can be transformed into business insights through database management, SQL analysis, customer segmentation, statistical testing, and reporting.

### Analytics Pipeline

CSV Files → SQLite Database → SQL Analysis → Python EDA → RFM Segmentation → CLV Analysis → Business Insights → Reporting Datasets

---

## Objectives

* Analyze customer purchasing behavior
* Track revenue trends and growth
* Identify high-value customer segments
* Evaluate delivery performance
* Measure customer satisfaction
* Estimate Customer Lifetime Value (CLV)
* Generate business-ready datasets for dashboards and reporting

---

## Dataset

Dataset: Brazilian E-Commerce Public Dataset by Olist

The dataset contains:

* Customers
* Orders
* Order Items
* Products
* Payments
* Reviews
* Sellers
* Geolocation Information

**Note:** Raw source CSV files are not included in this repository to keep the project lightweight.

---

## Database Creation

All raw CSV files were imported into a SQLite database:

```text
olist.db
```

Using Python and Pandas, multiple CSV datasets were transformed into relational tables for SQL-based analytics.

---

## Data Quality Assessment

Performed:

* Missing Value Analysis
* Duplicate Record Detection
* Data Consistency Validation
* Review Data Investigation

---

## Revenue Analytics

Analyzed:

* Monthly Revenue Trends
* Order Volume Trends
* Month-over-Month Growth
* Rolling Average Revenue

### Business Value

* Understand business growth
* Detect seasonal patterns
* Support forecasting decisions

---

## RFM Customer Segmentation

Customers were segmented using:

### Recency

How recently a customer purchased.

### Frequency

How often a customer purchases.

### Monetary

How much revenue a customer generates.

### Segments

* Champions
* Loyal Customers
* Potential Loyalists
* New Customers
* At Risk Customers
* Lost Customers

### Business Value

* Customer Retention
* Personalized Marketing
* Customer Prioritization

---

## Delivery Performance Analysis

Evaluated:

* Early Deliveries
* On-Time Deliveries
* Late Deliveries

Compared delivery performance against customer review scores.

### Business Value

* Measure logistics efficiency
* Improve customer experience

---

## Statistical Analysis

Performed T-Test Analysis to evaluate whether delivery delays significantly impact customer review scores.

### Business Value

Supports data-driven operational decisions.

---

## Customer Lifetime Value (CLV)

Estimated CLV using:

```text
CLV = Average Order Value × Orders per Year × Customer Lifespan
```

Analyzed CLV across customer segments.

### Business Value

* Identify high-value customers
* Improve retention strategy
* Optimize marketing investments

---

## Generated Outputs

The analysis produced reporting-ready datasets:

* category_monthly_merged.csv
* state_quarterly_merged.csv
* rfm_segments.csv
* clv_by_segment.csv
* delivery_review_analysis.csv
* business_tracker.xlsx

---

## Technologies Used

### Programming

* Python

### Libraries

* Pandas
* NumPy
* Matplotlib
* Seaborn

### Database

* SQLite
* SQL

### Reporting

* Excel
* CSV Exports

---

## Key Insights

### Customer Insights

* A small percentage of customers generate a large share of revenue.
* Loyal customers contribute significantly to business growth.

### Revenue Insights

* Revenue fluctuates across months.
* Rolling averages reveal long-term trends.

### Delivery Insights

* Late deliveries are associated with lower review scores.
* Faster delivery improves customer satisfaction.

### CLV Insights

* High-value customer segments generate substantially greater lifetime value.

---

## Project Structure

```text
Olist-Ecommerce-Sales-Analytics/

├── Olist E-Commerce Sales Analytics.ipynb
├── app.py
├── README.md
├── business_tracker.xlsx

├── category_monthly_merged.csv
├── clv_by_segment.csv
├── delivery_review_analysis.csv
├── rfm_segments.csv
├── state_quarterly_merged.csv

└── olist.db
```

---

## Skills Demonstrated

* SQL Querying
* Database Management
* Data Cleaning
* Exploratory Data Analysis (EDA)
* Customer Segmentation
* Statistical Testing
* Customer Lifetime Value Modeling
* Business Analytics
* Data Visualization
* KPI Reporting

---

## Author

**Abdul Moiz Bagwan**

Aspiring Data Analyst | Python | SQL | Statistics | Business Analytics

GitHub: [https://github.com/moizbagwan](https://github.com/moizbagwan)
