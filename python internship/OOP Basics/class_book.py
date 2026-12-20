class book :
    def __init__(self,book_name,author,price):

        self.book_name=book_name
        self.author=author
        self.price=price
    def display(self):
        print(" book name is:",self.book_name)
        print(" author name is :",self.author)
        print(" book price is :",self.price)
book_name=input("enter the book name :")
author=input("enter the author name ")
price=float(input("enter the book price :"))    

b1=book(book_name,author,price)

b1.display()