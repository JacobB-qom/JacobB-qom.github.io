# Jacob Brenner
# CS 222 01
# Program Assignment Old Book Chapter 08
# February 1, 2023

# split date at the forward slash
# build a new date in the format Month, Day, Comma, Year: January 01, 2020
# Write the name and date to another file


def main():
    inputFile = open("dates.txt", "r")
    outputFile = open("output.txt", "w")
    for record in inputFile:
        data1 = record.split(",")
        data = record.split("/")
        month = ""
        day = ""
        if "01" in record:
            month = "January"
        if "04" in record:
            month = "April"
        if "06" in record:
            month = "June"
        if "11" in record:
            month = "November"
        if "12" in record:
            month = "December"
        day = data[1]
        year = data[2]
        print(data1[0] + ", " + month + " " + day + ", " + year)
        outputFile.write(data1[0] + ", " + month + " " + day + ", " + year)
    inputFile.close()
    outputFile.close()  
main()
        
    
