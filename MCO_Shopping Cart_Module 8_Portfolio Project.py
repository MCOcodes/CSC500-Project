# Shopping Cart Project

class ItemToPurchase:
    def __init__(self, name="none", price=0.0, quantity=0):
        self.name = name
        self.price = price
        self.quantity = quantity

    def get_total_item_cost(self):
        return self.price * self.quantity


class ShoppingCart:
    def __init__(self, customer_name="None", current_date="January 1, 2026"):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []

    def add_item(self, item):
        self.cart_items.append(item)
        print(f"\n Added: {item.name}  {item.quantity} @ ${item.price}")

    def remove_item(self, item_name):
        found = False
        for item in self.cart_items:
            if item.name.lower() == item_name.lower():
                self.cart_items.remove(item)
                found = True
                print(f"\n Removed: {item_name}")
                break
        if not found: print("\n Item not found.")

    def modify_item(self, item_name, new_quantity):
        for item in self.cart_items:
            if item.name.lower() == item_name.lower():
                item.quantity = new_quantity
                print(f"\n Updated: {item.name} {item.quantity} @ ${item.price}")
                return
        print("\n Item not found.")

    def get_num_items_in_cart(self):
        return sum(item.quantity for item in self.cart_items)

    def get_cost_of_cart(self):
        return sum(item.get_total_item_cost() for item in self.cart_items)

    def print_items(self):
        print(f"\n--- {self.customer_name}'s Cart ({self.current_date}) ---")
        if not self.cart_items:
            print("Cart is empty.")
            return
        for item in self.cart_items:
            print(f"{item.name} {item.quantity} @ ${item.price:.2f}")
        

    def print_total(self):
        print(f"\n--- {self.customer_name}'s Cart ({self.current_date}) ---")
        if not self.cart_items:
            print("Cart is empty.")
            return
        for item in self.cart_items:
            print(f"{item.name} {item.quantity} @ ${item.price:.2f} = ${item.get_total_item_cost():.2f}")
        print(f"\nTotal Cost: ${self.get_cost_of_cart():.2f}")


def display_menu(cart):
    while True:
        choice = input("\nThank you for being a valued customer! Please select from the options below: " \
        "\n'a' to add item " \
        "\n'r' to remove item" \
        "\n'c' to change quantity" \
        "\n'i' to see items in shopping cart" \
        "\n'o' to see total in shopping cart" \
        "\n'q' to quit" 
        "\nWhat  would you like to do? ").strip().lower()
        if choice == 'a':
            name = input("What would you like to add?"); price = float(input("What is the price of this item?")); qty = int(input("How many would like to add?"))
            cart.add_item(ItemToPurchase(name, price, qty))
        elif choice == 'r':
            cart.remove_item(input("Item name to remove: "))
        elif choice == 'c':
            name = input("Item name: "); qty = int(input("New Qty: "))
            cart.modify_item(name, qty)
        elif choice == 'i':
            cart.print_items()
        elif choice == 'o':
            cart.print_total()
        elif choice == 'q':
            break

if __name__ == "__main__":
    cust_name = input("Name: "); date = input("Date: ")
    display_menu(ShoppingCart(cust_name, date))

