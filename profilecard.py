name = input("Full name: ").strip().title()
birth_year = int(input("Birth year: "))

age = 2026 - birth_year
is_long = len(name.replace(" ", "")) > 10

print("\n--- PROFILE CARD ---")
print(f"Name: {name.upper()}")
print(f"Age: {age}")
print(f"Is the name long? {is_long}")