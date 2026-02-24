# import the superclass
from GeometricObject import GeometricObject
# rectangle is a subclass of geometric object
class Rectangle(GeometricObject):
    def __init__(self, width = 1, height = 1):
        super().__init__()  # invoke superclass init method
        self.__width = width
        self.__height = height

    # method to get the width
    def getWidth(self):
        return self.__width

    # method to set width
    def setWidth(self, width):
        self.__width = width

    # method to get the height
    def getHeight(self):
        return self.__height

    # method to set the height
    def setHeight(self, height):
        self.__height = height

    # Method to get the area
    def getArea(self):
        return self.__width * self.__height

    # method to get the perimeter
    def getPerimeter(self):
        return 2 * (self.__width + self.__height)

    # method to override the __str__ method
    def __str__(self):
        return f"{super().__str__()} width: {self.__width} height: {self.__height}"