class Elevator:
    def __init__(self,bottom,top):
        self.bottom = bottom
        self.top = top 
        self.current_floor = bottom

    def floor_up(self):
        self.current_floor = self.current_floor + 1
        print("Elevator is now at floor" , self.current_floor)

    def floor_down(self):
        self.current_floor = self.current_floor - 1
        print("Elevator is now at floor" , self.current_floor)

    def go_to_floor(self, floor):

        if floor > self.current_floor:
            while self.current_floor < floor:
                    self.floor_up()
        

        elif floor < self.current_floor:
            while self.current_floor > floor:
                   self.floor_down()

h = Elevator(1, 10)

h.go_to_floor(8)

h.go_to_floor(1)