import pandas as pd

# ---------------------------------
# 1. Load Dataset
# ---------------------------------
df = pd.read_csv("company_financials.csv")

print("Initial Data:")
print(df.head())

# ---------------------------------
# 2. Data Cleaning
# ---------------------------------
# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# ---------------------------------
# 3. Feature Engineering
# ---------------------------------
df["profit"] = df["revenue"] - df["expenses"]
df["profit_margin"] = (df["profit"] / df["revenue"]) * 100

# ---------------------------------
# 4. Aggregated Business Metrics
# ---------------------------------
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    total_expenses=("expenses", "sum"),
    total_profit=("profit", "sum"),
    avg_profit_margin=("profit_margin", "mean"),
    total_employees=("employees", "sum")
)

print("\nRegional Performance Summary:")
print(region_summary)

# ---------------------------------
# 5. Department-Level Insights
# ---------------------------------
dept_summary = df.groupby("department").agg(
    avg_revenue=("revenue", "mean"),
    avg_expenses=("expenses", "mean"),
    avg_profit=("profit", "mean")
)

print("\nDepartment Performance Summary:")
print(dept_summary)

# ---------------------------------
# 6. Business Insights
# ---------------------------------
best_region = region_summary["total_profit"].idxmax()
worst_region = region_summary["total_profit"].idxmin()

print("\nKey Insights:")
print("Most profitable region:", best_region)
print("Least profitable region:", worst_region)
