class RestOrders:

    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.items = []

    def add_item(self, item, price):
        self.items.append((item, price))

    def calculate_total(self):
        total = 0

        for item, price in self.items:
            total += price

        return total

    def display(self):
        print("Order ID:", self.order_id)
        print("Customer:", self.customer)

        print("Items:")

        for item, price in self.items:
            print(item, "-", price)

        print("Total:", self.calculate_total())

if __name__ == "__main__":
    order1 = RestOrders(101, "Rahul")

    order1.add_item("Pizza", 300)
    order1.add_item("Burger", 200)
    order1.add_item("Coke", 80)
    order1.display()


    order2 = RestOrders(102, "Priya")

    order2.add_item("Biryani", 250)
    order2.add_item("Ice Cream", 120)

    order2.display()