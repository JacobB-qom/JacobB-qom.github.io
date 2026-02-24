# use (a) mode to open a file for appending data

def main():
    outFile = open("info.txt", "a")
    outFile.write("\npython is interpreted\n")
    outFile.close()


main()
