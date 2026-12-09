import pandas as pd

df = pd.read_csv("sales.csv")

# Check data quality
print(df.info())
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Rating"] = df["Rating"].fillna(df["Rating"].median())
df["CustomerAge"] = df["CustomerAge"].fillna(df["CustomerAge"].mean())

# Convert date column
df["Date"] = pd.to_datetime(df["Date"])

# Create Revenue column
df["Revenue"] = df["Quantity"] * df["UnitPrice"] * (1 - df["Discount"])

print(df.head())


# Revenue by category
category_revenue = df.groupby("Category")["Revenue"].sum()
print(category_revenue)

# Revenue by region
region_revenue = df.groupby("Region")["Revenue"].sum()
print(region_revenue)

# Top 5 orders
top5_orders = df.sort_values("Revenue", ascending=False).head(5)
print(top5_orders)

# Descriptive statistics
print(df["Revenue"].describe())

# Mean, Median, Standard Deviation
print("Mean:", df["Revenue"].mean())
print("Median:", df["Revenue"].median())
print("Std Deviation:", df["Revenue"].std())

# Correlation matrix
numeric_cols = ["Quantity","UnitPrice","Discount","Revenue","Rating"]
correlation = df[numeric_cols].corr()
print(correlation)

# IQR Outlier Detection
Q1 = df["Revenue"].quantile(0.25)
Q3 = df["Revenue"].quantile(0.75)

IQR = Q3 - Q1

outliers = df[
    (df["Revenue"] < Q1 - 1.5*IQR) |
    (df["Revenue"] > Q3 + 1.5*IQR)
]

print("Number of outliers:", len(outliers))

import matplotlib.pyplot as plt
import seaborn as sns

# Bar Chart
df.groupby("Category")["Revenue"].sum().plot(kind="bar")
plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.show()

# Histogram
plt.hist(df["Revenue"], bins=20)
plt.title("Revenue Distribution")
plt.show()

# Scatter Plot
plt.scatter(df["UnitPrice"], df["Revenue"])
plt.title("Unit Price vs Revenue")
plt.xlabel("Unit Price")
plt.ylabel("Revenue")
plt.show()

# Box Plot
sns.boxplot(x="Category", y="Revenue", data=df)
plt.title("Revenue by Category")
plt.show()

# Heatmap
sns.heatmap(correlation, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

import plotly.express as px

plot_df = df.groupby(
    ["Region", "Category"],
    as_index=False
)["Revenue"].sum()

fig = px.bar(
    plot_df,
    x="Region",
    y="Revenue",
    color="Category",
    barmode="group",
    title="Revenue by Region and Category"
)

fig.show()

fig.write_html("dashboard.html")