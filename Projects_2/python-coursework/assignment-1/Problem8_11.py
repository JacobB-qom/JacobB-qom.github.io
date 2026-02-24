# Jacob Brenner 700757758
# nine heads or tails
from random import randint  # import randint from the random module
matrix = []  # the list that will contain the 511 variations, will contain 511 lists of 9 elements
matrix2 = []  # used at the end to hold the conversions and display the results
inp = int(input("Enter a number between 0 and 511: "))  # user input received as integer
for i in range(511):  # used to go through the length of how many variations there will be
    for j in range(9):  # used to go through the amount of elements in each distinct list
        # the lst variable will generate nine random numbers, either 0 or 1 using the randint method
        lst = [randint(0, 1), randint(0, 1), randint(0, 1),
               randint(0, 1), randint(0, 1), randint(0, 1),
               randint(0, 1), randint(0, 1), randint(0, 1)]
        if lst not in matrix:  # checks if the randomly generated list is not found in the matrix
            matrix.append(lst)  # if true, then the current generation is appended to the matrix
        else:  # if lst is found in the matrix
            continue  # then the loop will carry on until there is a new unique list
# The contents of the original matrix are converted into H and T, which are appended to a new list
# For simple display of the contents of the previous 2d list by a 1d list.
for i in range(len(matrix[inp])):  # iterates through the length of the previously selected row
    if matrix[inp][i] == 0:  # checks if the current element is 0
        matrix2.append('H')  # if yes, then the 1d list appends H for heads
    elif matrix[inp][i] == 1:  # if the current element is 1
        matrix2.append('T')  # then the 1d list will append a T for tails instead
# the 1d list will display the results in the format that was shown in the book
print(f"{matrix2[0]} {matrix2[1]} {matrix2[2]}\n"
      f"{matrix2[3]} {matrix2[4]} {matrix2[5]}\n"
      f"{matrix2[6]} {matrix2[7]} {matrix2[8]}")



