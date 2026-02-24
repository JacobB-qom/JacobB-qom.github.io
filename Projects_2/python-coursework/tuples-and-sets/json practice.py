import json

import json2, requests
from pprint import pprint

data = {"name":"Alice", "age":30, "city":"New York"}
# convert to json string
json_str = json.dumps(data)
print(json_str)

with open("data.json", "w") as file:
    json.dump(data, file)

##
# convert json to python
# to convert json data into python object, use load or loads
with open("data.json", "r") as file:
    data = json.load(file)
    print(data)

##
# working with json files
# json files store data as a string, but when the file is read, python converts it into the appropriate data type

# pretty print json data with indentation and separators
json_str = json.dumps(data, indent=2, separators=(',', ': '))
print(json_str)

# handling json data types
# pythons json module can handle common data types like:
# dict converted to json object
# list converted to json array
# strings, numbers, booleans, none
data = {
    "Name": "Hank",
    "Age": 37,
    "Friends": ["Name", "Nam", "Naan"],
    "is_student": False,
    "Address": None
}
json_data = json.dumps(data, indent=4)
print(json_data)

# error handling, always handle errors when working with user input or external files
# json.JSONDecodeError: raised when parsing invalid json data
# TypeError: Raised if the data being serialized isnt supported by json
try:
    json_data = json.loads("{'Name': 'Rock', 'age': }")
except json.JSONDecodeError as e:
    print(f"Error decoding JSON: {e}")

# custom serialization/deserialization:
# control how custom python objects are serialized using the default argument for dumps()
# and deserialized with argument for loads()


def custom_serializer(obj):
    if isinstance(obj, tuple):
        return list(obj)  # convert tuple to list
    raise TypeError("Type not serializable")


data = {"fruits": ("apples", "oranges", "banana")}
json_string = json.dumps(data, default=custom_serializer)
print(json_string)
# json and api's (application programming interface)
# json is commonly used in web apis
response = requests.get("https://api.github.com")
print(json.dumps(response.json(), indent=3, sort_keys=True))
print("\n")
pprint(response.json())  # converts json to python dict
print("\n")

api_data = response.json()
for key in api_data:
    print(key, ":", api_data[key])
