from rest_orders import RestOrders

order3 = RestOrders(102, "Priya")

order3.add_item("Biryani", 250)
order3.add_item("Ice Cream", 120)

order3.display()

