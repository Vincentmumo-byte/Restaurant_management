from order import add_order,view_order,update_order_status,view_table_by_table_number
from table import add_tables,view_tables,update_table_status
from staff import add_staff,view_staff,remove_staff
#creat menu
while True:
    print("\n_______RESTAURANT MANAGEMENT_______")
    print("1.manage order")
    print("2.manage tables")
    print("3.manage staff")
    print("4.Exit")

    choice = input("Enter your choice:")

    #choice 1
    if choice == "1":
        print("\n____ORDER MENU____")
        print("1. add order")
        print("2. view order")
        print("3. update order status")
        print("4. view_table_by_table_number")

        order_choice = input("Enter your choice:")

        if order_choice == "1":
            add_order()
        elif order_choice == "2":
            view_order()
        elif order_choice == "3":
            update_order_status()
        elif order_choice == "4":
            view_table_by_table_number()
        else:
            print("Invalid choice")

    #choice 2
    elif choice == "2":
        print("\n____TABLE MENU____")
        print("1. add table")
        print("2. view table")
        print("3. update table status")

        table_choice = input("Enter your choice:")

        if table_choice == "1":
            add_tables()
        elif table_choice == "2":
            view_tables()
        elif table_choice == "3":
            update_table_status()
        else:
            print("Invalid choice")

    #choice 3
    elif choice == "3":
        print("\n____STAFF MENU____")
        print("1. add staff")
        print("2. view staff")
        print("3. remove staff")

        staff_choice = input("Enter your choice:")

        if staff_choice == "1":
            add_staff()
        elif staff_choice == "2":
            view_staff()
        elif staff_choice == "3":
            remove_staff()
    #choice 4
    elif choice == "4":
        print("Goodbye")
        break
    else:
        print("Invalid choice")

