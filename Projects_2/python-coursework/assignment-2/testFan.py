# Jacob Brenner 700757758
from Fan import Fan


def main():
    f1 = Fan(3, 10, "yellow")  # first fan object
    f1.setOn(True)  # fan is turned on
    f2 = Fan(2, 5, "blue")  # second fan object
    f2.setOn(False)  # fan is turned off, if it wasn't already

    # both fan objects' properties are displayed in order according to the demands of the Word document
    print("fan 1:")
    print(f1.getSpeed())
    print(f1.getRadius())
    print(f1.getColor())
    print(f1.isOn())
    print()
    print("fan 2:")
    print(f2.getSpeed())
    print(f2.getRadius())
    print(f1.getColor())
    print(f1.isOn())


main()  # main method is called
