#table logic
import json
from database import load_data,save_data
FILE_NAME = "restaurant.json"


def add_tables():
     data = load_data()
     table_number = int(input("Enter table_number: "))
     table_capacity = int(input("Enter table_capacity: "))
     table = {
        "Table_number":table_number,
        "Capacity":table_capacity,
        "Status":'available'
     }
     data["table"].append(table)
     with open(FILE_NAME,'w') as file:
        json.dump(data,file,indent=4)
     print("table added")

def view_tables():
     data = load_data()
     if not data["table"]:
         print("no tables available")
         return
     for table in data["table"]:
         print(
             f"table_number={table['Table_number']}",
             f"Capacity={table['Capacity']}",
             f"Status={table['Status']}"
         )
     return
def update_table_status():
    data = load_data()

    table_number=int(input("Enter table number: "))
    new_status=input("Enter table_status: available/occupied ").lower()

    for table in data["table"]:
        if table['Table_number'] == table_number:
            table['Status'] = new_status
            with open(FILE_NAME,'w') as file:
                json.dump(data,file,indent=4)


            print("status updated")
            return

    print("table not found")






