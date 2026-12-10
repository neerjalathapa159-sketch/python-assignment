prices ={"tea": 20, "coffee": 50,

          "samosa": 25}

prices["momo"] = 150            # new item​

print("Menu:", prices)
item = input("What do you want? ")

qty = int(input("How many? "))
price = prices.get(item, 0)

print("Price of one: Rs.", price)

print("Total bill: Rs.", price * qty)

print("Cheapest:", min(prices.values()))
print("Costliest:", max(prices.values()))
print("Names:",(sorted(prices)))
