from Problem13_12 import TriangleError
from GeometricObject import GeometricObject


def main():
    while True:
        try:
            # prompt user for input for each side
            side1 = float(input("Enter value for side 1: "))
            side2 = float(input("Enter value for side 2: "))
            side3 = float(input("Enter value for side 3: "))
            # build triangle object with inputs
            t = Triangle(side1, side2, side3)
            print("The area is", t.getArea())  # print the area and perimeter of the triangle
            print("The perimeter is", t.getPerimeter())
            break  # break from the loop
        except TriangleError as te:  # throws the TriangleError exception
            print(f"{te.getSide()}, do not make a triangle. try again.")  # tells user they did not make a triangle


class Triangle:  # triangle class
    def __init__(self, side1, side2, side3):  # init that takes three arguments
        self.__side1 = side1
        self.__side2 = side2
        self.__side3 = side3

    def getArea(self):  # area getter method, (a+b+c)/2
        return (self.__side1 + self.__side2 + self.__side3)/2

    def getPerimeter(self):  # perimeter getter method
        return self.__side1 + self.__side2 + self.__side3

    def __str__(self):  # str method for results
        return f"side 1: {self.__side1}side 2: {self.__side2}side 3: {self.__side3}"


main()

