# import the circle and rectangle subclasses
from CircleSub import Circle
from RectangleSub import Rectangle

# main function
def main():
    # create circle with radius 1.5
    circle = Circle(1.5)
    # display the circle objects information
    print(f"A circle {circle}")  # invoke the __str__() method
    print(f"the radius is {circle.getRadius()}")
    print(f"the area is {circle.getArea()}")
    print(f"the diameter is {circle.getDiameter()}")
    # [FIXED by Claude] printCircle() only prints (returns None), so wrapping it in
    # print(f"...") would print the circle info then print "None". Call directly instead.
    circle.printCircle()

    # create a rectangle with a width of 2 and a height of 4
    rectangle = Rectangle(2,4)
    print(f"A rectangle {rectangle}")
    print(f"{rectangle.__str__()}")
    print(f"the area is {rectangle.getArea()}")
    print(f"the perimeter is {rectangle.getPerimeter()}")

main()  # invoke main
