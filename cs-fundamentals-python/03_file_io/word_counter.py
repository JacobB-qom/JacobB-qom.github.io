# Jacob Brenner
# CS 222 01
# Program Assignment CH09OB
# due Friday, February 10

# first, using what is in the text file, the punctuation is all removed, then
# the contents of the file are changed into all uppercase for proper word counting
# second, the data is split by each space, then saved into the data variable,
# where it can be used to iterate over so as to count the words
# a counter is used to count each occurence of list, and then then keys and their
# counts are saved into the dictionary, where then it is printed to show results


def main():
    input_file = open("TextFileCH09.txt", "r")
    dictionary = {}
    count = 0
    print("the key is each word, the value is how many times it appears in the text.\n")

    for contents in input_file:

        for punct in contents:
            if "." in contents:
                contents = contents.replace(".", " ")
            else:
                if "," in contents:
                    contents = contents.replace(",", " ")
        contents = contents.upper()
        data = contents.split(" ")
           
        print("there are", len(data), "words in the document\n")
        for key in data:
            if key in dictionary:
                dictionary[key] = dictionary[key] + 1
                count += 1
                
            else:
                dictionary[key] = 1
                count += 1
                 
    print(dictionary)  
    input_file.close()
    
main()
