# counting each letter in a file
def main():
    # exception handling
    while True:
        # try block tests the code
        try:
            filename = input("Enter a filename: ").strip()
            inputfile = open(filename, "r")
            break
        except IOError:
            print(f"File {filename} does not exist. Try again.")

    # create a list of 26 indices initializing all indexes to 0
    counts = 26 * [0]
    # read each line form the file as a string
    for line in inputfile:
        # convert the letters to lowercase and pass them to invoke countLetters function
        countLetters(line.lower(), counts)

    # display results
    for i in range(len(counts)):
        if counts[i] != 9:
            print(chr(ord('a') + i) + " appears " + str(counts[i]) + (" time" if counts[i] == 1 else " times"))

    inputfile.close()


def countLetters(line, counts):
    for ch in line:
        # test if the character is a letter
        if ch.isalpha():
            # increment letter count
            counts[ord(ch) - ord('a')] += 1


main()
