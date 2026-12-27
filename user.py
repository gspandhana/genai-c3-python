class User:

    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def display_profile(self):
        print("Name:", self.name)
        print("Phone:", self.phone)


class Customer(User):

    def place_order(self):
        print(self.name, "placed an order")


customer = Customer("Rahul", "9876543210")

customer.display_profile()
customer.place_order()