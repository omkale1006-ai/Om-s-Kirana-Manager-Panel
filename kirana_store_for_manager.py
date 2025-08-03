def manager_login():
    name = "Omkale@1006"
    password = "1006"
    for attempt in range(3):
        user_name = input("Enter your user name: ")
        if user_name == name:
            entered = (input("Enter Manager Password: "))
            if entered == password:
                print("Access granted.\n")
                return True
            else:
                print("Incorrect password.")
    print("Too many failed attempts. Access denied.")
    return False


def view_customers():
    with open("customer.txt", "r") as f:
        lines = f.readlines()
    
    with open("customer_info.txt", "a") as f:  # Open once in write mode
        index = 1
        print("This is the your customer info!")
        for i in range(0, len(lines), 4):  # Every 4 lines = 1 record
            if i + 1 < len(lines):  # Safe check
                name_line = lines[i].strip()
                phone_line = lines[i+1].strip()
                f.write(f"{index}. {name_line} | {phone_line}\n")
                print(f"{index}. {name_line} | {phone_line}\n")
                index += 1

def add_item():
    print("\nWelcome, Manager. Let's add a new item to your inventory.\n")
    
    item_name = input("Enter the item name: ").strip().title()

    with open("item.txt", "r") as f:
        lines = f.readlines()

    for line in lines: # error yetoy mhanun vaparaley
        parts = line.strip().split(",")
        if len(parts) != 3:
            continue  # Skip invalid lines

        name, price, stock = parts
        if item_name == name.strip().title():
            print(f"Item '{item_name}' already exists in your inventory.")
            break
    else:
        try:
            item_price = float(input("Enter the item price: "))
            item_stock = int(input("Enter the item stock quantity: "))
        except ValueError:
            print("Invalid input. Price must be a number and stock must be an integer.")
            return

        with open("item.txt", "a") as f:
            f.write(f"{item_name},{item_price},{item_stock}\n")

        print(f"Item '{item_name}' has been successfully added to your inventory.")


def update_item():
    print("\nWelcome, Manager. Let's update an item in your inventory.\n")
    
    item_name = input("Enter the item name: ").strip().title()

    with open("item.txt", "r") as f:
        lines = f.readlines()

    for index, line in enumerate(lines):
        parts = line.strip().split(",")
        if len(parts) != 3:
            continue  # Skip invalid lines

        name, price, stock = parts
        if item_name == name.strip().title():
            print(f"Item '{item_name}' found at index {index}.\n")

            try:
                new_price = float(input("Enter the updated price: "))
                new_stock = int(input("Enter the updated stock quantity: "))
            except ValueError:
                print("Invalid input. Price must be a number, and stock must be an integer.")
                return

            # Update the line at that index
            lines[index] = f"{item_name},{new_price},{new_stock}\n"

            # Write updated data back to file
            with open("item.txt", "w") as f:
                f.writelines(lines)

            print(f"Item '{item_name}' has been successfully updated.")
            break  # Exit after update
    else:
        # Else runs only if loop didn't break (i.e., item not found)
        print(f"Item '{item_name}' was not found in the inventory.")

def delete_item():
    print("\nHello, Manager! Welcome to the Inventory Management System.")
    print("Let's proceed to delete an item from your inventory.\n")
    
    item_name = input("Please enter the name of the item to delete: ").strip().title()

    with open("item.txt", "r") as f:
        lines = f.readlines()

    for index, line in enumerate(lines):
        parts = line.strip().split(",")
        if len(parts) != 3:
            continue  # Skip invalid or malformed lines

        name, price, stock = parts
        if item_name == name.strip().title():
            print(f"Item '{item_name}' has been found at position {index}. It will now be removed from the list.\n")

            del lines[index]  # Perform the deletion

            with open("item.txt", "w") as f:
                f.writelines(lines)

            print(f"The item '{item_name}' has been successfully removed from your inventory.")
            break
    else:
        print(f"Sorry, the item '{item_name}' was not found in your inventory.")

def calculate_total_sales():
    print("Welcome, Manager. Let's calculate the total sales from all customer bills.\n")

    with open("customer_bill.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()

    total_sale = 0

    for line in lines:
        if "Total Amount Payable:" in line:
            try:
                # Remove ₹ and commas if present
                amount_str = line.strip().split(":")[1]
                amount_str = amount_str.replace("₹", "").replace(",", "").strip()
                amount = float(amount_str)
                total_sale += amount
            except Exception as e:
                print(f"Error processing line: {line}")
                print(f"Details: {e}")

    print(f"\nTotal sales from all bills: ₹{total_sale}")

def clear_bill_data():
    print("\nManager, you're about to delete all bill records.")
    confirm = input("Are you sure you want to proceed? (yes/no): ").strip().lower()

    if confirm == "yes":
        with open("customer_bill.txt", "w") as f:
            f.write("")
        print("All bill data has been successfully cleared.")
    else:
        print("Action cancelled. Bill data is safe.")


if manager_login():
    while True:
        print("\nManager Menu:")
        print("1. View Customers")
        print("2. Add Item")
        print("3. Update Item")
        print("4. Delete Item")
        print("5. View Total Sales")
        print("6. Clear Bill Data")
        print("7. Logout")

        manager_choice = input("Enter your choice: ")

        if manager_choice == "1":
            view_customers()
        elif manager_choice == "2":
            add_item()
        elif manager_choice == "3":
            update_item()
        elif manager_choice == "4":
            delete_item()
        elif manager_choice == "5":
            calculate_total_sales()
        elif manager_choice == "6":
            clear_bill_data()
        elif manager_choice == "7":
            print("Logging out...")
            break
        else:
            print("Invalid choice. Please try again.")
