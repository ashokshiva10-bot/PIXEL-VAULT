
class ShoppingCart:
    """Represent a customer's shopping cart."""

    def __init__(self, customer_id):
        self.customer_id = customer_id
        self.items = {}

    def add_product(self, product, quantity):
        """Add a product to the shopping cart."""

        if quantity <= 0:
            print("Quantity must be positive.")
            return

        product_id = product.product_id

        current_quantity = 0

        if product_id in self.items:
            current_quantity = self.items[product_id]["quantity"]

        if current_quantity + quantity > product.stock:
            print("Not enough stock available.")
            return

        self.items[product_id] = {
            "product": product,
            "quantity": current_quantity + quantity
        }

        print(product.name, "added to cart.")

    def remove_product(self, product_id):
        """Remove a product from the shopping cart."""

        if product_id in self.items:
            del self.items[product_id]
            print("Product removed from cart.")
        else:
            print("Product not found in cart.")

    def update_quantity(self, product_id, quantity):
        """Update the quantity of a product."""

        if product_id not in self.items:
            print("Product not found in cart.")
            return

        product = self.items[product_id]["product"]

        if quantity <= 0:
            print("Quantity must be positive.")

        elif quantity > product.stock:
            print("Not enough stock available.")

        else:
            self.items[product_id]["quantity"] = quantity
            print("Quantity updated successfully.")

    def calculate_total(self):
        """Calculate the total shopping cart price."""

        total = 0.0

        for item in self.items.values():
            product = item["product"]
            quantity = item["quantity"]

            total += product.price * quantity

        return round(total, 2)

    def display_cart(self):
        """Display all products in the shopping cart."""

        print("\n====== SHOPPING CART ======")
        print("Customer ID:", self.customer_id)

        if not self.items:
            print("Shopping cart is empty.")
            return

        for item in self.items.values():
            product = item["product"]
            quantity = item["quantity"]

            print("---------------------------")
            print("Product ID:", product.product_id)
            print("Product:", product.name)
            print("Price: €", product.price)
            print("Quantity:", quantity)
            print("Subtotal: €", round(product.price * quantity, 2))

        print("===========================")
        print("Total: €", self.calculate_total())

    def clear_cart(self):
        """Remove all products from the shopping cart."""

        self.items.clear()
        print("Shopping cart cleared.")
