import pandas as pd
order_data = pd.DataFrame({
    "customer_id": [101, 102, 101, 103, 102, 101, 104],
    "order_date": ["2026-01-05", "2026-01-08", "2026-01-12", "2026-01-15", "2026-01-18", "2026-01-22", "2026-01-25"],
    "product_name": ["Laptop", "Mouse", "Keyboard", "Laptop", "Keyboard", "Mouse", "Monitor"],
    "order_quantity": [1, 2, 1, 2, 3, 4, 1]
})
order_data["order_date"] = pd.to_datetime(order_data["order_date"])
orders_per_customer = order_data.groupby("customer_id").size()
avg_qty_per_product = order_data.groupby("product_name")["order_quantity"].mean()
earliest_date = order_data["order_date"].min().strftime("%Y-%m-%d")
latest_date = order_data["order_date"].max().strftime("%Y-%m-%d")
print("Order Dataset:")
print(order_data.to_string(index=False))
print("\n1. Total Orders Made by Each Customer:")
for cust_id, count in orders_per_customer.items():
    print(f"  Customer {cust_id}: {count}")
print("\n2. Average Order Quantity for Each Product:")
for product, avg_qty in avg_qty_per_product.items():
    print(f"  {product:<10}: {avg_qty:.2f}")
print(f"\n3. Earliest Order Date: {earliest_date}")
print(f"   Latest Order Date  : {latest_date}")
