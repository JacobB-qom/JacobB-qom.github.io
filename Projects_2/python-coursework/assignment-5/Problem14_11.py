# Jacob Brenner 700757758
# count consonants and vowels

try:
    filename = input("Enter a Python source code filename: ")  # takes user input for the file name
    infile = open(filename, 'r')  # reads in the data from the file
    vowels = {'a', 'e', 'i', 'o', 'u'}
    words = set()  # empty set to hold the words
    vowel_count = 0  # sentinel variable
    for i in infile:  # loops through each line in the file
        words.add(i.rstrip())  # takes out the newline from the words, and adds them to the set
        for u in vowels:  # goes through each of the vowels
            if u in i:  # checks if a vowel is in the word
                vowel_count += 1  # if yes, increment the counter
        print(f"{i}: {vowel_count}")  # print the result
        vowel_count = 0  # reset the counter for the next iteration


except IOError as e:
    print(f"{e} is invalid filename")  # error message
