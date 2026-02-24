import json, methods, re # import libraries and external method file
end = "N" # control variable for the whole program, changed by user choosing option 6 and confirming yes
student_id = 0 # the following few variables are just global declarations for ease of function in the 'if' parts
loop_exit = False
name = ""
phone = ""
major = ""
name_regex = r"[A-Z][a-z]{1,9}\s[A-Z][a-z]{1,9}" # regex for the name, starts with uppercase, then lowercase, then a space, then the same as the first ie Jacob Brenner is valid jacob brenner is not
phone_regex = r"([1-9]\d{2})-\d{3}-\d{4}" # regex for the phone. ie 111-111-1111 not 1111111111
major_regex = r"[A-Z]{2,4}" # regex for the major, hard to mess up, max length is 4 characters, all uppercase letters
while end != "Y": # while option 6 hasnt been run entirely through
    with open("students.json") as file: # open the json file
        data = json.load(file) # load the data to a variable
        if data == {}: # if the contents of the json file are currently equal to an empty dictionary
            print("There are currently no students in the system. Please choose option 1 and add some.") # prompts user to enter a student
    print("###############################################") # formatted menu
    print("Welcome to the Student Management System.")
    print("1. Add a student")
    print("2. Remove a student")
    print("3. Modify a student")
    print("4. Query student information")
    print("5. Display all students")
    print("6. Exit")
    print("###############################################")
    inp = int(input("Enter choice: ")) # gather user input for menu choice
    print("###############################################")
########################################################################################################################
    # done
    if inp == 1:  # add a student
        loop_exit = False  # resets the boolean value for the while loop
        all_valid = False # these next four are for making sure the user input is valid before moving on
        valid_name = False
        valid_phone = False
        valid_major = False
        with open("students.json") as file: # open the file as file
            data = json.load(file) # load the data to a variable
        while loop_exit is not True:  # while runs until the if sequence runs in full
            student_id = input("Enter student id 700xxxx: ")  # prompts user to enter a valid id
            if student_id not in data: # if the input student id is not currently in the json file
                if 7000000 <= int(student_id) <= 7009999:  # checks if the input id is correct
                    # the user id, after being verified is saved and used later
                    while all_valid is not True: # runs until every entry is valid
                        while valid_name is not True: # as long as the name is not valid
                            name = input("Enter student name: ") # enter a name
                            if re.match(name_regex, name) is None: # if the entered name is not valid
                                print("Invalid name. Try again.") # error message
                            else: # otherwise
                                valid_name = True # the name is valid and the program moves on
                        while valid_phone is not True: # as long as the phone number is not valid
                            phone = input("Enter student phone number xxx-xxx-xxxx: ") # enter a phone number
                            if re.match(phone_regex, phone) is not None: # if the phone number matches the regular expression
                                valid_phone = True # the phone number is valid, the program moves on
                            else: # otherwise
                                print("Invalid phone number. Try again.") # error message
                        while valid_major is not True: # as long as the major is not valid
                            major = input("Enter student major. CS, CYBR, etc: ").upper() # enter a major
                            if re.match(major_regex, major) is None: # if the major does not match the regular expression
                                print("Invalid major. Try again.") # error message
                            else: # otherwise
                                valid_major = True # the major is valid and the program moves on
                        all_valid = True # every object is valid and the program moves on

                    data_str = {student_id: {"ID": student_id, "Name": name, "Phone": phone, "Major": major}}  # assigns the valid entries to a variable to hold the dictionary of keys and values
                    methods.append("students.json", data_str) # uses the imported methods file to append to the file to the json file
                    print()
                    print("Student added successfully.") # success message
                    print(data_str) # prints newly added data
                    print()
                    loop_exit = True # ends the while loop and returns to the welcome menu
                else:
                    print("Invalid input try again") # error message, returns to the first input in the while loop
            else:
                print("Student ID already exists, try again.") # error message

########################################################################################################################
# done
    elif inp == 2:  # remove a student
        loop_exit = False # resets boolean value for while loop
        with open("students.json") as file: # reads in the data from the file
            data = json.load(file) # assigns the data to a variable for use in the if statement
        while loop_exit is not True: # while the if statement has not been successfully run through
            student_id = input("Enter student id 700xxxx: ") # asks the user to enter an id
            if student_id in data:  # checks if the student id exists in the file
                if 7000000 <= int(student_id) <= 7009999: # if the id is valid
                    methods.query(student_id) # show student information
                    choice = input("Would you like to delete this student? Y|N: ").upper() #asks user to confirm deletion, input is made to be uppercase
                    if choice == "Y": # if the user chooses 'Y'
                        methods.remove(student_id) # using methods, removes the student from the file
                        print()
                        print("Student removed successfully.")  # success message
                        print(student_id)  # prints the student id
                        print()
                        loop_exit = True # exits while loop
                    else: # otherwise
                        loop_exit = True # go back to the menu
                else:
                    print("Invalid input, try again.") # invalid input error message
            else:
                print("Student ID does not exist, try again.") # invalid id entry error message

