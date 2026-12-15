import random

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


cars = []

for i in range(10):
    registration_number = "ABC-" + str(i + 1)
    maximum_speed = random.randint(150, 200)

    car = Car(registration_number, maximum_speed)
    cars.append(car)


race_finished = False

while not race_finished:

    for car in cars:
        change = random.randint(-10, 15)

        car.accelerate(change)
        car.drive(1)

    for car in cars:
        if car.travelled_distance >= 10000:
            race_finished = True
            break


print("CAR RACE RESULTS")
print("-" * 75)

print(f"{'Registration':<15}{'Max Speed':<15}{'Current Speed':<18}{'Distance':<15}")

print("-" * 75)

for car in cars:
    print(f"{car.registration_number:<15}{car.maximum_speed:<15}{car.speed:<18}{car.travelled_distance:<15.2f}")

print("-" * 75)