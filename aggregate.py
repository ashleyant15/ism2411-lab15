# Self-Assesment Questions
# 1. I think my four charts are clear and easy to understand because they have titles
# and labeled x and y axes that explain what the data represents 

# 2. The South region had the highest revenue at $605,454.95, which was 28.61% above the regional average. 
# December had the highest monthly revenue at $199,684.11, which was 26.48% above the monthly average. 
# The mean order size was $409.32, while the median was $144.99, showing that larger orders pulled the mean upward.

# 3. The hardest part of this lab as making sure each chart is included everything required
# such as the titles, axis labels, and correct formatting. 

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")

# Q1: Revenue by region
# Which region has the highest total revenue? 

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

print(region_revenue)

# The South region had the highest total revenue at $605,454.95

#Q2: Monthly revenue trend
# Which month had the highest revenue? 

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum()

plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1,13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

print(monthly_revenue)

# December had the highest revenue at $199,684.11, which was 26.48% above the monthly averge. 

# Q3: Order size distribution 
# How are order sizes distributed? 

sns.histplot(data=df, x="revenue", bins=20, color="steelblue", edgecolor="black")
plt.title("Order Size Distrubution")
plt.xlabel("Order Size($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

print("Median order size:", df["revenue"].median())
print("Mean order size:", df["revenue"].mean())

# The distrubtion is right-skewed, so the median is a better representation of a typical order because large orders increase the mean. 

# Q4: Averge order value by region 
# Which region has the highest averge order value? 
# A bar chart makes it easy to compare the average order value across regions. 

average_order = df.groupby("region")["revenue"].mean()
average_order = average_order.sort_values(ascending=False)

plt.bar(average_order.index, average_order.values, color="steelblue")
plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

print(average_order)

# The North region had the highest average order value at $454.00.

# Q5: The Seaborn histogram has lighterbars than the Matplotlib version, but both show the same distribution. 

# Q6: Multiple aggregations 

region_summary = df.groupby("region").agg(
    total_revenue = ("revenue", "sum"),
    order_count = ("revenue", "count")
)

region_summary["average_order_value"] = region_summary["total_revenue"] / region_summary["order_count"]

print(region_summary)

# The South region had the most orders at 1,465.
# The North region had the highest average order value at $454.00
