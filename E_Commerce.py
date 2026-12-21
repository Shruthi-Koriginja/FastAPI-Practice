'''
Intermediate Real-time scenario: An e-commerce admin manages product prices.
Requirements:
● Create a Product class.
● Private variables __product_name and __price.
● Getter to read product price.
● Setter to update price.
● Price must be greater than zero.
● Deleter to delete the price property.
Expected output:
Product: Laptop
Price: 50000
Updated Price: 45000 Invalid Price Price deleted
'''

class Product:
    def __init__(self,product_name,price):
        self.__product_name = product_name
        self.__price = price

    def get(self):
        return f'price of the product: {self.__price}'
    def setPrice(self,price):
        if price>0:
            self.__price = price
            return f"Updated price: {self.__price}"
        else:
            return "Invalid Price"
    def delete(self):
        del self.__price
        return "Price deleted"


p1 = Product("Laptop", 50000)

print("Product:", p1._Product__product_name)
print(p1.get())
print(p1.setPrice(45000))
print(p1.setPrice(0))
print(p1.delete())

