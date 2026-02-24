# Jacob Brenner
# CS 222 01
# Program Assignment Chapter 10 Old Book
# due march 01
#
# [FIXED by Claude]
# Original issue: (1) __init__ assigned self.fName = firstName, self.mName = middleName,
#   self.lName = lastName — but the parameters are named fName, mName, lName.
#   `firstName`, `middleName`, and `lastName` do not exist anywhere, so every
#   call to Patient(...) raised a NameError before the object was created.
#   The same wrong names were used in setfName, setmName, and setlName.
#   (2) All 10 getter methods were defined with an extra parameter, e.g.
#   `def getfName(self, fName)` — making calls like patient.getfName() raise
#   a TypeError (missing argument).
# Fix applied:    __init__ and all three name-setters now use the correct
#   parameter names (fName, mName, lName). All getter methods now take only
#   `self` as a parameter.
class Patient:

    def __init__(self, fName, mName, lName, address, city, state, zipCode, phone, sosName, sosNumber):
        self.fName = fName
        self.mName = mName
        self.lName = lName
        self.address = address
        self.city = city
        self.state = state
        self.zipCode = zipCode
        self.phone = phone
        self.sosName = sosName
        self.sosNumber = sosNumber

    def setfName(self, fName):
        self.fName = fName
    def setmName(self, mName):
        self.mName = mName
    def setlName(self, lName):
        self.lName = lName
    def setAddress(self, address):
        self.address = address
    def setCity(self, city):
        self.city = city
    def setState(self, state):
        self.state = state
    def setZip(self, zipCode):
        self.zipCode = zipCode
    def setPhone(self, phone):
        self.phone = phone
    def setSOSName(self, sosName):
        self.sosName = sosName
    def setSOSNumber(self, sosNumber):
        self.sosNumber = sosNumber

    def getfName(self):
        return self.fName
    def getmName(self):
        return self.mName
    def getlName(self):
        return self.lName
    def getAddress(self):
        return self.address
    def getCity(self):
        return self.city
    def getState(self):
        return self.state
    def getZip(self):
        return self.zipCode
    def getPhone(self):
        return self.phone
    def getSOSName(self):
        return self.sosName
    def getSOSNumber(self):
        return self.sosNumber

    def __str__(self):
        patient_info = "First Name: " + self.fName
        patient_info += "\nMiddle Name: " + self.mName
        patient_info += "\nLast Name: " + self.lName
        patient_info += "\nAddress: " + self.address
        patient_info += "\nCity: " + self.city
        patient_info += "\nZip Code: " + self.zipCode
        patient_info += "\nPersonal phone: " + self.phone
        patient_info += "\nEmergency Contact Name: " + self.sosName
        patient_info += "\nEmergency Contact Phone Number: " + self.sosNumber
        return patient_info
