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

    def drive(self, hours):
        self.travelled_distance = self.travelled_distance + self.speed * hours


car = Car("ABC-123", 142)

car.speed = 60
car.travelled_distance = 2000

car.drive(1.5)

print("Travelled distance:", car.travelled_distance, "km")
