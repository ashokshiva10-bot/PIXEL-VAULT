import csv
from pathlib import Path
from datetime import datetime


"""Represent and manage customer purchase orders."""

class Order:
    #shows a order in pixel vault
    def __init__(self,order_id,cart):
        self.order_id=order_id
        self.customer_id= cart.customer_id
        self.cart = cart
        self.total = cart.calculate_total()
        self.status = "pending"
        self.order_date = datetime.now().strftime("%y-%m-%d")
        self.items = []


    """Calculate the total price of the order."""

    def calculate_total(self):
        #calculate total price 
        if self.status == "pending":
            self.total = self.cart.calculate_total()

        return self.total

### Check stock availability before confirming the order
    def confirm_order(self):
        """Confirm the order and reduce product stock."""

        if self.status != "pending":
            print("Order is not pending.")
            return

        if not self.cart.items:
            print("Cannot place an empty order.")
            return

        # Check available stock
        for item in self.cart.items.values():
            product = item["product"]
            quantity = item["quantity"]

            if quantity > product.stock:
                print("Insufficient stock:", product.name)
                return

        self.calculate_total()

        # Reduce stock and record purchases
        for item in self.cart.items.values():
            product = item["product"]
            quantity = item["quantity"]

            product.reduce_stock(quantity)

            self.items.append({
                "product_id": product.product_id,
                "name": product.name,
                "price": product.price,
                "quantity": quantity
            })

        self.status = "completed"
        self.cart.clear_cart()

        print("Order successful.")
        



    #cancel a order
    def cancel_order(self):

        if self.status == "pending":
           self.status = "cancelled"
           print("cancell successful")


        else:
            print(" cannot be cancelled.")



    def display_order(self):
        # show order info


        print("ORDER DETATLS")
        print("order ID:",self.order_id)
        print("customer ID:",self.customer_id)
        print("order date:",self.order_date)
        print("status:",self.status)



        for item in self.items:
             print("product:",item["name"])
             print("quantity:",item["quantity"])
             print("price:$",item["price"])



        print("total:$",self.calculate_total())


    def to_dict(self):
        return{"order_id":self.order_id,
               "customer_id":self.customer_id,
               "order_date":self.order_date,
               "total":self.calculate_total(),
               "status":self.status}    

#csv file 
DATA_FILE = Path(__file__).parent /"data"/"order.csv"


def save_orders(orders):
    """Save orders into the CSV file."""

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "order_id",
        "customer_id",
        "order_date",
        "total",
        "status"
    ]

    with DATA_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for order in orders:
            if isinstance(order, dict):
                writer.writerow(order)
            else:
                writer.writerow(order.to_dict())

    print("Orders saved successfully.")


"""Load saved transaction records from the CSV file."""

def load_orders():
    orders = []

    if not DATA_FILE.exists():
        return orders


    with DATA_FILE.open(
        "r",newline="",encoding="utf-8"    )as file:

        reader = csv.DictReader(file)

        for row in reader:
            row["total"]=float(row["total"])
            orders.append(row)


    return orders        
        

            

        

         
         
            
            