from fraction import Fraction

def main():
    myFraction = Fraction(3, 6)
    myFraction2 = Fraction(1, 2)
    print("Fraction 1: ", myFraction)
    print("Fraction 2: ", myFraction2)
    print("Adding: ", myFraction + myFraction2)
    print("Multiplying: ", myFraction * myFraction2)
    print("Subtracting: ", myFraction - myFraction2)
    print("Greater than: ", myFraction > myFraction2)
    print("Greater than or equal to: ", myFraction >= myFraction2)
    print("Less than: ", myFraction < myFraction2)
    print("Less than or equal to: ", myFraction <= myFraction2)
    print("Not equal to: ", myFraction != myFraction2)
    print("Equal to: ", myFraction == myFraction2)

main()
