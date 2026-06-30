import json
from database import load_data,save_data
FILE_NAME = "restaurant.json"


def save_data(data):
    with open(FILE_NAME,"w") as file:
        json.dump(data, file, indent=4)

def add_order():
    data = load_data()
    item = input ("whats your order: ").lower()
    table_number = int(input ("whats your table number: "))
    staff_name = input ("whats your staff name? ").lower()
    price = float(input("Enter price: "))

    order = {
        "item":item,
        "table_number":table_number,
        "staff_name":staff_name,
        "price":price,
        "status":'pending'
    }

    data["order"].append(order)
    save_data(data)

    print("order added")

def view_order():
    data = load_data()

    if not data["order"]:
        print("no order found")
        return

    for order in data["order"]:
        print(
            f"item = {order['item']}",
            f"table_number = {order['table_number']}",
            f"staff name = {order['staff_name']}",
            f"price = {order['price']}",
            f"status = {order['status']}"

        )
    return
def update_order_status():#pending,served,,paid
    data = load_data()
    table_number = int(input("whats your table number: "))
    for order in data["order"]:
        if order["table_number"] == table_number:
            if order["status"] == "pending":
                order["status"] = "served"
            elif order["status"] == "served":
                order ["status"] = "paid"

            else:
                print("order already paid")
                return
            save_data(data)
            print("order updated")
            return
    else:
        print("no order found")
        return

def view_table_by_table_number():
    data = load_data()
    table_number = int(input("whats your table number: "))
    found = False
    for order in data["order"]:
        if order["table_number"] == table_number:
            found = True
            print(order)

    if not found:
        print("no order in table")
