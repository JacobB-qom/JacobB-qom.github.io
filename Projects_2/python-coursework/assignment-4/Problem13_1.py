# Jacob Brenner 700757758
# remove text problem
def main():
    while True:
        try:  # try block
            filename = input("Enter a file name: ")  # asks for input file name
            infile = open(filename, "r")    # opens the file for reading
            break  # breaks from the loop
        except IOError:  # catches input output error
            print(f"{filename} does not exist. try again.")  # error message
    rstr = input("Enter the string to be removed: ")  # the user inputstring to be removed
    li = infile.read().split()  # makes a list by reading in the contents of the file and splitting them at the space
    li2 = []  # empty list for overwriting to the file
    for i in li:  # iterates through the first list that is already filled
        if i != rstr:  # checks if the word does not equal the entered string
            li2.append(i)  # and adds that word to the new list if it does not
    infile = open(filename, "w")  # opens the file for writing
    for i in li2:  # iterates through the new list
        infile.write(i)  # writes the words that are not the removed string to the file
        infile.write(" ")  # and a space between them
    print("done")  # success message
    infile.close()  # file is closed


main()
