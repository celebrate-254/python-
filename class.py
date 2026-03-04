class Point:
    def move(self):
        print("move")

    def draw(self):
        print("Can you draw???")


point1 = Point()
point1.draw()
Point.move(point1)