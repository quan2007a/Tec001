class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.speed = 0
        self.travelled_distance = 0

    def accelerate(self, change):
        self.speed = self.speed + change

        if self.speed > self.maximum_speed:
            self.speed = self.maximum_speed

        elif self.speed < 0:
            self.speed = 0


car = Car("ABC-123", 142)

car.accelerate(30)
car.accelerate(70)
car.accelerate(50)

print("Current speed:", car.speed, "km/h")

car.accelerate(-200)

print("Final speed:", car.speed, "km/h")
