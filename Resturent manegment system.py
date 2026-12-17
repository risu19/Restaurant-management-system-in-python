
class FoodItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Restaurant:
    def __init__(self):
        self.menu = [
            FoodItem("Pizza", 150),
            FoodItem("Burger", 80),
            FoodItem("Pasta", 120),
            FoodItem("Sandwich", 60),
            FoodItem("Coffee", 50)
        ]

        self.orders = []

    def display_menu(self):
        print("\n------ FOOD MENU ------")

        for i in range(len(self.menu)):
            print(i + 1, self.menu[i].name,
                  "Rs.", self.menu[i].price)

    def take_order(self):
        self.display_menu()

        choice = int(input("\nEnter food item number: "))

        if choice >= 1 and choice <= len(self.menu):

            quantity = int(input("Enter quantity: "))

            item = self.menu[choice - 1]

            amount = item.price * quantity

            self.orders.append([item.name, quantity, amount])

            print("Item added successfully!")

        else:
            print("Invalid choice!")

    def generate_bill(self):
        total = 0

        print("\n------ FINAL BILL ------")

        for order in self.orders:
            print(order[0], "x", order[1], "=", order[2])
            total = total + order[2]

        print("-----------------------")
        print("Total Amount = Rs.", total)

restaurant = Restaurant()

while True:

    print("\n1. Display Menu")
    print("2. Place Order")
    print("3. Generate Bill")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        restaurant.display_menu()

    elif choice == 2:
        restaurant.take_order()

    elif choice == 3:
        restaurant.generate_bill()

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")