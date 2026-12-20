class car :
    def __init__(self, brand, model, speed=0) :
        self.brand= brand
        self.model= model
        self.speed= speed
    def accelerate(self,num) :
        self.speed +=num
        print("\n speed is ",self.speed,"km/h")
    def brake(self,num) :
        self.speed -=num
        print("\n  after brake speed is ", self.speed,"km/h")
    def car_info(self) :
        print("\n brand",self.brand)
        print("\n model",self.model)
car_detail=car("BMW","M5")
car_detail.car_info()
car_detail.accelerate(80)
car_detail.brake(10)