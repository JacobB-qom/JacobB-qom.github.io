# Jacob Brenner 700757758
class Fan:  # class name
    def __init__(self, speed, radius, color):  # initializer method
        # SLOW = 1  # constant 1
        # MEDIUM = 2  # constant 2
        # FAST = 3  # constant 3
        self.__speed = speed  # the fans speed data field
        self.__on = False  # The fan's on state data field, default False
        self.__radius = radius  # the fan object's radius
        self.__color = color  # The fan object's color

    def getSpeed(self):  # getter method for the fans speed
        if self.__speed == 1:  # checks if the fans speed value is 1
            return "SLOW"  # if yes, then SLOW is returned
        elif self.__speed == 2:  # checks if the fans speed value is 2
            return "MEDIUM"  # if yes, then MEDIUM is returned
        elif self.__speed == 3:  # checks if the fans speed value is 3
            return "FAST"  # if yes, then FAST is returned
        else:  # if it is anything else
            return "INVALID INPUT. YOU BROKE THE FAN KNOB"  # invalid input, and error message

    def setSpeed(self, speed):  # setter method for fan speed, takes an int argument
        self.__speed = speed

    def isOn(self):  # getter method for the fans power state
        return self.__on

    def setOn(self, on):  # setter method for the fans power state, takes a boolean argument
        if self.__on:  # if the fan is off, or, is False
            self.__on = on  # the fan is turned on, 'on' is the passed boolean, True
        else:  # if the fan is on, or, is True
            self.__on = on  # the fan is turned off, 'on' is the passed boolean, False

    def getRadius(self):  # getter method for fan radius
        return self.__radius

    def setRadius(self, radius):  # setter method for fan radius, takes a float argument
        self.__radius = radius

    def getColor(self):  # getter method for fan color
        return self.__color

    def setColor(self, color):  # setter method for fan color, takes a string argument
        self.__color = color
