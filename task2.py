import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
data = pd.read_csv("Cleaned_Superstore.csv")

# Display first 5 rows
print("FIRST 5 ROWS")
print(data.head())

# Summary statistics
print("\nSUMMARY STATISTICS")
print(data.describe())

# Total Sales
total_sales = data['sales'].sum()
print("\nTOTAL SALES:", total_sales)

# Total Profit
total_profit = data['profit'].sum()
print("TOTAL PROFIT:", total_profit)

# Top 5 Categories by Sales
top_categories = data.groupby('category')['sales'].sum().sort_values(ascending=False)

print("\nTOP CATEGORIES")
print(top_categories)

# Sales by Category Chart
top_categories.plot(kind='bar')

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.show()

# Profit by Segment
segment_profit = data.groupby('segment')['profit'].sum()

print("\nPROFIT BY SEGMENT")
print(segment_profit)

# Profit by Segment Chart
segment_profit.plot(kind='bar')

plt.title("Profit by Segment")
plt.xlabel("Segment")
plt.ylabel("Profit")

plt.show()

# Correlation
correlation = data[['sales', 'profit', 'quantity']].corr()

print("\nCORRELATION MATRIX")
print(correlation)

print("\nEDA COMPLETED SUCCESSFULLY")