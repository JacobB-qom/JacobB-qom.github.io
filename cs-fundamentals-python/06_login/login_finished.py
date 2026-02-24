
import login1
import login2
import login_password

def get_login_name(first, last, idnumber):
    # get the first three letters of the first name, if the name is less than 3, the slice will return the whole name
    set1 =  first[0 : 3]
    # get the first three letters of the last name
    set2 = last[0 : 3]
    # get the last three characters of the student ID
    set3 = idnumber[-3 :]
    # put the sets of characters together
    login_name = set1 + set2 + set3
    # return the login name
    return login_name


def valid_password(password):
    # set the boolean variables to false
    correct_length = False
    has_uppercase = False
    has_lowercase = False
    has_digit = False

    #begin the validation, start by testing the passwords length
    if len(password) >= 7:
        correct_length = True

        #test each character and set the appropriate flag when a required character is found
        for ch in password:
            if ch.isupper():
                has_uppercase = True
            if ch.islower():
                has_lowercase = True
            if ch.isdigit():
                has_digit = True

        # determine whether all of the requirements are met, if they are set is_valid to True
        # otherwise, set is_valid to False
        if correct_length and has_uppercase and has_lowercase and has_digit:
            is_valid = True
        else:
            is_valid = False
        #return the is_valid variable
        return is_valid

def main2():
    # get a password from the user
    password = input("Enter your password: ")

    # Validate the password
    while not login_password.valid_password(password):
        print("The password is not valid")
        password = input("Enter your password: ")
    
    print("That is a valid password.")

main2()




