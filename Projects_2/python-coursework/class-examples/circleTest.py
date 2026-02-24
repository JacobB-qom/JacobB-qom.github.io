# import circle class
from Circle import Circle
# create main function


def main():
    # create circle with radius 1
    circle1 = Circle()
    print(f"The area of the circle of radius {circle1.radius} is {circle1.getArea():.2f}\n")

    # create a circle with radius 25
    circle2 = Circle(25)
    print(f"The area of the circle of radius {circle2.radius} is {circle2.getArea():.3f}\n")

    # create a circle with radius 125
    circle3 = Circle(125)
    print(f"The perimeter of a the circle is {circle3.getPerimeter():.3f}")
    print(f"The area of the circle is {circle3.getArea():.3f}\n")

    # create an object without explicitly assigning it to a variable
    print(f"Area is {Circle(5).getArea():.2f}")
# invoke the main function
main()
