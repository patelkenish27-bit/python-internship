class Vehicle:
    def start(self):
        print("Vehicle is starting")
class Car(Vehicle):

    def drive(self):
        print("Car is driving")

class ElectricCar(Car):
    def charge(self):
        print("Electric car is charging")
e1 = ElectricCar()
e1.start()
e1.drive()
e1.charge()
