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
    
