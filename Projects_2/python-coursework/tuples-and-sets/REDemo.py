import re

regex = r"\d{3}-\d{2}-\d{4}"  # ssn regex
ssn = input("Enter ssn: ")
match1 = re.match(regex, ssn)
if match1 is not None:
    print(f"{ssn} is valid")
    print(f"starting position of the match {match1.start()}")
    print(f"ending position of the match {match1.end()}")
else:
    print(f"{ssn} is not valid")

# telephone numbers
regex = r"([1-9]\d{2})-\d{3}-d{4}"
phone = input("cell phone: ")
match1 = re.match(regex, phone)
if match1 is not None:
    print(f"{phone} is valid")
else:
    print(f"{phone} is not valid")

# account name
regex = "^[A-Z][a-z]{3,6}"
username = input("please enter account name: ")
match1 = re.match(regex, username)
if match1 is not None:
    print(f"welcome {username}")
else:
    print(f"{username} invalid")

# stripping the user email at the @
regex = r"^(.*)(?=@)"  # capturing just the username
email = "jxb77580@ucmo.edu"
match = re.search(regex, email)
if match is not None:
    # group() method returns the complete matched subgroup by default
    # or a tuple of matched subgroups depending on the number of args
    print("Username: ", match.group())

# \w matches any alphanumeric character [a-zA-Z0-9]
regex = r"^(\w+)@(\w+).(\w+)$"
match = re.match(regex, email)

print(match.group())  # entire match
print(match.group(1))  # first subgroup
print(match.group(2))  # second subgroup
print(match.group(3))  # third subgroup
print(match.group(1, 2, 3))
