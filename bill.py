menu = {"Idli": 40, 
        "Dosa": 70, 
        "Biryani": 180}

for item, price in menu.items():
    print(item, "-", price)

name = input("\nCustomer name: ")
item = input("Food item: ")
qty = int(input("Quantity: "))

total = menu[item] * qty

print("\nCustomer:", name)
print("Item:", item)
print("Quantity:", qty)
print("Total Bill: Rs.", total)