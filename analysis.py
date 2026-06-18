import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv(
    "data/Zara_Sales_Analysis.csv",
    sep=";"
)

# ==========================================
# DATA EXPLORATION
# ==========================================

print("\n=== Dataset Preview ===")
print(df.head())

print("\n=== Dataset Shape ===")
print(df.shape)

print("\n=== Columns ===")
print(df.columns)

print("\n=== Data Types ===")
print(df.dtypes)

print("\n=== Missing Values ===")
print(df.isnull().sum())

print("\n=== Summary Statistics ===")
print(df.describe())

# ==========================================
# FEATURE ENGINEERING
# ==========================================

# Revenue = Price × Sales Volume
df["Revenue"] = df["price"] * df["Sales Volume"]

# Convert Promotion to binary for rate calculations
df["Promoted"] = df["Promotion"].map({
    "Yes": 1,
    "No": 0
})

print("\n=== Revenue Sample ===")
print(
    df[
        ["Product Category",
         "price",
         "Sales Volume",
         "Revenue"]
    ].head()
)

# ==========================================
# ANALYSIS 1
# SEASONAL VS NON-SEASONAL REVENUE
# ==========================================

seasonal_revenue = (
    df.groupby("Seasonal")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n=== Revenue by Seasonal Products ===")
print(seasonal_revenue)

# ==========================================
# ANALYSIS 2
# AVERAGE PRICE COMPARISON
# ==========================================

seasonal_price = (
    df.groupby("Seasonal")["price"]
    .mean()
)

print("\n=== Average Price by Seasonal Products ===")
print(seasonal_price)

# ==========================================
# ANALYSIS 3
# PROMOTION ANALYSIS
# ==========================================

print("\n=== Promotion Counts ===")
print(df["Promotion"].value_counts())

promotion_rate = (
    df.groupby("Seasonal")["Promoted"]
    .mean()
    * 100
)

print("\n=== Promotion Rate (%) ===")
print(promotion_rate.round(2))

# ==========================================
# ANALYSIS 4
# PRODUCT MIX ANALYSIS
# ==========================================

print("\n=== Product Type Counts ===")
print(df["terms"].value_counts())

product_mix = (
    pd.crosstab(
        df["terms"],
        df["Seasonal"],
        normalize="columns"
    ) * 100
)

print("\n=== Product Mix (%) ===")
print(product_mix.round(2))

# ==========================================
# ANALYSIS 5
# PRODUCT POSITION ANALYSIS
# ==========================================

revenue_by_position = (
    df.groupby("Product Position")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n=== Total Revenue by Product Position ===")
print(revenue_by_position)

average_revenue_by_position = (
    df.groupby("Product Position")["Revenue"]
    .mean()
    .sort_values(ascending=False)
)

print("\n=== Average Revenue by Product Position ===")
print(average_revenue_by_position)

# ==========================================
# ANALYSIS 6
# REVENUE BY PRODUCT TYPE
# ==========================================

revenue_by_term = (
    df.groupby("terms")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n=== Revenue by Product Type ===")
print(revenue_by_term)

# ==========================================
# VISUALISATION
# REVENUE BY PRODUCT TYPE
# ==========================================

plt.figure(figsize=(10, 6))

revenue_by_term.sort_values().plot(
    kind="barh"
)

plt.xlabel("Revenue")
plt.ylabel("Product Type")
plt.title("Revenue by Product Type")

plt.tight_layout()

plt.savefig(
    "screenshots/revenue_by_product_type.png",
    bbox_inches="tight"
)

plt.show()

# ==========================================
# SAVE DASHBOARD DATA FOR POWERBI
# ==========================================

df.to_csv(
    "data/dashboard_data.csv",
    index=False
)