# Jacob Brenner 700757758
# Triangle Error Class
class TriangleError(RuntimeError):  # error class that extends runtime error

    def __init__(self, side1, side2, side3):  # init method takes three args, which are user entered sides
        super().__init__()  # super class I think is the runtime error class
        # private data fields for the sides
        self.__side1 = side1
        self.__side2 = side2
        self.__side3 = side3

    def getSide(self):  # displays the sides
        return self.__side1, self.__side2, self.__side3
        # these will determine if the sides make triangles
        # if self.__side1 + self.__side2 <= self.__side3:
        #     return
        # elif self.__side1 + self.__side3 <= self.__side2:
        #     return
        # elif self.__side2 + self.__side3 <= self.__side1:
        #     return
        # else:  # return that it is not a triangle

