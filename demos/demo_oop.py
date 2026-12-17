

class Training:
    def __init__(self, new_name:str, duration:int, seats:int=12):
        self.seats = seats
        self.duration = duration
        self.name = new_name
        self.students = []

    def display_name(self):
        print("Mon nom est", self.name)

    def set_name(self, new_name:str):
        self.name = new_name

t = Training("Python")
t.display_name()
t.set_name("Merlin")
t.display_name()
print(t.name)
t.name = "Rust"
t.display_name()