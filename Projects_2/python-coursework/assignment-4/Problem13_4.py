# Jacob Brenner 700757758
# Write/read data
from random import randint  # import random


def main():
    while True:
        try:  # try block
            filename = input("Enter a filename: ")  # prompts the user for a file name
            infile = open(filename, "w")  # opens the file for writing
            count = 0  # counter
            while count < 100:  # loops 100 times
                infile.write(str(randint(1, 1000)))  # writes an integer string to the file
                infile.write(" ")  # writes a space to the file after the integer
                count += 1  # increment
            infile = open(filename, "r")  # opens the file for reading
            li = infile.read().split()  # splits the read in data into a list
            li.sort()  # calls the sort method to sort the list
            for i in li:  # iterates through the list
                print(i)  # prints the numbers from the list
            break  # break out of the list
        except FileExistsError:  # throws if file already exists
            print(f"{filename} already exists. Try again.")  # error message
    infile.close()  # close the file


main()
