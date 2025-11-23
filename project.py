print("===================================")
print("      WELCOME TO CRICKET SHOP")
print("===================================")

cart = []
total = 0

while True:
    print("\n----------- MENU -----------")
    print("1. Cricket Bat        - Rs2500")
    print("2. Cricket Ball       - Rs200")
    print("3. Gloves             - Rs500")
    print("4. Helmet             - Rs800")
    print("5. Pads               - Rs1200")
    print("6. Shoes              - Rs1500")
    print("7. Kit Bag            - Rs1800")
    print("8. Stumps Set         - Rs700")
    print("9. Cap                - Rs150")
    print("10. Exit")
    print("-----------------------------")

    try:
        choice = int(input("Enter your choice (1-10): "))
    except ValueError:
        print("Invalid input! Please enter a number between 1–10.")
        continue

    if choice == 10:
        break

    try:
        quantity = int(input("Enter quantity: "))
    except ValueError:
        print("Invalid quantity! Please enter a number.")
        continue

    if choice == 1:
        item, price = "Cricket Bat", 2500
    elif choice == 2:
        item, price = "Cricket Ball", 200
    elif choice == 3:
        item, price = "Gloves", 500
    elif choice == 4:
        item, price = "Helmet", 800
    elif choice == 5:
        item, price = "Pads", 1200
    elif choice == 6:
        item, price = "Shoes", 1500
    elif choice == 7:
        item, price = "Kit Bag", 1800
    elif choice == 8:
        item, price = "Stumps Set", 700
    elif choice == 9:
        item, price = "Cap", 150
    else:
        print("Invalid choice! Please enter between 1–10.")
        continue

    amount = price * quantity
    total += amount
    cart.append((item, quantity, amount))

    print(f"You bought {quantity} quantities of {item} (Total Rs{amount})")

    more = input("Do you want to buy more items? (yes/no): ").lower()
    if more != "yes":
        break

# -------------------------------
# PAYMENT SECTION
# -------------------------------

print("\n----------- PAYMENT OPTIONS -----------")
print("1. Cash")
print("2. UPI")
print("3. Credit/Debit Card")
print("--------------------------------------")

try:
    pay_choice = int(input("Select payment method (1-3): "))
except ValueError:
    print("Invalid input! Defaulting to Cash.")
    pay_choice = 1

if pay_choice == 1:
    payment_method = "Cash"
elif pay_choice == 2:
    payment_method = "UPI"
elif pay_choice == 3:
    payment_method = "Credit/Debit Card"
else:
    payment_method = "Unknown"

discount = total * 0.05
final_amount = total - discount

print("\n===================================")
print("               BILL")
print("===================================")
for item, qty, amt in cart:
    print(f"{item:15} x{qty:<3} = Rs{amt}")
print("-----------------------------------")
print(f"Total Amount:    Rs{total}")
print(f"Discount (5%):   Rs{discount}")
print(f"Final Amount:    Rs{final_amount}")
print(f"Payment Method:  {payment_method}")
print("===================================")
print("Thank you for shopping with Cricket Shop!")
print("Visit again!")
