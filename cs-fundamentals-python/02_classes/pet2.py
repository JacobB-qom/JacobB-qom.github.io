from pet import Pet

def main():
    myPet = Pet()
    name = input("Enter the pets name: ")
    aType = input("Enter the type of pet: ")
    age = input("Enter the pet's age: ")

    myPet.setName(name)  # FIXED: was `myPet.setName("name")` — passed the string literal "name" instead of the variable name
    myPet.setAnimalType(aType)
    myPet.setAge(age)

    print("Name: ", myPet.getName())
    print("Type: ", myPet.getAnimalType())
    print("Age: ", myPet.getAge())

    print()
    print("Printing using the str")
    print(myPet)

main()
