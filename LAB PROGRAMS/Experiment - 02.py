import numpy as np
products = ["Product A", "Product B", "Product C"]
sales_data = np.array([
    [120.50, 135.00, 128.75],
    [85.00, 92.25, 88.50],
    [210.00, 195.50, 205.25]
])
overall_average = np.mean(sales_data)
product_averages = np.mean(sales_data, axis=1)
print("Monthly Product Sales Matrix (Rows: Products, Cols: Sales Prices):")
print(sales_data)
print("\nAverage Price per Product:")
for product, avg in zip(products, product_averages):
    print(f"  {product:<10}: ${avg:.2f}")
print(f"\nAverage Price of All Products Sold: ${overall_average:.2f}")
