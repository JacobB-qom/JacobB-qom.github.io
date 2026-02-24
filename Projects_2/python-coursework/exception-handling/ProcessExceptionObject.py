# processing exceptions using exception objects

try:
    number = float(input("enter a number"))
    print(f" the number entered is {number}")

except ValueError as ex:
    print("Exceptions: ", ex)
