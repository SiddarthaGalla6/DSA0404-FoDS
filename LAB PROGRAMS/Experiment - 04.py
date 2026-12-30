import numpy as np
quarters = ["Q1", "Q2", "Q3", "Q4"]
sales_data = np.array([120000, 145000, 160000, 198000])
total_sales = np.sum(sales_data)
percentage_increase = ((sales_data[3] - sales_data[0]) / sales_data[0]) * 100
print("Quarterly Sales Data:")
for quarter, amount in zip(quarters, sales_data):
    print(f"  {quarter}: ${amount:,.2f}")
print(f"\nTotal Annual Sales: ${total_sales:,.2f}")
print(f"Percentage Increase (Q1 to Q4): {percentage_increase:.2f}%")
