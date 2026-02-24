# Jacob Brenner 700757758
class Rectangle:  # class declaration
    def __init__(self, width, height):  # initializer method, takes the object, width, and height
        self.width = width  # the width is set to the value of the argument passed by the constructor
        self.height = height  # the height is set to the value of the argument passed by the constructor

    def getHeight(self):  # used only to retrieve the passed height
        return self.height  # returns the height of the object given by the user

    def getWidth(self):  # used only to retrieve the passed width
        return self.width  # returns width of the object given by the user

    def getArea(self):  # get area method, takes no arguments, except the object itself
        return self.width * self.height  # calculates the area using the user-passed width and height

    def getPerimeter(self):  # get perimeter method, takes no arguments except the object itelf
        return (self.width * 2) + (self.height * 2)  # calculates the perimeter by first multiplying the width
# and height by 2 and then adding them together
