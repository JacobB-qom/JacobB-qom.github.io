import pickle

def displayData(friends):
    for key in friends:
        print(key, friends[key])

def main():
    endOfFile = False
    inputFile = open("info.dat", "rb")
    while not endOfFile:
        try:
            friends = pickle.load(inputFile)
            displayData(friends)
        except EOFError:
            endOfFile = True
    inputFile.close()

main()
            
