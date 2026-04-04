class Circle:
    def __init__(self, pie, radius):
        self.pie = pie
        self.radius = radius


    def circle(self):
        area = self.pie * self.radius * self.radius
        print("Area: ", area)


class Perimeter(Circle):
    def circumference(self):
        circum = self.pie * (self.radius *2 )
        print("Circumference: ", circum)


object1 = Perimeter(22/7, 7)

object1.circle()
object1.circumference()




#Advanced 
import math

class Circle:
    def __init__(self, radius):
        self.radius = radius
        self.pi_value = math.pi

    def calculate_area(self):
        return self.pi_value * self.radius ** 2


class CircleMeasurements(Circle):
    def calculate_circumference(self):
        return 2 * self.pi_value * self.radius


circle_obj = CircleMeasurements(7)

print("Area:", circle_obj.calculate_area())
print("Circumference:", circle_obj.calculate_circumference())