class Laptop:

    def __init__(self,laptop, brand, price):
        self.laptop=laptop
        self.brand = brand
        self.price = price

    def discount(self, discount):
        d = self.price * discount / 100
        final_price = self.price - d
        print("laptop name  :",self.laptop)
        print("Laptop Brand:", self.brand)
        print("Original Price:", self.price)
        print("Discount:", discount, "%")
        print("Final Price:", final_price)

laptop=input("enter laptop name :")
brand = input("Enter laptop brand: ")
price = float(input("Enter laptop price: "))
discount = float(input("Enter discount percentage: "))

l1 = Laptop(laptop,brand, price)

l1.discount(discount)