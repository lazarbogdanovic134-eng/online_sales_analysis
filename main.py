from product_manager import ProductManager
from product import Product
from cart import Cart  # kasnije dodajemo

# Kreiranje menadžera proizvoda
manager = ProductManager()

# Dodavanje proizvoda
manager.add_product(Product("Laptop", 1000, 2))
manager.add_product(Product("Mouse", 50, 5))
manager.add_product(Product("Keyboard", 80, 3))

# Prikaz proizvoda
manager.show_products()

# Ukupna vrednost inventara
print("Total inventory value:", manager.total_value())