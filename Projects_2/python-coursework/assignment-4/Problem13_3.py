# Jacob Brenner 700757758
# processing scores in a text file
def main():
    while True:
        try:  # try block
            # scores.txt
            filename = input("Enter a filename: ")  # asks user for the file name
            infile = open(filename, "r")  # opens the file for reading
            scoreCount = 0  # keeps track of the amount of scores
            total = 0 # keeps track of the total score

            for i in range(len(infile.readlines())):  # iterates through the lines of the file
                scoreCount += 1  # the amount of scores is iterated by 1
                total += i  # the total is iterated by whatever value was found in the line
            avg = total / scoreCount  # the average is calculated
            # the results are displayed
            print("There are", scoreCount, "scores")
            print("The total is", total)
            print("The average is", avg)
            break  # breaks out of loop
        except IOError:  # catches input output error
            print(f"{filename} does not exist. Try again.")  # error message
    infile.close()  # closes the file


main()
