# Jacob Brenner
# CS 222 01
# Program Assignment Chapter 10 Old Book
# March 1, 2023


from patient import Patient
from procedure import Procedure

drName = ["Dr. Irvine", "Dr. Jamison", "Dr. Smith"]
date = "February 27, 2023"
procedures = ["Physical Exam", "X-Ray", "Blood Test"]
cost = ["250.00", "500.00", "200.00"]
fName = "John"
mName = "David"
lName = "Doe"
address = "123 Rayny St"
city = "Springfield"
zipCode = "60152"
phone = "816-555-5555"
sosName = "Mary Doe"
sosNumber = "816-322-2223"


def patient():

    
    print("|Name: " + fName + " " + mName + " " + lName + "|")
    print("\n|Address: " + address + " " + "|City: " + city + " " + "|Zip Code" + " " + zipCode + "|")
    print("\n|Phone: " + phone + "|Emergency Contact: " + sosName + ", " + sosNumber + "|")


def procedure():

    
    print("Procedure: " + procedures[0])
    print("Date: " + date)
    print("Doctor: " + drName[0])
    print("Cost: " + cost[0])

    print("\nProcedure #2")
    print("Procedure: " + procedures[1])
    print("Date: " + date)
    print("Doctor: " + drName[1])
    print("Cost: " + cost[1])

    print("\nProcedure #3")
    print("Procedure: " + procedures[2])
    print("Date: " + date)
    print("Doctor: " + drName[2])
    print("Cost: " + cost[2])

patient()
procedure()
    