########################################################################################################################
    # done
    elif inp == 3:  # modify a student
        loop_exit = False # resets boolean value for while loop
        all_valid = False # the next four are for verifying the validity of the user entries
        valid_name = False
        valid_phone = False
        valid_major = False
        temp = {} # holds the student data before any changes, if any, are made, for later comparison
        with open("students.json") as file: # reads in the data from the file
            data = json.load(file) # assigns the data to a variable for use in the if statement
        while loop_exit is not True: # as long as the loop is not ended
            student_id = input("Enter student id 700xxxx: ") # prompts user for a student id
            if student_id in data:  # checks if the student id exists in the file
                if 7000000 <= int(student_id) <= 7009999: # if the student id is valid
                    print(methods.query(student_id)) # print that students data
                    temp = methods.query(student_id) # save the students data for later comparison
                    while all_valid is not True: # while every object is not marked as valid
                        while valid_name is not True: # while the name is not marked as valid
                            choice = input("Would you like to edit the student's name? Y|N: ").upper() # ask user if they wish to change the name
                            if choice == "Y": # if yes
                                name = input("Enter new student name: ") # asks user for a new name
                                if re.match(name_regex, name) is None: # if the name format does not match the regular expression
                                    print("Invalid name. Try again.") # error message
                                else: # otherwise
                                    methods.modify(student_id, "Name", name) # invoke the modify method, and pass the key and new value
                                    valid_name = True # mark the name as valid, and move on
                            else: # if the user does not want to change the name
                                valid_name = True # move on
                        while valid_phone is not True: # while the phone number is not marked as valid
                            choice = input("Would you like to edit the student's phone number? Y|N: ").upper() # ask the user if they wish to change the phone number
                            if choice == "Y": # if yes
                                phone = input("Enter new student phone number xxx-xxx-xxxx: ") # ask the user to enter a new phone number
                                if re.match(phone_regex, phone) is not None: # if the input format matches the regular expression
                                    methods.modify(student_id, "Phone", phone) # invoke the modify method and pass the key and new value
                                    valid_phone = True # mark phone as valid and move on
                                else: # if invalid
                                    print("Invalid phone number. Try again.") # error message
                            else: # if the user does not want to change the phone number
                                valid_phone = True # mark the phone number as valid and move on
                        while valid_major is not True: # as long as the major is not marked as valid
                            choice = input("Would you like to edit the student's major? Y|N: ").upper() # ask the user if they wish to change the major
                            if choice == "Y": # if yes
                                major = input("Enter new student major: ").upper() # ask the user to enter a new student major
                                if re.match(major_regex, major) is None: # if the user entry does not match the regular expression
                                    print("Invalid major. Try again.") # error message
                                else: # otherwise
                                    methods.modify(student_id, "Major", major) # invoke the modify method, and pass the key and new value
                                    valid_major = True # mark the major as valid and move on
                            else: # if the user does not wish to change the major
                                valid_major = True # mark the major as valid and move on
                        all_valid = True # mark every entry as valid, as they have all been verified
                    data_str = {student_id: {"ID": student_id, "Name": name, "Phone": phone, "Major": major}} # entries are saved into key value pairs and save to a dictionary variable
                    print(methods.query(student_id)) # print the new data after the change
                    if temp == methods.query(student_id): # if the original data is equal to the new data
                        print("No data was changed") # inform that nothing was changed
                    loop_exit = True # exit the loop
                else: # data doesnt exist
                    print("Invalid input, try again.") # error message
            else: # invalid student id entered
                print("Student ID does not exist, try again.") # error message

########################################################################################################################
# done
    elif inp == 4: # query a student
        loop_exit = False # reset for the while loop
        with open("students.json", "r") as file:# open the json file
            data = json.load(file) # assign the json data to variable
        while loop_exit is not True:
            student_id = input("Enter student id 700xxxx: ") # prompt user to enter a student id
            if student_id in data: # if the id is found in the data
                student_id = int(student_id) # change it back to string
                if 7000000 <= student_id <= 7009999: # check if valid id
                    print(methods.query(student_id)) # invoke the custom query method
                    loop_exit = True # exit the loop
                else:
                    print("invalid student id, try again.") # error message
            else:
                print("Student ID does not exist in the file, try again.") # error message

########################################################################################################################
# done
    elif inp == 5: # show all students and their data
        with open("students.json", "r") as file: # open the file
            data = json.load(file) # assign the data to a variable
        data = str(data) # change the data to a string
        li = data.split(',') # split the data at the comma
        for i in li: # for every item in the list
            print(i) # print the item
            if i[len(i) - 1] == '}': # if the last index of the line is a bracket
                print() # print an empty line for visual appeal

########################################################################################################################
# done
    elif inp == 6: # exit
        confirm = input("Are you sure? Y|N: ").upper() # confirmation message
        if confirm == "Y": # if the user enters y
            end = "Y"# end the program
        elif confirm == "N": # if the user enters n
            print()

########################################################################################################################

print("###############################################")
print("Student Management Service Terminated. Goodbye.")
print("###############################################")

########################################################################################################################