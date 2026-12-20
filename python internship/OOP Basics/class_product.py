class Shop:

    def __init__(self):
        self.products = []
        self.price = []

    def add_product(self, product, price):
        self.products.append(product)
        self.price.append(price)
        print("Product added successfully!")

    def list_products(self):
        print("\nProduct List:")

        for i in range(len(self.products)):
            print("Product:", self.products[i])
            print("Price:", self.price[i])


s1 = Shop()

n = int(input("How many products do you want to add? "))

for i in range(n):
    product = input("Enter product name: ")
    price = float(input("Enter product price: "))

    s1.add_product(product, price)

s1.list_products()