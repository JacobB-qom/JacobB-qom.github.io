# creating my own exception class
# to use, you import it into a project, and use the raise keyword ==> raise InvalidRadiusException(radius)
# in a method that receives, calculates, and returns a radius value, which can be used in yet another project
class InvalidRadiusException(RuntimeError):
    def __init__(self, radius):
        super().__init__()
        self.__radius = radius

    # getter method
    def getRadius(self):
        return self.__radius

