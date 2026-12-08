class Elevator:
    def __init__(self, bottom, top):
        self.bottom = bottom
        self.top = top
        self.current_floor = bottom

    def floor_up(self):
        self.current_floor = self.current_floor + 1
        print("Elevator is now at floor", self.current_floor)

    def floor_down(self):
        self.current_floor = self.current_floor - 1
        print("Elevator is now at floor", self.current_floor)

    def go_to_floor(self, floor):

        if floor > self.current_floor:
            while self.current_floor < floor:
                self.floor_up()

        elif floor < self.current_floor:
            while self.current_floor > floor:
                self.floor_down()


class Building:
    def __init__(self, bottom, top, number_of_elevators):
        self.bottom = bottom
        self.top = top
        self.number_of_elevators = number_of_elevators

        self.elevators = []

        for i in range(number_of_elevators):
            elevator = Elevator(bottom, top)
            self.elevators.append(elevator)

    def run_elevator(self, elevator_number, destination_floor):
        print("Running elevator", elevator_number)

        elevator = self.elevators[elevator_number - 1]
        elevator.go_to_floor(destination_floor)

    def fire_alarm(self):
        print("\nFIRE ALARM!")
        print("All elevators are returning to bottom floor.")

        for elevator in self.elevators:
            elevator.go_to_floor(self.bottom)



b = Building(1, 10, 3)

b.run_elevator(1, 8)
b.run_elevator(2, 5)
b.run_elevator(3, 10)

# Cause a fire alarm
b.fire_alarm()
