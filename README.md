# Zara Sales & Inventory Analysis

Business intelligence and retail analytics project using Python, Pandas, Power BI, and data visualisation techniques to investigate sales performance, seasonal inventory trends, and revenue drivers.

---

# Project Overview

This project analyses Zara sales and inventory data to identify key revenue drivers and investigate why seasonal products generate slightly higher revenue than non-seasonal products.

The project combines exploratory data analysis, business hypothesis testing, and interactive dashboard development to generate actionable business insights.

---

# Business Questions Explored

This analysis investigates:

* Do seasonal products generate more revenue than non-seasonal products?
* Are seasonal products more expensive?
* Are seasonal products promoted more frequently?
* Does product placement influence revenue?
* Which product types generate the most revenue?
* How does product mix differ between seasonal and non-seasonal inventory?

---

# Tools Used

* Python
* Pandas
* Matplotlib
* Power BI
* VS Code
* Git & GitHub

---

# Key Analyses

## 1. Seasonal vs Non-Seasonal Revenue

Compared revenue performance between seasonal and non-seasonal inventory.

## 2. Price Analysis

Investigated whether higher prices contributed to stronger seasonal performance.

## 3. Promotion Analysis

Compared promotion rates across seasonal and non-seasonal products.

## 4. Product Mix Analysis

Examined differences in product composition between seasonal and non-seasonal inventory.

## 5. Product Position Analysis

Investigated whether store placement influenced revenue generation.

## 6. Revenue by Product Type

Identified the highest revenue-generating product categories within Zara's inventory.

---

# Key Insights

* Seasonal products generated slightly higher overall revenue than non-seasonal products.
* Average product prices were nearly identical across seasonal and non-seasonal inventory.
* Promotion rates were almost identical across both groups.
* Product position showed little impact on average revenue generation.
* Jackets generated over $26 million in revenue and were the strongest-performing product type.
* Seasonal inventory contained a significantly higher proportion of sweaters, which were the second-highest revenue-generating product type.
* Product mix appears to be a stronger explanation for seasonal revenue differences than pricing, promotions, or product placement.

---

# Power BI Dashboard

The dashboard allows users to explore:

* Revenue by Product Type
* Revenue by Product Position
* Seasonal vs Non-Seasonal Revenue
* Product Mix by Seasonality

### Dashboard Screenshot

![Power BI Dashboard](screenshots/powerbi_dashboard.png)

---

# Example Visualisations

## Revenue by Product Type

![Revenue by Product Type](screenshots/revenue_by_product_type.png)

---

# Skills Demonstrated

* Exploratory Data Analysis (EDA)
* Business Intelligence Analysis
* Hypothesis Testing
* Data Cleaning
* Feature Engineering
* Revenue Analysis
* Data Visualisation
* Dashboard Design
* Power BI Reporting
* GitHub Project Management

---

# Project Structure

```plaintext
zara_sales_and_inventory_analysis/
│
├── data/
│   ├── Zara_Sales_Analysis.csv
│   └── dashboard_data.csv
│
├── powerbi
│   ├── zara_sales_dashboard.pbix
|
├── screenshots/
│   ├── revenue_by_product_type.png
│   └── powerbi_dashboard.png
│
├── analysis.py
├── README.md
└── requirements.txt
```

---

# How To Run

1. Clone the repository

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the analysis script

```bash
python analysis.py
```

4. Open the Power BI dashboard

```plaintext
zara_sales_dashboard.pbix
```
