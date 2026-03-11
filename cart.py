class Cart:
    def __init__(self):
        self.cart_items = []

    def add_to_cart(self, product):
        self.cart_items.append(product)

    def show_cart(self):
        for product in self.cart_items:
            print(f"{product.name} - {product.quantity} pcs - ${product.price}")

    def total_cart_value(self):
        return sum(p.price * p.quantity for p in self.cart_items)