from product import Product, save_products, load_products
from customer import custommer, save_customers, load_customers
from shopping_cart import ShoppingCart
from order import Order, save_orders, load_orders


class PixelGamingStore:
    """Manage the PIXEL VAULT gaming store."""

    def __init__(self):
        self.store_name = "PIXEL VAULT"
        self.products = load_products()
        self.customers = load_customers()
        self.orders = load_orders()

    def display_products(self):
        """Display all available products."""

        if not self.products:
            print("No products available.")
            return

        for product in self.products:
            product.display_product()

    def display_customers(self):
        """Display all registered customers."""

        if not self.customers:
            print("No customers registered.")
            return

        for customer_obj in self.customers:
            customer_obj.display_customer()

    def find_product(self, product_id):
        """Find a product using its ID."""

        for product in self.products:
            if product.product_id == product_id:
                return product

        return None

    def find_customer(self, customer_id):
        """Find a customer using their ID."""

        for customer_obj in self.customers:
            if customer_obj.customer_id == customer_id:
                return customer_obj

        return None
    def add_product(self, product):
        """Add a new product to the store."""

        if self.find_product(product.product_id) is not None:
            print("Product ID already exists.")
            return

        self.products.append(product)
        save_products(self.products)

        print("Product added successfully.")


    def add_customer(self, customer_obj):
        """Register a new customer."""

        if self.find_customer(customer_obj.customer_id) is not None:
            print("Customer ID already exists.")
            return

        self.customers.append(customer_obj)
        save_customers(self.customers)

        print("Customer registered successfully.")
    def update_stock(self, product_id, quantity):
        """Add stock to an existing product."""

        product = self.find_product(product_id)

        if product is None:
            print("Product not found.")
            return

        try:
            product.add_stock(quantity)
            save_products(self.products)

        except ValueError as error:
            print(error)
    def update_product_price(self, product_id, new_price):
        """Update the price of an existing product."""

        product = self.find_product(product_id)

        if product is None:
            print("Product not found.")
            return

        try:
            product.update_price(new_price)
            save_products(self.products)

        except ValueError as error:
            print(error)

    def create_cart(self, customer_id):
        """Create a shopping cart for a customer."""

        customer_obj = self.find_customer(customer_id)

        if customer_obj is None:
            print("Customer not found.")
            return None

        cart = ShoppingCart(customer_id)

        print("Shopping cart created successfully.")

        return cart

    def add_to_cart(self, cart, product_id, quantity):
        """Add a store product to the shopping cart."""

        product = self.find_product(product_id)

        if product is None:
            print("Product not found.")
            return

        cart.add_product(product, quantity)         






    def checkout(self, cart):
        """Process a customer purchase."""

        if cart is None or not cart.items:
            print("Shopping cart is empty.")
            return

        # Generate a unique order ID
        order_number = len(self.orders) + 1
        order_id = "O" + str(order_number).zfill(3)

        existing_ids = []

        for record in self.orders:
            existing_ids.append(record["order_id"])

        while order_id in existing_ids:
            order_number += 1
            order_id = "O" + str(order_number).zfill(3)

        # Create and confirm the order
        new_order = Order(order_id, cart)

        new_order.confirm_order()

        if new_order.status.lower() == "completed":

            # Save the order record
            self.orders.append(new_order.to_dict())

            # Save updated inventory
            save_products(self.products)

            # Save all orders
            save_orders(self.orders)

            # Display purchase receipt
            new_order.display_order()

            print("Checkout successful.")

        else:
            print("Checkout failed.")

    def display_orders(self):
        """Display all saved order records."""

        if not self.orders:
            print("No orders available.")
            return

        print("\n====== ORDER HISTORY ======")

        for record in self.orders:
            print("---------------------------")
            print("Order ID:", record["order_id"])
            print("Customer ID:", record["customer_id"])
            print("Date:", record["order_date"])
            print("Total: €", record["total"])
            print("Status:", record["status"])


# Calculate store sales and inventory statistics


    def sales_dashboard(self):
        """Display the store's sales and inventory statistics."""

        total_revenue = 0.0
        completed_orders = 0
        total_stock = 0
        vip_customers = 0
        inventory_value = 0.0

        # Calculate sales revenue
        for record in self.orders:
            if record["status"].lower() == "completed":
                total_revenue += float(record["total"])
                completed_orders += 1

        # Calculate inventory statistics
        for product in self.products:
            total_stock += product.stock
            inventory_value += product.price * product.stock

        # Count VIP customers
        for customer_obj in self.customers:
            if customer_obj.vip:
                vip_customers += 1

        # Display dashboard
        print("\n================================")
        print("    PIXEL VAULT SALES DASHBOARD")
        print("================================")

        print("Total revenue: €", round(total_revenue, 2))
        print("Completed orders:", completed_orders)
        print("Registered customers:", len(self.customers))
        print("VIP customers:", vip_customers)
        print("Total products:", len(self.products))
        print("Available stock:", total_stock)
        print("Inventory value: €", round(inventory_value, 2))

        print("\n------ LOW STOCK ALERT ------")

        for product in self.products:
            if product.stock <= 5:
                print(product.name, "- Stock:", product.stock)

        print("================================")
