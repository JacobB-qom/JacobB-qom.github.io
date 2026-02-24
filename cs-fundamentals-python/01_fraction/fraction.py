# Jacob Brenner
# CS 222 01
# program assignment chapter 01
# March 10, 2023
# calculates several math operations of fractions
class Fraction:

# initializes the fraction pieces
    def __init__(self, top, bottom):
        self.num = top
        self.den = bottom
        
# creates the structure of the fractions in output
    def __str__(self):
        return str(self.num) + "/" + str(self.den)
    
# allows addition of the fractions
    def __add__(self, other):
        newNum = self.num * other.den + self.den * other.num
        newDen = self.den * other.den
        common = self.gcd(newNum, newDen)
        return Fraction(newNum // common,  newDen // common)
    
# [FIXED by Claude] Subtraction was broken — original code used incorrect formula:
#   newNum = self.num * (self.num * other.num)
#   newDen = self.den * (self.num * other.num)
#   newNum2 = newNum - self.num
# This produced wrong results for any subtraction. Fixed to use the same
# cross-multiplication approach as __add__, but with subtraction.
    def __sub__(self, other):
        newNum = self.num * other.den - self.den * other.num
        newDen = self.den * other.den
        common = self.gcd(newNum, newDen)
        return Fraction(newNum // common, newDen // common)
    
# allows multiplication of the fractions
    def __mul__(self, other):
        newNum = self.num * other.num
        newDen = self.den * other.den
        common = self.gcd(newNum, newDen)
        return Fraction(newNum // common, newDen // common)
# will compare the original fractions on if they are equal
    def __eq__(self, other):
        firstNum = self.num * other.den
        secondNum = other.num * self.den
        return firstNum == secondNum
    
# find the greatest common denominator
    def gcd(self, m, n):
        while m % n != 0:
            oldM = m
            oldN = n
            m = oldN
            n = oldM % oldN
        return n
    
# will compare the original fractions on if they are greater than    
    def __gt__(self, other):
        firstNum = self.num * other.den
        secondNum = other.num * self.den
        return firstNum > secondNum
            
# will compare the original fractions on if they are greater than or equal to
    def __ge__(self, other):
        firstNum = self.num * other.den
        secondNum = other.num * self.den
        return firstNum >= secondNum

# will compare the original fractions on if they are less than      
    def __lt__(self, other):
        firstNum = self.num * other.den
        secondNum = other.num * self.den
        return firstNum < secondNum

# will compare the original fractions on if they are less than or equal to       
    def __le__(self, other):
        firstNum = self.num * other.den
        secondNum = other.num * self.den
        return firstNum <= secondNum
    
# will compare the original fractions on if they are not equal           
    def __ne__(self, other):
        firstNum = self.num * other.den
        secondNum = other.num * self.den
        return firstNum != secondNum
            

    
