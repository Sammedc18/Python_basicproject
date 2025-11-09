print("===================================")
print("      WELCOME TO CRICKET SHOP")
print("===================================")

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

    choice = int(input("Enter your choice (1-10): "))

    if choice == 1:
        print("You bought: Cricket Bat")
        total += 2500
    elif choice == 2:
        print("You bought: Cricket Ball")
        total += 200
    elif choice == 3:
        print("You bought: Gloves")
        total += 500
    elif choice == 4:
        print("You bought: Helmet")
        total += 800
    elif choice == 5:
        print("You bought: Pads")
        total += 1200
    elif choice == 6:
        print("You bought: Shoes")
        total += 1500
    elif choice == 7:
        print("You bought: Kit Bag")
        total += 1800
    elif choice == 8:
        print("You bought: Stumps Set")
        total += 700
    elif choice == 9:
        print("You bought: Cap")
        total += 150
    elif choice == 10:
        break
    else:
        print("Invalid choice! Please enter a number between 1–10.")
        continue

    more = input("Do you want to buy more items? (yes/no): ").lower()
    if more != "yes":
        break

discount = total * 0.05
final_amount = total - discount

print("\n===================================")
print("               BILL")
print("===================================")
print(f"Total Amount:    Rs{total}")
print(f"Discount (5%):   Rs{discount}")
print(f"Final Amount:    Rs{final_amount}")
print("===================================")
print("Thank you for shopping with Cricket Shop!")
print("Visit again!")
