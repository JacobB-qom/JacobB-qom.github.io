# Jacob Brenner 700757758
# Guess the capitals
# a 2d list is created, the first column contains every state in proper case, and the second column contains their
# capitals in the same form
lst = [["Alabama", "Montgomery"],
       ["Alaska", "Juneau"],
       ["Arizona", "Phoenix"],
       ["Arkansas", "Little Rock"],
       ["California", "Sacramento"],
       ["Colorado", "Denver"],
       ["Connecticut", "Hartford"],
       ["Delaware", "Dover"],
       ["Florida", "Tallahassee"],
       ["Georgia", "Atlanta"],
       ["Hawaii", "Honolulu"],
       ["Idaho", "Boise"],
       ["Illinois", "Springfield"],
       ["Indiana", "Indianapolis"],
       ["Iowa", "Des Moines"],
       ["Kansas", "Topeka"],
       ["Kentucky", "Frankfort"],
       ["Louisiana", "Baton Rouge"],
       ["Maine", "Augusta"],
       ["Maryland", "Annapolis"],
       ["Massachusetts", "Boston"],
       ["Michigan", "Lansing"],
       ["Minnesota", "Saint Paul"],
       ["Mississippi", "Jackson"],
       ["Missouri", "Jefferson City"],
       ["Montana", "Helena"],
       ["Nebraska", "Lincoln"],
       ["Nevada", "Carson City"],
       ["New Hampshire", "Concord"],
       ["New Jersey", "Trenton"],
       ["New York", "Albany"],
       ["New Mexico", "Santa Fe"],
       ["North Carolina", "Raleigh"],
       ["North Dakota", "Bismarck"],
       ["Ohio", "Columbus"],
       ["Oklahoma", "Oklahoma City"],
       ["Oregon", "Salem"],
       ["Pennsylvania", "Harrisonburg"],
       ["Rhode Island", "Providence"],
       ["South Dakota", "Pierre"],
       ["Tennessee", "Nashville"],
       ["Texas", "Austin"],
       ["Utah", "Salt Lake City"],
       ["Vermont", "Montpelier"],
       ["Virginia", "Richmond"],
       ["Washington", "Olympia"],
       ["West Virginia", "Charleston"],
       ["Wisconsin", "Madison"],
       ["Wyoming", "Cheyenne"]]
correct = 0  # correct counter is initialized to 0
for i in range(len(lst)):  # for loop enters beginning from 0 and going from the beginning of the list to the end of its
    # length
    inp = input(f"What is the capital of {lst[i][0]}?: ")  # the users input is gathered through the console
    if inp.lower() == lst[i][1].lower():  # The input and the list element it is being compared to are both converted to
        # lowercase so that case sensitivity is not a problem. If the user's input is the same as the list element,
        # then the program says that, and then the correct counter is incremented by 1
        print("Your answer is correct.")  # success message displayed
        correct += 1  # counter incremented
    else:  # if the input is not the same
        print("Your answer is incorrect")  # the program tells you that the answer was incorrect, and nothing increments
print("The amount of correct answers you got is: ", correct)  # at the very end, when the for loop is finished,
# the total amount of correct answers is displayed using the correct counter's contents.
