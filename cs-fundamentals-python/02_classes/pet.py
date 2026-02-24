# [FIXED by Claude]
# Original issue: (1) __init__ ignored all three constructor parameters and set
#   every attribute to an empty string, so Pet("Rex", "Dog", 3) would silently
#   create a pet with no name, type, or age.
#   (2) __str__ opened with `msg + "Pet Name: " + self.name` — a bare expression
#   using + on an undefined name `msg`, causing a NameError; and the method had
#   no return statement, so print(myPet) would always print None.
# Fix applied:    __init__ now assigns each parameter to its attribute (with
#   empty-string defaults so Pet() still works). __str__ uses = for assignment
#   on the first line and returns msg at the end.
class Pet:
    def __init__(self, name="", animalType="", age=""):
        self.name = name
        self.animalType = animalType
        self.age = age

    def setName(self, name):
        self.name = name

    def setAnimalType(self, animalType):
        self.animalType = animalType

    def setAge(self, age):
        self.age = age

    def getName(self):
        return self.name

    def getAnimalType(self):
        return self.animalType

    def getAge(self):
        return self.age

    def __str__(self):
        msg = "Pet Name: " + self.name
        msg += "\nPet Type: " + self.animalType
        msg += "\nPet Age: " + self.age
        return msg
