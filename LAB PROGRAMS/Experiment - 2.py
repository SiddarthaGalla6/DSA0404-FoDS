import numpy as np
sales_data = np.array([
    [100, 150, 200],
    [250, 300, 350],
    [120, 180, 240]
])
average_price = np.mean(sales_data)
print("Sales Data:")
print(sales_data)
print("Average Price of Products Sold:", average_price)
