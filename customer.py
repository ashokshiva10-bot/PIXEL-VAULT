import csv
from pathlib import Path


"""Manage customer information and VIP membership."""


class custommer:
## customer info
    def __init__(self,customer_id, name, email, phone,vip = False):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.phone = phone
        self.vip = vip

    def display_customer(self):
        print("   CUSTOMER DATA    ")
        print("customer ID:",self.customer_id)
        print("Name:",self.name)
        print("Email:",self.email)
        print("Phone:",self.phone)
        print("================================")


        if self.vip:
            print("VIP Customer: Yes")

        else:
            print("VIP Customer: No")


    def update_email(self, new_email ):
        self.email = new_email
        print("email updated successfully.")

    def update_phone(self, new_phone):
        self.phone = new_phone
        print("phone updated successfully.")


    """Update the customer's VIP membership status."""

    def update_vip_status(self, status):
        self.vip = status
        print("VIP membership updated successfully.")



    def remove_vip(self):

        self.vip = False
        print("VIP membership removed successfully.")

    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "vip": self.vip
        }   
     
#file location for customer info

DATA_FILE = Path(__file__).parent / "data" / "customers.csv"

"""Save customer records to the CSV file."""


def save_customers(customers):

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [ "customer_id", "name", "email", "phone", "vip" ]

    with DATA_FILE.open("w" , newline="",encoding="utf-8")as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for customer in customers:
            writer.writerow(customer.to_dict())

    print("Customers saved  successfully.")


"""Load saved customer records from the CSV file."""


def load_customers():
    customers = []
    if DATA_FILE.exists():
        with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                customer_obj = custommer(
                    customer_id=row["customer_id"],
                    name=row["name"],
                    email=row["email"],
                    phone=row["phone"],
                    vip=row["vip"].lower() == "true"
                )
                customers.append(customer_obj)

    return customers            

