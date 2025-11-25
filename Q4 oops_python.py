class Restaurant:
    def __init__(self):
        self.menu = {"pizza": 200, "burger": 100, "coffee": 50}

    def bill(self, item, qty):
        if item in self.menu:
            print("Bill =", self.menu[item] * qty)
        else:
            print("Item not found")

r = Restaurant()
r.bill("pizza", 2)
