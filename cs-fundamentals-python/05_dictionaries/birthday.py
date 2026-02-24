LOOK_UP = 1
ADD = 2
CHANGE = 3
DELETE = 4
QUIT = 5

def menuChoice():
    print("\nFriends and their birthdays")
    print("-----------------------------")
    print("1. Look up a birthday")
    print("2. Add a birthday")
    print("3. Change a birthday")
    print("4. Delete a birthday")
    print("5. Quit the program\n")
    choice = int(input("Enter your choice"))
    return choice

def lookup(birthdays):
    name = input("Enter a name: ")
    print(birthdays.get(name, "Not found."))

def add(birthdays):
    name = input("Enter a name: ")
    if name not in birthdays:
        bday = input("Enter a birthday: ")
        birthdays[name] = bday
    else:
        print("That entry already exists.")

def change(birthdays):
    name = input("Enter a name: ")
    if name in birthdays:
        bday = input("Enter the new birthday: ")
        birthdays[name] = bday
    else:
        print("That name is not found")
def delete(birthdays):
    name = input("Enter a name: ")
    if name in birthdays:
        del birthdays[name]
    else:
        print("That name is not found")
def main():
    birthdays = {}
    choice = menuChoice()
    while choice != QUIT:
        if choice == LOOK_UP:
            lookup(birthdays)
        elif choice == ADD:
            add(birthdays)
        elif choice == DELETE:
            delete(birthdays)
        else:
            print("Value choice must be 1 - 5, please reenter")
        choice = menuChoice()
main()
    
