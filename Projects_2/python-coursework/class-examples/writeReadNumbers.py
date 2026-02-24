# to write numbers to a file, you must convert them to strings and use the write method to write them to the file
from random import randint


def main():
    outFile = open("Numbers.txt", "w")
    # for loop to iterate 10 times
    for i in range(10):
        # write a random number 0-50 for each iteration, separate each with whitespace
        outFile.write(str(randint(0, 50)) + '')
    outFile.close()

    inFile = open("Numbers.txt", "r")
    # read all data to string
    s = inFile.read()
    # combine list comprehension with the split method (str class)
    numbers = [int(x) for x in s.split()]
    # display each list element
    for number in numbers:
        print(number, end=' | ')
    inFile.close()


main()
