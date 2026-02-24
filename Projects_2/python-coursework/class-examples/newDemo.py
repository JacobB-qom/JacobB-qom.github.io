import os.path
import sys


def main():
    # if a file exists it will be overwritten with the new text. check if the file exists before opening for writing
    if os.path.isfile("Presidents.txt"):
        # prompt user that the file exists
        print("Presidents.txt exists already")
        # prompt user if they want to continue
        answer = input("File will be overwritten. Continue? (Y/N): ").upper()
        # check the response
        if answer == "N":
            sys.exit()

    # open file for output
    outputFile = open("Presidents.txt", "w")
    # write data to the file. unlike the print(str) function going to the next line, 'w' does not do that, so use \n.
    outputFile.write("Abe Lincoln\n")
    outputFile.write("James Madison\n")
    outputFile.write("Ulysses S Grant\n")

    outputFile.close()


main()
