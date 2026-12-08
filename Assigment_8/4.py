import random


class Car:
    def __init__(self, name):
        self.name = name
        self.speed = 0
        self.distance = 0

    def accelerate(self, change):
        self.speed += change

        if self.speed < 0:
            self.speed = 0

    def drive(self):
        self.distance += self.speed


class Race:
    def __init__(self, name, distance, cars):
        self.name = name
        self.distance = distance
        self.cars = cars

    def hour_passes(self):
        for car in self.cars:
            change = random.randint(-10, 15)

            car.accelerate(change)
            car.drive()

    def print_status(self):
        print("\nRace:", self.name)
        print("-" * 55)

        print(f"{'Car':<15}{'Speed':<15}{'Distance':<15}")

        for car in self.cars:
            print(f"{car.name:<15}{car.speed:<15}{car.distance:<15}")

        print("-" * 55)

    def race_finished(self):
        for car in self.cars:
            if car.distance >= self.distance:
                return True

        return False



cars = []

for i in range(10):
    car = Car("Car " + str(i + 1))
    cars.append(car)


race = Race("Grand Demolition Derby", 8000, cars)

hour = 0

while not race.race_finished():

    race.hour_passes()
    hour += 1

    if hour % 10 == 0:
        print("\nHour:", hour)
        race.print_status()


print("\nRACE FINISHED!")
print("Total hours:", hour)

race.print_status()
