class Car:
    def __init__(self, type, id):
        if (type == "gas"): 
            self.type = "gas"
        elif (type == "electric"): 
            self.type = "electric"
        self.id = id
        self.speed = 0
    def start(self):
        if (self.type == "gas"): self.speed = 10
        if (self.type == "electric"): self.speed = 20
        print(f"Started {self.id} ({self.type}) with speed of {self.speed} units")
    def stop(self):
        self.speed = 0
        print(f"Stopped {self.id}")
    def accelerate(self, amt):
        if (self.speed == 0):
            print(f"{self.id} is not on")
        if (amt < 0): 
            print(f"{self.id} not accelerated")
        else:
            self.speed += amt
            print(f"Accelerated {self.id} by {amt} to {self.speed}")
       
    def getspeed(self):
        print(f"Current speed of {self.id} ({self.type}) is {self.speed} units")

def main():
    car1 = Car("gas", "car1")
    car1.start()
    car1.accelerate(5)
    car1.getspeed
    car1.stop()
    car2 = Car("electric", "car2")
    car2.start()
    car2.accelerate(15)
    car2.getspeed()
    car2.stop()

main()