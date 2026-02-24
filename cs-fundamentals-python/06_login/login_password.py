# validating the characters in a password
# the password must be at least seven characters long
# it must contain at least one uppercase letter
# it must contain at least one lowercase letter
# it must contain at least one numerical digit

# algorithm for the function
# valid password function:
#   set the correct_length variable to false
#   set the has_uppercase variable to false
#   set the has_lowercase variable to false
#   set the has_digit variable to false
#   if the passwords length is seven characters or greater:
#       set the correct_length variable to true
#       for each character in the password:
#           if the character is an uppercase letter:
#               set the has_uppercase variable to true
#           if the character is a lowercase letter:
#               set the has_lowercase variable to true
#           if the character is a digit:
#               set the has_digit variable to true

#   if correct_length and has_uppercase and has_lowercase and has_digit:
#       set the is_valid variable to true
#   else:
#       set the is_valid variable to false
#   return the is_valid variable



# the get_login_name function accepts a first name, last name, and ID number as arguments
# it returns a system login name
import login1
import login2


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
