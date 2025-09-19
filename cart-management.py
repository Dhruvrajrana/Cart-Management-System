class ShoppingCart:
    def __init__(self):
        self.cart = {}  

    def add_item(self, category, name, price, quantity):
        try:
            if category not in self.cart:
                self.cart[category] = {}

            if name in self.cart[category]:
                self.cart[category][name]["quantity"] += quantity
            else:
                self.cart[category][name] = {"price": price, "quantity": quantity}

            print(f"Added {quantity} x {name} to {category} category.")
        except Exception as e:
            print(f"Error adding item: {e}")

    def remove_item(self, category, name):
        try:
            if category in self.cart and name in self.cart[category]:
                self.cart[category].pop(name)
                print(f"Removed {name} from {category}.")
                # Clean up category if empty
                if not self.cart[category]:
                    del self.cart[category]
            else:
                print("Item not found in cart!")
        except Exception as e:
            print(f"Error removing item: {e}")

    def update_quantity(self, category, name, quantity):
        try:
            if category in self.cart and name in self.cart[category]:
                if quantity > 0:
                    self.cart[category][name]["quantity"] = quantity
                    print(f"Updated {name} quantity to {quantity}.")
                else:
                    self.cart[category].pop(name)
                    print(f"Removed {name} as quantity is now zero.")
                    if not self.cart[category]:
                        del self.cart[category]
            else:
                print("Item not found in cart!")
        except Exception as e:
            print(f"Error updating quantity: {e}")

    def display_cart(self):
        try:
            if not self.cart:
                print("Your cart is empty!")
                return

            total = 0
            print("\n🛍 Shopping Cart:")
            for category, items in self.cart.items():
                print(f"\n📂 Category: {category}")
                for name, details in items.items():
                    cost = details["price"] * details["quantity"]
                    total += cost
                    print(f"  - {name}: {details['quantity']} x ${details['price']} = ${cost}")
            print(f"\n💰 Total Cost: ${total}")
        except Exception as e:
            print(f"Error displaying cart: {e}")

    def checkout(self):
        try:
            self.display_cart()
            if self.cart:
                self.cart = {}
                print("\n✅ Checkout successful! Thank you for shopping.")
            else:
                print("Your cart is empty!")
        except Exception as e:
            print(f"Error during checkout: {e}")


class App(ShoppingCart):
    def __init__(self):
        super().__init__()
        self.categories = ["Electronics", "Food", "Clothing", "Books", "toys"]

    def choose_category(self):
        print("\nAvailable Categories:")
        for i, cat in e.//numerate(self.categories, 1):
            print(f"{i}. {cat}")
        try:
            choice = int(input("Select a category number: "))
            if 1 <= choice <= len(self.categories):
                return self.categories[choice - 1]
            else:
                print("Invalid category selected.")
                return None
        except ValueError:
            print("Please enter a valid number.")
            return None

    def run(self):
        while True:
            print("\n🛒 Shopping Cart Menu:")
            print("1. Add Item")
            print("2. Remove Item")
            print("3. Update Quantity")
            print("4. View Cart")
            print("5. Checkout")
            print("6. Exit")

            choice = input("Enter your choice (1-6): ")

            try:
                if choice == "1":
                    category = self.choose_category()
                    if category:
                        name = input("Enter item name: ")
                        price = float(input("Enter item price: "))
                        quantity = int(input("Enter quantity: "))
                        self.add_item(category, name, price, quantity)

                elif choice == "2":
                    category = self.choose_category()
                    if category:
                        name = input("Enter item name to remove: ")
                        self.remove_item(category, name)

                elif choice == "3":
                    category = self.choose_category()
                    if category:
                        name = input("Enter item name to update: ")
                        quantity = int(input("Enter new quantity: "))
                        self.update_quantity(category, name, quantity)

                elif choice == "4":
                    self.display_cart()

                elif choice == "5":
                    self.checkout()

                elif choice == "6":
                    print("Exiting program. Goodbye!")
                    break

                else:
                    print("Invalid choice! Please enter a number between 1 and 6.")

            except ValueError:
                print("Invalid input! Please enter the correct data type.")
            except Exception as e:
                print(f"An error occurred: {e}")


if __name__ == "__main__":
    cart_app = App()
    cart_app.run()
