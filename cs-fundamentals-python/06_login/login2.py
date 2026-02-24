#this part gets the users first name, last name, and student id number, and uses that data to generate a system login name
import login1
def main():
    #get the user's first name, last name and id number
    first = input('Enter your first name: ')
    last = input('Enter your last name: ')
    idnumber = input('Enter your student ID: ')
    # get the login name
    print("Your system login name is: ")
    print(login1.get_login_name(first, last, idnumber))
# call the main function
main()
