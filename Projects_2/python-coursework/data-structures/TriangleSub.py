from GeometricObject import GeometricObject
import math


class Triangle(GeometricObject):
    def __init__(self,side1,side2,side3):
        self.side1 = side1
        self.side2 = side2
        self.side3 = side3
        GeometricObject.__init__(self)

    def getSide1(self):
        return self.side1

    def getSide2(self):
        return self.side2

    def getSide3(self):
        return self.side3

    def getArea(self):
        s = (self.side1 + self.side2 + self.side3) / 2
        return math.sqrt(s * (s - self.side1) * (s - self.side2) * (s - self.side3))

    def getPerimeter(self):
        return self.side1 + self.side2 + self.side3

    def toString(self):
        return f"Triangle: side1 = {self.side1} side2 = {self.side2} side3 = {self.side3}"

