# super function with single inheritance example
# dogs cats cows share common characteristics
# mammals, have tails, and 4 legs, domesticated

class Animals:

    # initializer constructor
    def __init__(self):
        self.legs = 4
        self.domestic = True
        self.tail = True
        self.mammals = True
    # method to check if the animal is mammal
    def isMammal(self):
        if self.mammals:
            print("It's a mammal")
    # method to check if the animal is domesticated
    def isDomestic(self):
        if self.domestic:
            print("It's a domestic animal")

# create dog subclass
class Dogs(Animals):
    # initializer constructor
    def __init__(self):
        super().__init__()
    def  isMammal(self):
        super().isMammal()

# Cow subclass
class Cows(Animals):
    def __init__(self):
        super().__init__()
    def tailAndLegs(self):
        if self.tail and self.legs == 4:
            print("Has all its legs and a tail")

# test
# [FIXED by Claude] `print(hank.isDomestic())` wrapped a method that only prints
# and returns None — so it would print the message then print "None" on the next line.
# Changed to call the method directly without wrapping in print().
hank = Dogs()
hank.isMammal()
hank.isDomestic()
bobby = Cows()
bobby.tailAndLegs()
