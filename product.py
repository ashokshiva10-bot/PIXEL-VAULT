import csv
from pathlib import Path

##list of products , prace, stock
PRODUCT_CATEGORIES = [
    "gaming laptop",
    "custom pc",
   "playstastion 5",
   "playstation5 pro",
   "xbox serirs"
 "Keybord","Mouse","Headphones"," Microphone"
  "pc components and accessories"
  ]

"""Represent gaming products and manage inventory."""


class Product:
    def __init__(self, product_id, name, category,brand, price, stock):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.brand = brand
        self.price = float(price)
        self.stock =  int(stock)

        if  category not in PRODUCT_CATEGORIES:
            raise ValueError("invalide product category.")
        if self.price < 0 or self.stock < 0:
            raise ValueError("Price and stock must be a posive number.")


    def display_product(self):
        print("   PRODUCT DATA    ")
        print("product ID:",self.product_id)
        print("Name:",self.name)
        print("category:",self.category)
        print("brand:",self.brand)
        print("Price:",self.price)
        print("Stock:",self.stock)
        print("================================")

##for updating the stock and price of the product


    def update_stock(self, new_stock):
        if new_stock < 0:
            raise ValueError("Stock cannot be negative.")
        self.stock = int(new_stock)
        print("Product stock updated successfully.")

    def update_price(self, new_price):
        if new_price < 0:
            raise ValueError("price cannot be negative.")

        self.price = float(new_price)
        print("Product updated successfully.")

    def add_stock(self,quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive number.")

        self.stock += quantity
        print("stock updated successfully.")


## stock reduction method

    def reduce_stock(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be  positive number.")
        if quantity > self.stock:
            raise ValueError("no stock available.")

        self.stock -= quantity
        print("Stock reduced successfully.")


    def is_available(self):
        return self.stock > 0

    def to_dict(self):
        return {
            "product_id" : self.product_id,
            "name" : self.name,
            "category" : self.category,
            "brand" : self.brand,
            "price" : self.price,
            "stock" : self.stock
        }
#csv file path
DATA_FILE = Path(__file__).parent / "data" / "products.csv"


"""Save all product records to the CSV file."""

def save_products(products):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "product_id",
        "name",
        "category",
        "brand",
        "price",
        "stock"
    ]
    with DATA_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for product in products:
            writer.writerow(product.to_dict())
    print("Products saved to CSV  successfully.")


"""Load saved products from the CSV file."""

def load_products():
    products = []
    if DATA_FILE.exists():
        with DATA_FILE.open("r",newline="",encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                product = Product(
                    product_id=row["product_id"],
                    name=row["name"],
                    category=row["category"],
                    brand=row["brand"],
                    price=float(row["price"]),
                    stock=int(row["stock"])
                )
                products.append(product)

    return products

        

    




   

        
