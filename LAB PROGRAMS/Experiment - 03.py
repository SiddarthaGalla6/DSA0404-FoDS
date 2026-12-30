import numpy as np
house_data = np.array([
    [3, 1800, 250000],
    [5, 2900, 460000],
    [4, 2200, 320000],
    [6, 3400, 540000],
    [2, 1200, 190000],
    [5, 2750, 425000]
])
houses_over_4_bed = house_data[house_data[:, 0] > 4]
average_sale_price = np.mean(houses_over_4_bed[:, 2])
print("House Dataset (Bedrooms, Sq. Ft., Sale Price):")
print(house_data)
print("\nHouses with More Than 4 Bedrooms:")
print(houses_over_4_bed)
print(f"\nNumber of Houses (> 4 Bedrooms): {len(houses_over_4_bed)}")
print(f"Average Sale Price (> 4 Bedrooms): ${average_sale_price:,.2f}")
