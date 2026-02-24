# create an address book using object IO for storing and viewing an address book
import pickle, os.path, tkinter.messagebox
from tkinter import *


# define Address class
class Address:
    # initialize method that creates an address object with a name, city, state, zip code,
    def __init__(self, name, street, city, state, zipCode):
        self.name = name
        self.street = street
        self.city = city
        self.state = state
        self.zipCode = zipCode


# define an AddressBook class
class AddressBook:
    # initializer method creates the user interface for displaying and processing addresses
    def __init__(self):
        window = Tk()
        window.title("Address Book")
        # variables to store user input
        self.nameVar = StringVar()
        self.streetVar = StringVar()
        self.cityVar = StringVar()
        self.stateVar = StringVar()
        self.zipCodeVar = StringVar()

        # create a frame to house the name label and entry
        frame1 = Frame(window)
        frame1.pack()  # place onto the window
        Label(frame1, text="Name").grid(row=1,column=1,sticky=W)
        Entry(frame1, textvariable=self.nameVar, width=40).grid(row=1, column=2)
        # create a frame to house the street label and entry
        frame2 = Frame(window)
        frame2.pack()  # place onto the window
        Label(frame2, text="Street").grid(row=1, column=1, sticky=W)
        Entry(frame2, textvariable=self.streetVar, width=40).grid(row=1, column=2)
        # for city
        frame3 = Frame(window)
        frame3.pack()  # place onto the window
        Label(frame3, text="City", width=5).grid(row=1, column=1, sticky=W)
        Entry(frame3, textvariable=self.cityVar).grid(row=1, column=2)
        # state

        Label(frame3, text="State").grid(row=1, column=3, sticky=W)
        Entry(frame3, textvariable=self.stateVar, width=5).grid(row=1, column=4)
        # zip code

        Label(frame3, text="Zip").grid(row=1, column=5, sticky=W)
        Entry(frame3, textvariable=self.zipCodeVar, width=5).grid(row=1, column=6)

        # create a frame to house the action buttons
        frame4 = Frame(window)
        frame4.pack()

        # add a button
        Button(frame4, text="Add", command=self.processAdd).grid(row=1, column=1)
        btFirst = Button(frame4, text="First", command=self.processFirst).grid(row=1, column=2)
        btNext = Button(frame4, text="Next", command=self.processNext).grid(row=1, column=3)
        btPrevious = Button(frame4, text="Previous", command=self.processPrevious).grid(row=1, column=4)
        btLast = Button(frame4, text="Last", command=self.processPrevious).grid(row=1, column=5)
        # invoke and store the loadAddress method
        self.addressList = self.loadAddress()
        self.current = 0
        # check if addresslist is greater than 0
        if len(self.addressList) > 0:
            # if true invoke the setaddress method
            self.setAddress()

        window.mainloop()

        # saves address
    def saveAddress(self):
        outFile = open("address.dat", "wb")
        pickle.dump(self.addressList, outFile)
        tkinter.messagebox.showinfo("Address saved", "A new address is saved")
        outFile.close()

        # reads address list into file, if it doesnt exists, returns an empty list
    def loadAddress(self):
        # check if the file exists
        if not os.path.isfile("address.dat"):
            return []

        try:
            inFile = open("address.dat", "rb")
            addressList = pickle.load(inFile)
        except EOFError:
            addressList = []

        inFile.close()
        return addressList

# method creates an address object using the values from the entries
# it appends the object to the list and invokes the saveaddress
# method to store the newly updated list to the file
    def processAdd(self):
        address = Address(self.nameVar.get(),
                          self.streetVar.get(),
                          self.cityVar.get(),
                          self.stateVar.get(),
                          self.zipCodeVar.get())
        self.addressList.append(address)
        self.saveAddress()

    # method resets the current to 0 which points to the first address
    # in the address list. It then sets the address in the entries
    # by invoking the setAddress method
    def processFirst(self):
        self.current = 0
        self.setAddress()

    # method moves current ti point to the next address in the list if the current is not pointing
    # to the last address in the list and resets the address in the entries
    def processNext(self):
        if self.current < len(self.addressList) - 1:
            self.current += 1
            self.setAddress()

    # method moves current to point to the previous address in the list if the current is not pointing
    # to the first address in the list and resets the address in the entries
    def processPrevious(self):
        if self.current > 0:
            self.current -= 1
            self.setAddress()

    # method resets the current to the last index in the address list
    # it then sets the address in the entries by invoking setAddress
    def processLast(self):
        self.current = len(self.addressList) - 1
        self.setAddress()

    # method sets the address fields for the entries
    def setAddress(self):
        self.nameVar.set(self.addressList[self.current].name)
        self.streetVar.set(self.addressList[self.current].street)
        self.cityVar.set(self.addressList[self.current].city)
        self.stateVar.set(self.addressList[self.current].state)
        self.zipCodeVar.set(self.addressList[self.current].zipCode)


# create GUI
AddressBook()
