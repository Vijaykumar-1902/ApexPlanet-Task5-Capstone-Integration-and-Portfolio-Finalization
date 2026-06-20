import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv(r"C:\Users\malla\Desktop\ApexPlanet\Task1\ApexPlanet_DataAnalytics_Dataset.csv")
print("="*60)
print("TASK 5 : CAPSTONE INTEGRATION & PORTFOLIO FINALIZATION")
print("="*60)

# Convert Date
df['Order_Date'] = pd.to_datetime(
    df['Order_Date'],
    dayfirst=True
)
# Overall KPIs
total_orders = len(df)
total_customers = df['Customer_ID'].nunique()
total_revenue = df['Total_Sales'].sum()
avg_order_value = df['Total_Sales'].mean()

print("\nOVERALL BUSINESS SUMMARY")
print("-"*40)
print("Total Orders :", total_orders)
print("Total Customers :", total_customers)
print("Total Revenue :", round(total_revenue, 2))
print("Average Order Value :", round(avg_order_value, 2))

# Top Product
top_product = (
    df.groupby('Product')['Total_Sales']
    .sum()
    .sort_values(ascending=False)
)

print("\nTOP PRODUCTS")
print(top_product.head())

# Top Category
top_category = (
    df.groupby('Category')['Total_Sales']
    .sum()
    .sort_values(ascending=False)
)

print("\nTOP CATEGORIES")
print(top_category)

# Top City
top_city = (
    df.groupby('City')['Total_Sales']
    .sum()
    .sort_values(ascending=False)
)

print("\nTOP CITIES")
print(top_city)

# Monthly Revenue
df['Month'] = df['Order_Date'].dt.month

monthly_sales = (
    df.groupby('Month')['Total_Sales']
    .sum()
)

print("\nMONTHLY SALES")
print(monthly_sales)

# Chart 1
plt.figure(figsize=(8,5))
top_category.plot(kind='bar')
plt.title("Revenue by Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("Category_Revenue.png")
plt.show()

# Chart 2
plt.figure(figsize=(8,5))
top_city.plot(kind='bar')
plt.title("Revenue by City")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("City_Revenue.png")
plt.show()

# Chart 3
plt.figure(figsize=(8,5))
monthly_sales.plot(kind='line', marker='o')
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("Monthly_Revenue.png")
plt.show()

# Final Portfolio Report
with open("Portfolio_Report.txt", "w") as report:

    report.write("APEXPLANET DATA ANALYTICS INTERNSHIP\n")
    report.write("CAPSTONE PORTFOLIO REPORT\n\n")

    report.write(f"Total Orders : {total_orders}\n")
    report.write(f"Total Customers : {total_customers}\n")
    report.write(f"Total Revenue : {total_revenue:.2f}\n")
    report.write(f"Average Order Value : {avg_order_value:.2f}\n\n")

    report.write("Top Categories\n")
    report.write(str(top_category))
    report.write("\n\n")

    report.write("Top Cities\n")
    report.write(str(top_city))
    report.write("\n\n")

    report.write("Top Products\n")
    report.write(str(top_product.head()))

print("\nTASK 5 COMPLETED SUCCESSFULLY")
print("Generated Files:")
print("1. Category_Revenue.png")
print("2. City_Revenue.png")
print("3. Monthly_Revenue.png")
print("4. Portfolio_Report.txt")