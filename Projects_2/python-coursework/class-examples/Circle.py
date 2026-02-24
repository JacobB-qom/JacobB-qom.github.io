# circle class to define what a circle object is
# import math module
import math
# create class called Circle


class Circle:
    # initialize object
    def __init__(self, radius=1):
        self.radius = radius

    # method to get perimeter
    def getPerimeter(self):
        return 2 * self.radius * math.pi

    # method to get the area
    def getArea(self):
        return self.radius * self.radius * math.pi

    # method to set radius
    def setRadius(self, radius):
        self.radius = radius
