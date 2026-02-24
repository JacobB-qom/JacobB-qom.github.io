# [FIXED by Claude] Three issues in original code:
#   1. createDict() never returned `friends`, so `friends = createDict(inputFile)` was None
#      — pickle.dump(None, ...) would serialize None instead of the dictionary
#   2. `inputFile.close` and `outputFile.close` were missing parentheses — without ()
#      these just reference the method object and never actually close the files
import pickle

def createDict(inFile):
    friends = {}
    for record in inFile:
        data = record.split(",")
        name = data[0]
        date = data[1]
        if name not in friends:
            friends[name] = date
        else:
            print(name, "already exists in dictionary")
    return friends

def main():

    outputFile = open("info.dat", "wb")
    inputFile = open("dates2.txt", "r")
    friends = createDict(inputFile)
    pickle.dump(friends, outputFile)

    inputFile.close()
    outputFile.close()

main()
    
