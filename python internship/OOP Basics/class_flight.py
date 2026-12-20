class Flight:

    def __init__(self, total_seats=180):
        self.total_seats = total_seats

    def book_seat(self, seats):
        if self.total_seats >= seats:
            self.total_seats -= seats
            print("Seat booked successfully!")
            print("Available seats:", self.total_seats)
        else:
            print("No seats available!")


f1 = Flight()

seats = int(input("Enter seats to book: "))

f1.book_seat(seats)