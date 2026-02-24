# invoking readline() or read() returns an empty string at the EOF

def main():
    # open file
    inFile = open("Presidents.txt", "r")
    # display read() method which reads all characters from the file, returns them as a string
    print(f"1. Using read(): \n {inFile.read()}")
    inFile.close()

    inFile = open("Presidents.txt", "r")
    # display read(number) method to read the specified number of characters from a file
    print("\n2. Using read(number): ")
    # read 4 characters
    s1 = inFile.read(4)
    print(s1)
    # reads the next 15 characters
    s2 = inFile.read(15)
    print(s2)
    # the repr() function returns a raw string for s2, which causes it to display the escape sequence literally
    print(repr(s2))
    inFile.close()
    # readline() reads a line that ends with \n
    inFile = open("Presidents.txt", "r")
    print("\n3. using readline(): ")
    line1 = inFile.readline()
    line2 = inFile.readline()
    line3 = inFile.readline()

    print(line1)
    print(line2)
    print(line3)

    print()

    print(repr(line1))
    print(repr(line2))
    print(repr(line3))

    inFile.close()

    # readlines() reads all lines and returns a list of strings
    inFile = open("Presidents.txt", "r")
    print("\n4. Using readlines()")
    print(inFile.readlines())
    print()
    lines = inFile.readlines()
    lines = [lines.rstrip('\n') for line in lines]
    print(lines)
    inFile.close()


main()
