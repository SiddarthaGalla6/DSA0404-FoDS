item_prices = [5.00, 2.50, 8.00, 4.00, 3.00]
item_quantities = [2, 4, 2, 2, 2]
discount_rate = 10
tax_rate = 8
subtotal = sum(price * qty for price, qty in zip(item_prices, item_quantities))
discount_amount = subtotal * (discount_rate / 100)
discounted_total = subtotal - discount_amount
tax_amount = discounted_total * (tax_rate / 100)
final_total = discounted_total + tax_amount
print("Itemized Purchase Summary:")
for idx, (price, qty) in enumerate(zip(item_prices, item_quantities), start=1):
    print(f"  Item {idx}: ${price:.2f} x {qty} = ${price * qty:.2f}")
print(f"\nSubtotal              : ${subtotal:.2f}")
print(f"Discount ({discount_rate}%)        : -${discount_amount:.2f}")
print(f"Total After Discount  : ${discounted_total:.2f}")
print(f"Tax ({tax_rate}%)              : +${tax_amount:.2f}")
print(f"\nTotal Cost to Customer: ${final_total:.2f}")
