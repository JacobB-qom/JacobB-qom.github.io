# Jacob Brenner 700757758
# baby name popularity ranking
def main():
    infile = open("babynames.txt", "r")  # open the file
    while True:
        try:  # try block
            # asks the user for input
            year = input("Enter the year: ")
            gender = input("Enter the gender: ")
            name = input("Enter the name: ")

            break
        except IOError:
            print("invalid input try again.")
    # displays results
    # print(f"{gender} name {name} is ranked #{rank} in year {year}.")
    infile.close()


main()
