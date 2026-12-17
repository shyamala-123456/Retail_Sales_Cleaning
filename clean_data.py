import pandas as pd

# Load dataset
df = pd.read_csv("Retail_Sales_Cleaning/retail-sales-raw.csv")

# Display dataset
print("Original Dataset:")
print(df)

# Check duplicate Order IDs
print("\nDuplicate Records:")
print(df[df.duplicated("Order_ID", keep=False)])

# Check invalid dates
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

print("\nInvalid Dates:")
print(df[df["Date"].isna()])

# Check missing prices
print("\nMissing Prices:")
print(df[df["Price"].isna()])

# Remove duplicate records
df = df.drop_duplicates(subset="Order_ID")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Convert Price and Quantity
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")

# Remove missing values
df = df.dropna()

# Display cleaned dataset
print("\nCleaned Dataset:")
print(df)

# Save cleaned dataset
df.to_csv("retail-sales-cleaned.csv", index=False)

print("\nData Cleaning Completed Successfully!")

# Data Analysis

# Total Sales
df["Total_Sales"] = df["Price"] * df["Quantity"]

print("\nTotal Sales:")
print(df["Total_Sales"].sum())

# Product-wise Sales
print("\nProduct-wise Sales:")
print(df.groupby("Product")["Total_Sales"].sum())

# Best Selling Product
print("\nBest Selling Product:")
print(df.groupby("Product")["Quantity"].sum().idxmax())

# Average Sales
print("\nAverage Sales:")
print(df["Total_Sales"].mean())

# Data Analysis

df["Total_Sales"] = df["Price"] * df["Quantity"]

print("\nTotal Sales:")
print(df["Total_Sales"].sum())

print("\nProduct-wise Sales:")
print(df.groupby("Product")["Total_Sales"].sum())

print("\nBest Selling Product:")
print(df.groupby("Product")["Quantity"].sum().idxmax())

print("\nAverage Sales:")
print(df["Total_Sales"].mean())