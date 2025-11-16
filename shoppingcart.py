def main():
    # Create two empty lists to store items and their prices
    cart_items = []
    cart_prices = []

    print("Welcome to the Shopping Cart Program!")

    # Repeat the menu until the user chooses to quit
    while True:
        # Show the menu
        print("\nPlease select one of the following:")
        print("1. Add item")
        print("2. View cart")
        print("3. Remove item")
        print("4. Compute total")
        print("5. Quit")

        # Get the user's choice
        choice = input("Please enter an action (1-5): ")

        # Add item to the cart
        if choice == "1":
            item = input("What item would you like to add? ")
            price_input = input(f"What is the price of '{item}'? ")

            try:
                price = float(price_input)
                cart_items.append(item)
                cart_prices.append(price)
                print(f"'{item}' has been added to the cart.")
            except ValueError:
                print("Please enter a valid number for the price.")

        # View items in the cart
        elif choice == "2":
            if len(cart_items) == 0:
                print("Your shopping cart is empty.")
            else:
                print("The contents of the shopping cart are:")
                for i in range(len(cart_items)):
                    print(f"{i+1}. {cart_items[i]} - ${cart_prices[i]:.2f}")

        # Remove item from the cart
        elif choice == "3":
            if len(cart_items) == 0:
                print("Your shopping cart is empty.")
            else:
                print("The contents of the shopping cart are:")
                for i in range(len(cart_items)):
                    print(f"{i+1}. {cart_items[i]} - ${cart_prices[i]:.2f}")

                item_number_input = input("Which item number would you like to remove? ")

                try:
                    item_number = int(item_number_input)
                    index = item_number - 1  # Convert to 0-based index

                    if 0 <= index < len(cart_items):
                        removed_item = cart_items.pop(index)
                        cart_prices.pop(index)
                        print(f"'{removed_item}' has been removed from the cart.")
                    else:
                        print("That is not a valid item number.")
                except ValueError:
                    print("Please enter a valid number.")

        # Compute the total price
        elif choice == "4":
            total = sum(cart_prices)
            print(f"The total price of the items in the shopping cart is: ${total:.2f}")

        # Quit the program
        elif choice == "5":
            print("Thank you for using the Shopping Cart Program. Goodbye!")
            break

        # Handle invalid choices
        else:
            print("That is not a valid option. Please choose a number between 1 and 5.")

# Run the program
main()