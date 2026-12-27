class User:

    def login(self):
        print("User logged in")


class OnlineUser:

    def track_order(self):
        print("Tracking order")


class Customer(User, OnlineUser):

    def place_order(self):
        print("Order placed")


customer = Customer()

customer.login()
customer.track_order()
customer.place_order()