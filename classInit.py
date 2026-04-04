class computer:
    def __init__(self, cpu, ram):
        self.cpu = cpu 
        self.ram = ram

    def config(self):
        print(f"CPU: {self.cpu}   RAM: {self.ram}")


computer1 = computer("COREi7", 8)
computer1.config()
computer1.cpu = "COREi9"

print(computer1.cpu)
computer1.config()



class Point:
    def draw():
        print("\nCan you draw!")

point1 = Point
point1.draw()