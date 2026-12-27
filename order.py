class Order:
    def __init__(self, order_id, customer, total):
            self.order_id = order_id
            self.customer = customer
            self.total = total

    def display(self):
            print("Order ID:", self.order_id)
            print("Customer:", self.customer)
            print("Total:", self.total)

order1 = Order(101, "Rahul", 580)

order1.display()

order2 = Order(102, "Priya", 750)
order2.display()