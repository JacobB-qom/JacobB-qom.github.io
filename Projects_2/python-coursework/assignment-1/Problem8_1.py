# Jacob Brenner 700757758
# Summing elements column by column

def main():  # main function
    matrix = []  # empty list to hold the appended lists
    for i in range(3):  # for loop from 1 to 3
        inp = input(f"Enter a 3 by 4 matrix row {i}: ")  # user inputs four numbers seperated by spaces
        item = inp.split()  # the string is split into a new list where the elements are the individual numbers
        lst = [float(x) for x in item]  # a new list is created, and filled with the items before split, now floats
        matrix.append(lst)  # the global list appends the local list
    for i in range(len(matrix)):  # for loop iterates through the length of the matrix
        sumColumn(matrix[i], i)  # and calls the sumColumn function each go round, where i is incremented each time


def sumColumn(m, columnIndex):  # function that takes a matrix and an integer
    total = 0  # the variable that will hold the sum of the given list
    for i in m:  # goes through each item in the list
        total += i  # and adds the item to the total
    print(f"Sum of the elements at column {columnIndex} is {total}.")  # displays result, instead of returning


main()  # calls the main function
