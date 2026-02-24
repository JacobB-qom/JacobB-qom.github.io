# reading and writing a file and finding the end of file using exception class
import pickle


def main():
    # open file for writing binary
    outFile = open("numbers.dat", "wb")
    # prompt user to input a value
    data = int(input("Enter an integer (0 exits the loop): "))
    # reprompt the user until the 0 value is input
    while data != 0:
        pickle.dump(data, outFile)
        # reprompt user to enter the next value
        data = int(input("Enter an integer (0 exits the loop): "))
    outFile.close()

    # open file for reading binary
    inFile = open("numbers.dat", "rb")
    EOF = False
    while not EOF:  # while the end of file is not reached
        try:  # read the data from the file
            print(pickle.load(inFile), end='')
        except EOFError:  # catch the end of file error
            EOF = True  # exits the loop

    inFile.close()

    print("\nAll objects are read")


main()
