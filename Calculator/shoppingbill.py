item = input("Item name: ")
price = float(input("Price: "))
count = int(input("Quantity: "))

subtotal = price * count
tax = subtotal * 0.13
total = subtotal + tax

print("\n--- RECEIPT ---")
print(f"Item: {item}")
print(f"Price: ${price:.2f}")
print(f"Quantity: {count}")
print(f"Subtotal: ${subtotal:.2f}")
print(f"VAT: ${tax:.2f}")
print(f"Total: ${total:.2f}")