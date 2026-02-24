# Jacob Brenner 700757758
from Rectangle import Rectangle


def main():  # main method
    r1 = Rectangle(4, 40)  # constructor creates first rectangle object
    r2 = Rectangle(3.5, 35.7)  # and a second rectangle object
    # According to the instructions in the Word Document, the methods are all invoked in the order called for
    print("The first Rectangle object:")
    print("r1 width: ", r1.getWidth())  # width is retrieved
    print("r1 height: ", r1.getHeight())  # height is retrieved
    print("r1 area: ", format(r1.getArea(), ".2f"))  # area method is called, and is displayed formatted to 2 decimals
    print("r1 perimeter: ", format(r1.getPerimeter(), ".2f"))  # perimeter method is called, and displayed formatted
    print("The second Rectangle object:")
    print("r2 width: ", r2.getWidth())  # width is retrieved
    print("r2 height: ", r2.getHeight())  # height is retrieved
    print("r2 area: ", format(r2.getArea(), ".2f"))  # the area method is called and is displayed formatted
    print("r2 perimeter: ", format(r2.getPerimeter(), ".2f"))  # the perimeter method is called and displayed formatted


main()  # main method invoked
