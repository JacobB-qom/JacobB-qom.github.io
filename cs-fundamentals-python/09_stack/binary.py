from stack import Stack

def baseConverter(decNumber, base):
    digits = "0123456789ABCDEF"
    remStack = Stack()
    while decNumber > 0:
        rem = decNumber % base
        remStack.push(rem)
        decNumber = decNumber // base
    newString = ""
    while not remStack.isEmpty():
        newString += digits[remStack.pop()]
    return newString

def main():
    number = int(input("Enter a decimal number: "))
    while number > 0:
        base = int(input("What is the base: "))
        print(number, "as binary is: ", baseConverter(number, base))
        print()
        number = int(input("Enter a decimal number, 0 to quit: "))

main()
