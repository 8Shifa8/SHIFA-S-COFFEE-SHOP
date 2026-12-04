inventory = [
    {"ID": "001", "name": "Coffee", "category": "Drinks", "cost": 12, "stock": 20},
    {"ID": "002", "name": "Tea", "category": "Drinks", "cost": 10, "stock": 20},
    {"ID": "003", "name": "Latte", "category": "Drinks", "cost": 16, "stock": 15},
    {"ID": "004", "name": "Juice", "category": "Drinks", "cost": 14, "stock": 12},
    {"ID": "005", "name": "Croissant", "category": "Snacks", "cost": 9, "stock": 25},
    {"ID": "006", "name": "Muffin", "category": "Snacks", "cost": 8, "stock": 18},
    {"ID": "007", "name": "Cookie", "category": "Snacks", "cost": 5, "stock": 30},
    {"ID": "008", "name": "Sandwich", "category": "Meals", "cost": 22, "stock": 10},
    {"ID": "009", "name": "Pasta", "category": "Meals", "cost": 28, "stock": 8},
    {"ID": "010", "name": "Salad", "category": "Meals", "cost": 20, "stock": 3},
]
categories = ["Drinks", "Snacks", "Meals"]
customers = {"C1": "Jane"}
category_distribution = {"Drinks": 13, "Snacks": 20, "Meals": 10}
loyalty_points = {"C1": 101}
employees = {"E1": "Reyhaan", "E2": "Shyama"}
discounts = {1: "STUDENT10", 2: "EXAM15", 3: "SHIFA20"}
orders = {
    "C1": {
        "O1": {"item": "Coffee", "first cost": 12, "quantity": 1},
        "O2": {"item": "Tea", "first cost": 20, "quantity": 2},
    }
}


# Exception Handling
def read_number(prompt, low, high):
    """Keep asking until the user types a whole number from low to high."""
    valid = False
    while not valid:
        try:
            number = int(input(prompt))
            if number < low:
                print("Number must be at least " + str(low) + ".")
            elif number > high:
                print("Number must be at most " + str(high) + ".")
            else:
                valid = True
        except ValueError:
            print("Please enter a whole number.")
    return number


def read_text(prompt):
    """Keep asking until the user types something that is not empty."""
    text = ""
    while text == "":
        text = input(prompt).strip()
        if text == "":
            print("This cannot be empty.")
    return text


####################################################################################################################
# Inventory Module
####################################################################################################################


# ADDING AN ITEM OR UPDATING STOCK
def add_item():
    employee_id = read_text("Employee ID: ").upper()
    if employee_id in employees.keys():
        ID = str(read_number("Enter item ID: ", 1, 100)).zfill(3)
        for item in inventory:
            if item["ID"] == ID:
                print("Item already exists.")
                return

        name = read_text("Name: ")
        category = read_text("Category: ")
        if category not in categories:
            print("Invalid category.")
            return
        cost = read_number("Cost: ", 1, 9999)
        stock = read_number("Stock: ", 1, 9999)

        inventory.append(
            {"ID": ID, "name": name, "category": category, "cost": cost, "stock": stock}
        )
        print("Item added!")
    else:
        print("Invalid employee ID.")


def restock_item():
    employee_ID = read_text("Employee ID: ").upper()
    if employee_ID in employees.keys():
        item_ID = str(read_number("Item ID: ", 1, 9999)).zfill(3)
        for item in inventory:
            if item["ID"] == item_ID:
                item["stock"] += read_number("Stock to add: ", 1, 9999)
                print("Stock updated!")
                return
        print("Invalid item ID.")

    else:
        print("Invalid employee ID.")


def list_menu():
    print(f"{'ID':<10}{'NAME':<10}{'CATEGORY':<10}{'COST':<15}{'STOCK':<10}")
    for item in inventory:
        print(
            f"{item['ID']:<10}{item['name']:<10}{item['category']:<10}{item['cost']:<15}{item['stock']:<10}"
        )


def search_item():
    item_title = read_text("Item ID or name: ").capitalize()
    if item_title.isdigit():
        item_title = item_title.zfill(3)
    for item in inventory:
        if item["ID"] == item_title or item["name"] == item_title:
            print(f"{'ID':<10}{'NAME':<10}{'CATEGORY':<10}{'COST':<15}{'STOCK':<10}")
            print(
                f"{item['ID']:<10}{item['name']:<10}{item['category']:<10}{item['cost']:<15}{item['stock']:<10}"
            )
            return
    print("Item not found.")


####################################################################################################################
# Customer Module
####################################################################################################################


