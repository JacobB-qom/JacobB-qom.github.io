# IO demo
team = []
# open original team input file for reading
teamFile = open("team.txt", "r")
# read first line of the file
lastName = teamFile.readline()
# continue reading file until end of the file is reached
while lastName != '':
    # add name to empty list
    team.append(lastName)
    lastName = teamFile.readline()
# close original file
teamFile.close()
# sort the team names in alphabetical order
team.sort()
# create a new file for output; for writing
sortFile = open("teamSorted.txt", "w")
# loop through team list and write one name per line
for name in team:
    sortFile.write(name)
# close sorted file
sortFile.close()
