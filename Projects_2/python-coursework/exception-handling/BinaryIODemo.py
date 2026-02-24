# using the pickle module for dumping and loading data
import pickle
def main():
    outFile = open("pickle.dat", "wb")
    # dat is a data file that contains specific information about that program used to create it

    # dump method will write the object into the file
    # the dump method serializes the object into a stream of bytes and stores them in the file
    pickle.dump(45, outFile)  # writing 45 int object into the file
    pickle.dump(56.6, outFile)  # writing 56.6 float object into the file
    pickle.dump("Pickling", outFile)  # writing a string object into the file
    pickle.dump([1,2,3,4], outFile)  # writing a list object into the file
    outFile.close()

    # open file for reading binary
    inFile = open("pickle.dat", "rb")
    # load method is used to read the objects
    # it reads a stream of bytes and deserializes them
    print(pickle.load(inFile))
    print(pickle.load(inFile))
    print(pickle.load(inFile))
    print(pickle.load(inFile))
    inFile.close()

main()

