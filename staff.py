#staff logic
import json
from database import load_data,save_data
FILE_NAME = "restaurant.json"

def add_staff():
    data = load_data()
    staff_name = input("Enter name: ").lower()
    staff_role = input("Enter role: waiter/chef/manager? ").lower()
    staff = {
        "Staff_name":staff_name,
        "Staff_role":staff_role,
        "Staff_status":'active'
    }
    data["staff"].append(staff)

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

    print("staff and role added")
    return

def view_staff():
    data = load_data()
    if not data["staff"]:
        print("staff not found")
        return
    for staff in data["staff"]:
        print(
            f"Staff_name={staff['staff_name']}",
            f"Staff_role={staff['Staff_role']}",
            f"Staff_status={staff['Staff_status']}"

        )
    return
def remove_staff():
    data = load_data()
    staff_name = input("Enter staff name: ").lower()
    new_staff_status = input("Enter staff status: active/passive? ").lower()

    for staff in data["staff"]:
        if staff["staff_name"] == staff_name:
          staff["Staff_status"] = new_staff_status
          with open(FILE_NAME, "w") as file:
             json.dump(data, file, indent=4)
             print("staff removed")
    return




