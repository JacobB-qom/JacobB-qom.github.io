# appending/updating data to json file
import json, os


def append(filename, new_data):
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            try:
                # load existing data from the file
                data = json.load(f)
            except json.JSONDecodeError:
                # handle empty or invalid json data
                data = {}

    else:
        # if the file doesn't exist, start with an empty dictionary
        data = {}

    # append or update new data to the existing data structure
    if isinstance(data, list):  # if existing data is a dictionary
        data.append(new_data)
    elif isinstance(data, dict):  # if the existing data is a dictionary
        data.update(new_data)
    with open(filename, 'w') as f:  # write the updated data back to the file
        json.dump(data, f, indent=3)


# appending data
new = {"user1": {"name": "Name", "age": "23"}}
append("Student.json", new)
