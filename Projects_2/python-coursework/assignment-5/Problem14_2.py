# Jacob Brenner 700757758, counting the occurrences of numbers
inp = input("Enter the numbers: ")  # makes a string of the user input
t = tuple(inp.split())  # splits the original sequence at the spaces, and turns it into a tuple for operation
check = []  # holds the individual numbers
check2 = []  # holds the counts of the individual numbers
for i in t:  # iterate through the tuple
    if i not in check:  # if the number is not yet in the list
        check.append(i)  # add it to the list
for i in check:  # iterate through the list
    check2.append(t.count(i))  # and append the counts accordingly
for i in check:  # iterate through the list of the individual numbers
    if t.count(i) == max(check2):  # if the count is equal to the maximum value
        print(f"{i} appears the most times")  # print the result
