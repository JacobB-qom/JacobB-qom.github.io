# create a superclass
class GeometricObject:
    # initializer constructor
    def __init__(self, color = "green", filled = True):
        self.__color = color
        self.__filled = filled

    # method to get color
    def getColor(self):
        return self.__color
    # method to set color
    def setColor(self, color):
        self.__color = color
    # method to see if the object has color
    def isFilled(self):
        return self.__filled
    # method to set fill status
    def setFilled(self, filled):
        self.__filled = filled
    # str method
    def __str__(self):
        return f"Color: {self.__color} and filled: {self.__filled}"

