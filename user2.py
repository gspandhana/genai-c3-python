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


class DeliveryPartner(User):

    def deliver_order(self):
        print(self.name, "is delivering the order")


class RestaurantOwner(User):

    def accept_order(self):
        print(self.name, "accepted the order")


customer = Customer("Rahul", "9876543210")
delivery_partner = DeliveryPartner("Arun", "9876543211")
restaurant = RestaurantOwner("Priya", "9876543212")

customer.display_profile()
customer.place_order()

delivery_partner.display_profile()
delivery_partner.deliver_order()

restaurant.display_profile()
restaurant.accept_order()