# Jacob Brenner 700757758
# Guess the capitals
# a 2d list is created, the first column contains every state in proper case, and the second column contains their
# capitals in the same form
import random  # import random module

states = {1: "Alabama",  # dictionary 2, containing the state names
          2: "Alaska",
          3: "Arizona",
          4: "Arkansas",
          5: "California",
          6: "Colorado",
          7: "Connecticut",
          8: "Delaware",
          9: "Florida",
          10: "Georgia",
          11: "Hawaii",
          12: "Idaho",
          13: "Illinois",
          14: "Indiana",
          15: "Iowa",
          16: "Kansas",
          17: "Kentucky",
          18: "Louisiana",
          19: "Maine",
          20: "Maryland",
          21: "Massachusetts",
          22: "Michigan",
          23: "Minnesota",
          24: "Mississippi",
          25: "Missouri",
          26: "Montana",
          27: "Nebraska",
          28: "Nevada",
          29: "New Hampshire",
          30: "New Jersey",
          31: "New York",
          32: "New Mexico",
          33: "North Carolina",
          34: "North Dakota",
          35: "Ohio",
          36: "Oklahoma",
          37: "Oregon",
          38: "Pennsylvania",
          39: "Rhode Island",
          40: "South Dakota",
          41: "Tennessee",
          42: "Texas",
          43: "Utah",
          44: "Vermont",
          45: "Virginia",
          46: "Washington",
          47: "West Virginia",
          48: "Wisconsin",
          49: "Wyoming"}
capitals = {1: "Montgomery",  # dictionary 1, containing the state capitals
            2: "Juneau",
            3: "Phoenix",
            4: "Little Rock",
            5: "Sacramento",
            6: "Denver",
            7: "Hartford",
            8: "Dover",
            9: "Tallahassee",
            10: "Atlanta",
            11: "Honolulu",
            12: "Boise",
            13: "Springfield",
            14: "Indianapolis",
            15: "Des Moines",
            16: "Topeka",
            17: "Frankfort",
            18: "Baton Rouge",
            19: "Augusta",
            20: "Annapolis",
            21: "Boston",
            22: "Lansing",
            23: "Saint Paul",
            24: "Jackson",
            25: "Jefferson City",
            26: "Helena",
            27: "Lincoln",
            28: "Carson City",
            29: "Concord",
            30: "Trenton",
            31: "Albany",
            32: "Santa Fe",
            33: "Raleigh",
            34: "Bismarck",
            35: "Columbus",
            36: "Oklahoma City",
            37: "Salem",
            38: "Harrisonburg",
            39: "Providence",
            40: "Pierre",
            41: "Nashville",
            42: "Austin",
            43: "Salt Lake City",
            44: "Montpelier",
            45: "Richmond",
            46: "Olympia",
            47: "Charleston",
            48: "Madison",
            49: "Cheyenne"}
nums = [1, 2, 3, 4, 5, 6, 7, 8,  # list to keep track of what keys were accessed during the loop
        9, 10, 11, 12, 13, 14,
        15, 16, 17, 18, 19, 20,
        21, 22, 23, 24, 25, 26,
        27, 28, 29, 30, 31, 32,
        33, 34, 35, 36, 37, 38,
        39, 40, 41, 42, 43, 44,
        45, 46, 47, 48, 49]
correct = 0  # correct counter is initialized to 0
while len(nums) != 0:  # while the length of nums is not 0
    rand_num = random.randint(1, 49)  # generate a random number
    if rand_num in nums:  # checks if the random number is in the list
        inp = input(f"What is the capital of {states[rand_num]}?: ")  # the users input is gathered through the console
        if inp.lower() == capitals[rand_num].lower():  # checks if the correct answer is entered
            print("Your answer is correct.")  # success message displayed
            correct += 1  # counter incremented
            nums.remove(rand_num)  # removes the index from the list to remove it from being chosen again
        else:
            print("Your answer is incorrect")  # error message displayed
            nums.remove(rand_num)  # removes the index from the list to remove it from being chosen again
print("The amount of correct answers you got is: ", correct)  # at the very end, when the for loop is finished,
# the total amount of correct answers is displayed using the correct counter's contents.
