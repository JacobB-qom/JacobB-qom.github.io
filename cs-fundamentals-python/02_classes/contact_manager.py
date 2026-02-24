import contact  # FIXED: was `import example3` — module renamed to contact.py during reorganization
import pickle

LOOK_UP = 1
ADD = 2
CHANGE = 3
DELETE = 4
QUIT = 5

FILENAME = "example3.dat"

def loadContacts():
    try:
        inputFile = open(FILENAME, "rb")
        contactDct = pickle.load(inputFile)
        inputFile.close()
    except IOError:
        contactDct = {}
    return contactDct

def getMenuChoice():
    print()
    print("MENU")
    print("----")
    print("1. Look Up Contact")
    print("2. Add a new contact")
    print("3. Change a contact")
    print("4. delete a contact")
    print("5. Quit")
    print()

    choice = int(input("Enter: "))
    while choice < LOOK_UP or choice > QUIT:
        choice = int(input("Enter a valid (1-5) choice: "))
    return choice

def lookUp(myContacts):
    name =  input("Enter a name: ")
    print(myContacts.get(name, "That name is not found"))

def add(myContacts):
    name = input("Name: ")
    if name not in myContacts:
        phone = input("Phone: ")
        email = input("Email: ")
        entry = contact.Contact(name, phone, email)  # FIXED: was `example3.example3(...)` — wrong module and wrong class name
        myContacts[name] = entry
        print("The entry has been added")
    else:
        print("That name already exists")

def change(myContacts):
    name = input("Enter a name: ")
    if name in myContacts:
        phone = input("enter a new phone number")
        email = input("enter a new email address")
        entry = contact.Contact(name, phone, email)  # FIXED: was `contact.example3(...)` — Contact is the class name, not example3
        myContacts[name] = entry
        print("Information updated")
    else:
        print("That name is not found")

def delete(myContacts):
    name = input("Enter a name: ")
    if name in myContacts:
        del myContacts[name]
        print("Entry deleted")
    else:
        print("That name is not found")

def saveContacts(myContacts):
    outputFile = open(FILENAME, "wb")
    pickle.dump(myContacts, outputFile)
    outputFile.close()  # FIXED: missing — file was opened but never closed, risking data not being flushed to disk

def main():
    myContacts = loadContacts()
    choice = getMenuChoice()
    while choice != QUIT:
        if choice == LOOK_UP:
            lookUp(myContacts)
        elif choice == ADD:
            add(myContacts)
        elif choice == CHANGE:
            change(myContacts)
        elif choice == DELETE:
            delete(myContacts)
        choice = getMenuChoice()

    saveContacts(myContacts)

main()
