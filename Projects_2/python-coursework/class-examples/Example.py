"""
write a function that sums all the numbers if the major diagonal in a n x n matrix of integers
 using the following header: def sumMajorDiagonal(m)
 the major diagonal is the diagonal that runs from the top left corner to the bottom right corner in the
 square matrix 
"""
# create main function


def main():
    matrix = []  # create empty list
    # for loop for building and filling the matrix 4x4
    # each iteration is creating a list element for matrix
    for i in range(4):
        # prompt the user to input 4 values
        s = input(f"Enter a 4 by 4 matrix row {i + 1}: ")
        items = s.split()  # extracts items from the string
        list1 = [float(x) for x in items]  # convert items to numbers
        matrix.append(list1)  # appending list element to matrix

    # display results, pass 2d list
    print(f"Sum of the elements in the major diagonal is {sumMajorDiagonal(matrix)}")
    # create sumMajorDiagonal function


def sumMajorDiagonal(m):
    # track the sum
    sum = 0
    # use a for loop to iterate through each row
    for i in range(len(m)):
        # adding the value of the location of m[rowIndex][columnIndex]
        # first iteration 0,0 | second iteration 1,1
        sum += m[i][i]
    return sum  # return sum to caller


# invoke main function
main()
