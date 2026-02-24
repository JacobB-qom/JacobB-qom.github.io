# Jacob Brenner 700757758
# counting characters words and lines
def main():
    while True:
        try:  # try block
            filename = input("Enter a filename: ")  # asks user for the name of the file
            infile = open(filename, "r")  # opens the file for reading
            break  # breaks from loop
        except IOError:  # catches input output error
            print(f"{filename} does not exist. Try again.")  # error message

    s = infile.read()
    # below the variables are assigned to the values that are calculated by their respective methods converted to lower
    lines = countLines(filename, s.lower())
    words = countWords(s.lower())
    chars = countChars(s.lower())
    # results are displayed
    print(f"{chars} characters")
    print(f"{words} words")
    print(f"{lines} lines")
    infile.close()  # file is closed


def countChars(s):
    letterCount = 0  # counter variable for the characters
    # iterate through the sequence
    for ch in s:
        # check character if it's an ASCII character
        if ch.isascii():
            letterCount += 1  # add the character
    return letterCount  # return the count


def countLines(f):
    count = 0  # counter
    file = open(f, "r")  # opens the file for reading
    # iterate through the sequence
    for i in range(len(file.readlines())):  # iterates through the lines of the file one at a time
        count += 1  # iterates by one when a line is read through
    return count  # returns the amount of lines


def countWords(s):
    # create and initialize the list to store the counts
    count = 0  # word counter
    # iterate through the sequence
    for word in s.split():  # iterates through the words in the passed list
        count += 1  # returns the amount of words
    return count


main()
