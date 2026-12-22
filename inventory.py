inventory = []


def add_item():
    name = input("Enter item name: ").strip()
    if not name:
        print("Item name cannot be empty.")
        return

    try:
        price = float(input("Enter item price: "))
        quantity = int(input("Enter item quantity: "))
    except ValueError:
        print("Invalid input. Price must be a number and quantity must be a whole number.")
        return

    if price < 0 or quantity < 0:
        print("Price and quantity cannot be negative.")
        return

    item = {
        "name": name,
        "price": price,
        "quantity": quantity,
    }
    inventory.append(item)
    print(f"Added '{name}' (P{price:,.2f} x {quantity}) to inventory.")


def main():
    while True:
        print("\n=== Store Inventory System ===")
        print("1. Add a new item")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_item()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()