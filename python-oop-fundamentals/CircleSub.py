# using super() helps to avoid explicitly referring to the superclass by name
# and ensures the correct methods are called in the presence of multiple inheritance
# when invoking he method super(), dont pass the self argument

#import math module and superclass
from GeometricObject import GeometricObject
import math
class Circle(GeometricObject):
    # initializer constructor
    def __init__(self, radius):
        super().__init__()  # invokes the superclasses init method
        self.__radius = radius

    # method to get the radius
    def getRadius(self):
        return self.__radius

    # method to set radius
    def setRadius(self, radius):
        self.__radius = radius

    # method to get area
    def getArea(self):
        return self.__radius * self.__radius * math.pi

    # method to get diameter
    def getDiameter(self):
        return 2 * self.__radius
    # method to get the  perimeter
    def getPerimeter(self):
        return 2 * self.__radius * math.pi

    # method to display the circle
    def printCircle(self):
        # invoke the str method from the superclass
        print(self.__str__() + " radius " + str(self.__radius))

    # override the __str__ method in the superclass
    # the method must be defined in the subclass using the same header as the superclass
    def __str__(self):
        return f"{super().__str__()} radius: {str(self.__radius)}"