def add_customer():
    ID = read_text("Customer ID: ").upper()
    if ID in customers.keys():
        print("Customer already exists.")
        return

    name = read_text("Name: ")
    customers[ID] = name
    print("Customer added!")
    return customers


####################################################################################################################
# Order Module
####################################################################################################################


def place_order():
    customer = read_text("Customer ID: ").upper()
    if customer not in customers.keys():
        print("Customer does not exist.")
        return

    order_id = read_text("Order ID: ").upper()
    for cust in orders.values():
        if order_id in cust.keys():
            print("Order already exists.")
            return

    name = read_text("Item name: ").capitalize()
    found = None
    for item in inventory:
        if item["name"] == name:
            found = item

    if found is None:
        print("Item does not exist.")
        return

    quantity = read_number("Quantity: ", 1, 9999)

    item = found
    cost = item["cost"] * quantity

    if item["stock"] < quantity:
        print("Not enough stock.")
        return

    if item["category"] == "Drinks":
        category_distribution["Drinks"] += 1
    elif item["category"] == "Snacks":
        category_distribution["Snacks"] += 1
    elif item["category"] == "Meals":
        category_distribution["Meals"] += 1

    if customer not in orders:
        orders[customer] = {}
    orders[customer][order_id] = {
        "item": name,
        "quantity": quantity,
        "first cost": cost,
    }

    item["stock"] -= quantity
    print("Order placed!")
    return


def check_out():
    customer = read_text("Customer ID: ").upper()
    if customer not in orders or len(orders[customer]) == 0:
        print("You don't have an order.")
        return
    print(f"{'ORDER ID':<10}{'NAME':<10}{'FIRST COST':<10}{'QUANTITY':<15}")
    for order_id, details in orders[customer].items():
        print(
            f"{order_id:<10}{details['item']:<10}{details['first cost']:<10}{details['quantity']:<15}"
        )
    order_id = read_text("Order ID: ").upper()
    if order_id not in orders[customer]:
        print("This order does not exist.")
        return

    details = orders[customer][order_id]
    total = details["first cost"]

    code = read_text("Enter discount code (type NO if you don't have one): ").upper()
    if code == discounts[1]:
        total *= 0.90
    elif code == discounts[2]:
        total *= 0.85
    elif code == discounts[3]:
        total *= 0.80
    elif code != "NO":
        print("Invalid discount code.")

    if customer not in loyalty_points:
        loyalty_points[customer] = 0

    if loyalty_points[customer] >= 100 and total > 10:
        total -= 10
        loyalty_points[customer] -= 100
        print("LOYALTY POINTS USED!")

    print(f"{'ORDER ID':<10}{'NAME':<10}{'TOTAL':<10}{'QUANTITY':<15}")
    print(f"{order_id:<10}{details['item']:<10}{total:<10.2f}{details['quantity']:<15}")

    print("PROCEED TO PAYMENT")
    number = read_text("Card number: ")
    pin = read_text("Card pin: ")
    print("PAYMENT SUCCESSFUL!")
    del orders[customer][order_id]


####################################################################################################################
# Stats Module
####################################################################################################################


def display_revenue_chart():
    print(f"Drinks | {'#'*category_distribution['Drinks']}\n")
    print(f"Snacks | {'#'*category_distribution['Snacks']}\n")
    print(f"Meals | {'#'*category_distribution['Meals']}\n")


coffee = """
      #   #   #
       #   #   #
     ###############
     #             ###
     #             # #
     #             # #
     #             ###
      #           #
       ###########
     ###############
"""

print("WELCOME TO SHIFA'S CAFE!!")
print(coffee)


choice = 0
while choice != 9:
    print("#INVENTORY MODULE#")
    print("1.Add Item")
    print("2.Restock Item")
    print("3.List Menu")
    print("4.Search Item")
    print()
    print("#CUSTOMER MODULE#")
    print("5.Add Customer")
    print()
    print("#ORDER MODULE#")
    print("6.Place Order")
    print("7.Check Out")
    print()
    print("#STATS MODULE#")
    print("8.Display Revenue Chart")
    print()
    print("9.EXIT")

    choice = read_number("Enter your choice: ", 1, 9)
    if choice == 1:
        add_item()
    if choice == 2:
        restock_item()
    if choice == 3:
        list_menu()
    if choice == 4:
        search_item()
    if choice == 5:
        add_customer()
    if choice == 6:
        place_order()
    if choice == 7:
        check_out()
    if choice == 8:
        display_revenue_chart()

print("GOODBYE!!")
