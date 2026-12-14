
from pixelgaming_store import PixelGamingStore
from product import Product, PRODUCT_CATEGORIES
from customer import custommer, save_customers


def display_menu():
    """Display the main store menu."""

    print("\n====================================")
    print("           PIXEL VAULT")
    print("    GAMING STORE MANAGEMENT SYSTEM")
    print("====================================")

    print("\n--- PRODUCT MANAGEMENT ---")
    print("1. Display all products")
    print("2. Add new product")
    print("3. Update product stock")
    print("4. Update product price")

    print("\n--- CUSTOMER MANAGEMENT ---")
    print("5. Display all customers")
    print("6. Register new customer")
    print("7. Upgrade VIP membership")

    print("\n--- SALES AND ORDERS ---")
    print("8. Create new purchase")
    print("9. Display order history")
    print("10. Sales dashboard")

    print("\n0. Exit program")
    print("====================================")


def main():
    """Run the PIXEL VAULT management system."""

    store = PixelGamingStore()

# Keep the menu running until the user exits
    while True:

        display_menu()

        choice = input("Enter your choice: ")

        try:

            if choice == "1":
                store.display_products()

            elif choice == "2":

                product_id = input("Enter product ID: ")
                name = input("Enter product name: ")

                print("\nAvailable categories:")

                for category in PRODUCT_CATEGORIES:
                    print("-", category)

                category = input("Enter category: ")
                brand = input("Enter brand: ")
                price = float(input("Enter price: "))
                stock = int(input("Enter stock: "))

                new_product = Product(
                    product_id,
                    name,
                    category,
                    brand,
                    price,
                    stock
                )

                store.add_product(new_product)

            elif choice == "3":

                product_id = input("Enter product ID: ")
                quantity = int(input("Enter stock to add: "))

                store.update_stock(product_id, quantity)

            elif choice == "4":

                product_id = input("Enter product ID: ")
                price = float(input("Enter new price: "))

                store.update_product_price(product_id, price)

            elif choice == "5":

                store.display_customers()

            elif choice == "6":

                customer_id = input("Enter customer ID: ")
                name = input("Enter customer name: ")
                email = input("Enter email: ")
                phone = input("Enter phone number: ")

                new_customer = custommer(
                    customer_id,
                    name,
                    email,
                    phone
                )

                store.add_customer(new_customer)

            elif choice == "7":

                customer_id = input("Enter customer ID: ")

                customer_obj = store.find_customer(customer_id)

                if customer_obj is None:
                    print("Customer not found.")

                else:
                    customer_obj.update_vip_status(True)
                    save_customers(store.customers)

            elif choice == "8":

                customer_id = input("Enter customer ID: ")

                cart = store.create_cart(customer_id)

                if cart is not None:

                    while True:

                        store.display_products()

                        product_id = input(
                            "Enter product ID or 0 to finish: "
                        )

                        if product_id == "0":
                            break

                        quantity = int(
                            input("Enter quantity: ")
                        )

                        store.add_to_cart(
                            cart, product_id, quantity
                        )

                        cart.display_cart()

                    cart.display_cart()

                    confirm = input(
                        "Confirm purchase? (yes/no): "
                    )

                    if confirm.lower() == "yes":
                        store.checkout(cart)

                    else:
                        print("Purchase cancelled.")

            elif choice == "9":

                store.display_orders()

            elif choice == "10":

                store.sales_dashboard()

            elif choice == "0":

                print("Thank you for using PIXEL VAULT!")
                break

            else:

                print("Invalid choice. Please try again.")

        except ValueError as error:

            print("Invalid input:", error)

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
