import json, os


def append(filename, new_data): # this is basically if not the exact the same method as was given during class for adding entries to the file
    if os.path.exists(filename):
        with open(filename, "r") as file:
            try:
                data = json.load(file)
            except json.JSONDecodeError:
                data = {}
    else:
        data = {}

    if isinstance(data, list): # if the data is formatted as a list
        data.append(new_data) # append the data
    elif isinstance(data, dict): # if the data is formatted as a dictionary
        data.update(new_data) # update the data
    with open(filename, "w") as file: # save the changes to the file
        json.dump(data, file, indent=4)

def remove(student_id, filename = "students.json"): # custom remove method, takes a student id as argument, and automatically assigns the filename
        with open(filename, "r") as file: # open the file as a file
            data = json.load(file) # load the data to a variable
            del data[str(student_id)] # delete all of the data located at the key of the passed student id
            with open(filename, "w") as file: # open the file for writing
                json.dump(data, file, indent=4) # and save the change

def query(student_id, filename = "students.json"): # custom query method, takes a student id as argument, autmatically assigns the filename
    with open(filename, "r") as file: # open the file as file
        data = json.load(file) # assign the data to a variable
        return str(data[str(student_id)]) # return the data found at the key of the student id passed in


def modify(student_id, which, to_change, filename = "students.json"): # custom modify method, takes a student id,                                                                # the object to be changed, and what it will be changed to
    with open(filename, "r") as file: # open file as file
        data = json.load(file) # read in data to a variable
        student = data[str(student_id)] # assign the data found at the key of the student id passed in
        if which == "Name": # if the 'which' argument is 'Name'
            student[which] = to_change # the key 'Name''s value under this segment of data is changed to what was input by the user
        elif which == "Phone": # if the 'which' argument is 'Phone'
            student[which] = to_change # the key 'Phone''s value under this segment of data is changed to what was input by the user
        elif which == "Major": # if the 'which' argument is 'Major'
            student[which] = to_change # the key 'Major''s value under this segment of data is changed to what was input by the user
        with open(filename, "w") as file: # open the file again for writing
            json.dump(data, file, indent=4) # and save the changes
