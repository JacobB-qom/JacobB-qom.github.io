import hashlib
import menus, re # import the database
from sqlalchemy import *
from sqlalchemy.orm import sessionmaker, declarative_base
Base = declarative_base()
engine = create_engine('sqlite:///students.db', echo=True)

# tables
class Student(Base): # students table
    __tablename__ = 'students' # table name
    id = Column(String(7), primary_key=True, unique=True) # student id
    name = Column(String(32), nullable=False) # sutdent name
    age = Column(Integer) # student age
    gender = Column(String(1)) # student gender
    major = Column(String(32)) # student major
    phone = Column(String(32)) # student phone number

class User(Base): # users table
    __tablename__ = 'users' # table name
    name = Column(String(32), primary_key=True, nullable=False) # user name
    password = Column(String(512)) # user password, saved hashed as md5

class Score(Base): # scores table
    __tablename__ = 'score' # table name
    id = Column(String(7), primary_key=True, unique=True) # student id
    name = Column(String(32), nullable=False) # student name
    CS1030 = Column(Integer) # students cs1030 score
    CS2030 = Column(Integer) # students cs 2030 score
    CS4060 = Column(Integer) # students cs 4060 score
# below is instantiating the database and its object to use it with
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()
connection = engine.connect()
def main(): # main method
    logged_in = False # verifies if the user is successfully logged in
    welcome_loop_end = False # as long as this is false, the program continues, Trueif chosen in option 6
    username = "" # initializer variables
    password = ""
    user_regex = r"[A-Za-z]{3,20}[0-9]{3}"  # username format ex BrennerJacob111
    pass_regex = r"^[!@#$%^&*].*(?=.*\d)(?=.*[a-z])(?=.*[A-Z]).{6,12}$"  # password format ex %reAdY5
    name_regex = r"[A-Z][a-z]{1,9}\s[A-Z][a-z]{1,9}" # name format ex Jacob Brenner
    phone_regex = r"([1-9]\d{2})-\d{3}-\d{4}" # phone format ex 111-111-1111
    major_regex = r"[A-Z]{2,4}" # major format ex CS or CYBR
    while welcome_loop_end is not True:
        while logged_in is not True:
            print("########################################################")
            check = input("Do you have an account? Y|N: ").upper() # prompt user if they do or dont have an account already
            valid_user = False # initializer variables for validation
            valid_password = False
            if check == "Y":  # login process for existing user
                print("########################################################")
                print("Register your username and password.")
                print()
                while valid_user is not True: # as long as the username has not been validated as correct
                    login_user = input("Enter your username, eg LastFirst111: ") # prompts user to enter a username
                    if re.match(user_regex, login_user) is not None: # if the entry matches the regex
                        valid_user = True # username validated
                    else:
                        print("Invalid Username, try again.") # error message
                while valid_password is not True: # as long as the password is not validated correct
                    password = input("Enter your password: ") # prompt user to input a password
                    if re.match(pass_regex, password) is not None: # if the entry matches the regex
                        valid_password = True # password validated
                    else:
                        print("Invalid Password, try again.") # error message
            else:
                print("########################################################")
                reg = input("Would you like to register an account? Y|N: ").upper() # asks the user if they would like to register an account
                if reg == "Y": # the user does want to register an account
                    print("########################################################") # register ui
                    while valid_user is not True: # as long as the username hasnt been validated
                        username = input("Choose a username, ex LastFirst111: ") # ask the user to enter a username
                        if re.match(user_regex, username) is not None: # if the entry matches the regex
                            valid_user = True # the username is valid
                        else: # otherwise
                            print("Invalid Username, try again.") # error message
                    while valid_password is not True:  # while password is not yet validated
                        password = input("Choose a password, ex $Warm5: ")  # ask user to enter a password
                        if re.match(pass_regex, password) is not None:  # if the password follows the requirements
                            valid_password = True  # validate password
                        else:  # if password does not follow requirements
                            print("Invalid Password, try again.")  # error message
                    # register the username and password as the user in the database
                    p2 = hashlib.md5(password.encode()) # encrypt the password
                    session.add(User(name=username, password=str(p2))) # add the username and encrypted password to User
                    session.commit() # save everything to the User database
                else: # when the user says no
                    print("goodbye")
                    welcome_loop_end = True # terminate program
            logged_in = True # verifies the user is logged in correctly, only activates if user logs in or registers
        menus.welcome() # prints the welcome menu
        choice = int(input("Choose an option: ")) # asks the user to choose from the menu
########################################################################################################################
        # done
        if choice == 1: # add student
            loop_exit = False # initializer variables for validation of entries
            all_valid = False # checks when all entries are valid
            valid_name = False
            valid_age = False
            valid_gender = False
            valid_phone = False
            valid_major = False
            user_id, name, age, gender, phone, major = "", "", "", "", "", "" # initializers for values to be entered to db
            while loop_exit is not True: # as long as the loop continues
                student_id = input("Enter a valid student id (700xxxxx): ") # prompt the user for a student id
                if not session.get(Student, student_id): # if the student is not currently found in the Student database
                    if 70000000 <= int(student_id) <= 70099999: # and if the student id is a valid value
                        while all_valid is not True: # as long as all information remains unvalidated
                            while valid_name is not True: # as long as the name is not validated
                                name = input("Enter a student name: ") # prompt the user to enter a name
                                if re.match(name_regex, name) is not None: # if the name matches the regex
                                    valid_name = True # validate the name
                                else: # otherwise
                                    print("Invalid Name, try again.") # error message, asks again
                            while valid_age is not True: # as long as the age is not validated
                                age = int(input("Enter a student age: ")) # prompt the user to enter an age
                                if 0 < age < 100: # if the age is between 0 and 100
                                    valid_age = True # validate age
                                else: # otherwise
                                    print("Invalid Age, try again.")  # error message, then ask again
                            while valid_gender is not True: # as long as the gender is not validated
                                gender = input("Enter a student gender: ").upper() # prompt user to enter a gender
                                if len(gender) < 1 or len(gender) > 2: # if the length of entry is not 1
                                    print("Invalid Gender input, try again.") # error message, ask again
                                else: # otherwise
                                    valid_gender = True # validate gender
                            while valid_phone is not True: # as long as phone number is not validated
                                phone = input("Enter a student phone: ") # prompt user to enter a phone number
                                if re.match(phone_regex, phone) is not None: # if the number matches the regex
                                    valid_phone = True # validate the phone number
                                else: # otherwise
                                    print("Invalid Phone, try again.") # error message, ask again
                            while valid_major is not True: # as long as major is not validated
                                major = input("Enter a student major: ").upper()
                                if re.match(major_regex, major) is not None: # if the major matches the regex
                                    valid_major = True # validate major
                                else:
                                    print("Invalid Major, try again.") # error message, ask again
                            all_valid = True # all information has been marked as valid
                        # Add all the information to the Student database
                        session.add(Student(id=student_id, name=name, age=age, gender=gender, major=major, phone=phone))
                        # Add the id and the name into the Score database, as well as initializing the scores to 0
                        session.add(Score(id=student_id, name=name, CS1030=0, CS2030=0, CS4060=0))
                        session.commit() # save everything to the database
                    else:  # if student id is invalid
                        print("invalid student id, try again.") # error message
                else: # if student already exists
                    print("Student already exists, try again.") # error message
                loop_exit = True # exit this loop, and then go back to the welcome menu
########################################################################################################################
        # mostly done, when the data is printed, the actual values aren't given, rather the "database objects"
        # are given, the objects that contain what the user actually wants to see, I think
        elif choice == 2: # show student
            loop_exit = False #
            while loop_exit is not True:
                print("Choose from the following: ") # asks user which options they want to choose
                print("1. show all students")
                print("2. show a student by id")
                print("3. exit")
                choice = int(input("which one?: "))
                if choice == 1: # if user chooses show all students
                    result = session.query(Student).all() # assign the data from all students to result
                    print(result) # print all the data to the console
                    loop_exit = True # exit this option and go back to the welcome menu
                elif choice == 2: # if user wants to see just one student's information
                    student_id = input("Enter a valid student id (700xxxxx): ") # prompt user for a student id
                    if session.get(Student, student_id): # if the id is found in the database
                        result = session.query(Student).filter(Student.id == student_id).all() # assign data to variable
                        print(result) # print results
                        loop_exit = True # exit loop back to the welcome menu
                    else: #if the id is invalid or not found
                        print("Student does not exist, try again.") # error message
                elif choice == 3: # if entry 3
                    loop_exit = True # exit to welcome menu
                else:
                    print("invalid input, try again.") # error message

########################################################################################################################
        # done
        elif choice == 3: # modify student
            loop_exit = False # initializer variables for validation
            valid_name = False
            valid_age = False
            valid_gender = False
            valid_phone = False
            valid_major = False
            all_valid = False # checks if all information has been marked as valid
            while loop_exit is not True: # as long as the loop continues
                student_id = input("Enter a valid student id (700xxxxx): ") # ask for student id
                if session.get(Student, student_id): # if the student id is found in the database
                    inp = input("Do you wish to modify this student? Y|N: ").upper() # confirm modification
                    if inp == "Y": # if confirm yes
                        while all_valid is not True: # as long as all the information is not validated
                            while valid_name is not True: # as long as the name is not validated
                                opt = input("Do you wish to correct the student's name? Y|N: ") # ask if user wants to change the name
                                if opt == "Y": # if yes
                                    student = session.get(Student, student_id) #assign the students data to a variable
                                    name = input("Enter a new student name: ") # ask for the new name
                                    if re.match(name_regex, name) is not None: # if the name matches the regex
                                        student.name = name # change the students name column
                                        valid_name = True # validate name
                                    else: # otherwise
                                        print("Invalid Name, try again.") # error message
                                else: # if the user doesn't want to change the name
                                    valid_name = True # mark the name as valid
                                while valid_age is not True: # as long as the age is not validated
                                    opt = input("Do you wish to correct the student's age?: Y|N: ").upper() # ask if user wants to change the age
                                    if opt == "Y": # if yes
                                        # [FIXED by Claude] Was `session.get(Score, student_id)` — used Score table
                                        # instead of Student table, so age/gender/phone/major updates would fail
                                        # with AttributeError since Score has no such columns
                                        student = session.get(Student, student_id) # assign student data to variable
                                        age = int(input("Enter a new student age: ")) # ask for new age
                                        if 1 < age < 100: # if the age is between 0 and 100
                                            student.age = age # change the students age column
                                            valid_age = True # validate age
                                        else:
                                            print("Invalid Age, try again.") # error message
                                    else: # if the user doesn't want to change the age
                                        valid_age = True # mark the age as valid
                                while valid_gender is not True: # as long as the gender is not validated
                                    opt = input("Do you wish to correct the student's gender? Y|N: ").upper() # ask if user wants to change the gender
                                    if opt == "Y": # if yes
                                        student = session.get(Student, student_id) # [FIXED by Claude] Was Score
                                        gender = input("Enter a new student gender: ") # ask for new gender
                                        if gender == "M" or gender == "F": # if m or f
                                            student.gender = gender #change students gender column
                                            valid_gender = True # validate gender
                                        else: #
                                            print("Invalid gender, try again.") # error message
                                    else: # if the user does not want to change the gender
                                        valid_gender = True # mark the gender as valid
                                while valid_phone is not True: # as long as the phone is not validated
                                    opt = input("Do you wish to correct the student's phone? Y|N: ").upper()  # ask if user wants to change phone
                                    if opt == "Y": # if yes
                                        student = session.get(Student, student_id) # [FIXED by Claude] Was Score
                                        phone = input("Enter a new student phone: ") # ask user for new phone
                                        if re.match(phone_regex, phone) is not None: # if the phone matches the regex
                                            student.phone = phone # change the students phone column
                                            valid_phone = True # validate phone
                                        else: # if not
                                            print("Invalid Phone, try again.") # error message
                                    else: # if no
                                        valid_phone = True # mark phone as valid
                                while valid_major is not True: # as long as the major is not validated
                                    opt = input("Do you wish to correct the student's major? Y|N: ").upper() # ask user if they want to change the major
                                    if opt == "Y": # if yes
                                        student = session.get(Student, student_id) # [FIXED by Claude] Was Score
                                        major = input("Enter a new student major: ") # ask user for new major
                                        if re.match(major_regex, major) is not None: # if the major matches the regex
                                            student.major = major # change student major column
                                            valid_major = True # validate major
                                        else: # if not
                                            print("Invalid Major, try again.") # error message
                                    else: # if the user does not want to change the major
                                        valid_major = True # mark the major as valid
                                session.commit() # save all the changes made within the loop
                                all_valid = True # mark all true
                        loop_exit = True  # exit loop, go back to welcome menu
                    else: # if user does not enter Y
                        print("nothing changed.") # inform nothing changed
                        loop_exit = True # exit back to welcome menu
                else: # if invalid student id
                    print("Student does not exist, try again.") # error message
########################################################################################################################
        # done
        elif choice == 4: # delete student
            loop_exit = False # initialize variable
            while loop_exit is not True: # as long as loop continues
                student_id = input("Enter a valid student id (700xxxxx): ") # ask user for valid student id
                if session.get(Student, student_id): # if student id exists in the database
                    choice = input("Do you want to delete this student? Y|N: ").upper() # ask for confirmation
                    if choice == "Y": # if confirmed
                        session.query(Student).filter(Student.id == student_id).delete(synchronize_session=False) # find the student, and delete them from the database
                        session.commit() # save the changes
                        print("Student deleted.") # message
                        loop_exit = True # exit back to welcome menu
                else: # if invalid id
                    print("Student does not exist, try again.") # error message
########################################################################################################################
        # done
        elif choice == 5: # query scores
            loop_exit = False # initialize validation variables
            valid1 = False
            valid2 = False
            valid3 = False
            print("Choose an option:") # show options for this section
            print("1. Display student score by name")
            print("2. Update student score by ID")
            choice = int(input("Enter your choice: "))
            if choice == 1: # if user chooses 1
                for student in session.query(Student).filter(Student.name).all(): # iterate through every item in db by name
                    print(student.name) #print the student name
            elif choice == 2: # if the user chooses 2
                while loop_exit is not True: # as long as loop continues
                    student_id = input("Enter student ID: ") # ask for a valid id
                    if session.get(Score, student_id): # if that id exists in the database
                        student = session.get(Score, student_id) # assign the student data to a variable
                        while valid1 is not True: # as long as the first verification is not done
                            choice = input("do you want to change this students CS1030 grade? Y|N: ").upper() # ask if the user wants to change this score
                            if choice == "Y": # if yes
                                score = int(input("Enter new score: ")) # ask for new score
                                if 0 <= score <= 100: # if the score is inclusively between 0 and 100
                                    student.CS1030 = score # change the value of the column
                                    valid1 = True # validate change
                                else: # otherwise
                                    print("Invalid score, try again.") # error message
                            else: # otherwise
                                valid1 = True # mark as validated change
                        while valid2 is not True: # as long as not validated
                            choice = input("do you want to change this students CS2030 grade? Y|N: ").upper() # ask if user wants to change the grade
                            if choice == "Y": # if yes
                                score = int(input("Enter new score: ")) # ask for new score
                                if 0 <= score <= 100: # if within the correct range
                                    student.CS2030 = score # change the value in the column
                                    valid2 = True # validate change
                                else: # otherwise
                                    print("Invalid score, try again.") # error message
                            else: # otherwise
                                valid2 = True # mark as validated change
                        while valid3 is not True: # as long as not marked validated change
                            choice = input("do you want to change this students CS4060 grade? Y|N: ").upper() # ask user if they want to change the grade
                            if choice == "Y": # if yes
                                score = int(input("Enter new score: ")) # asks user for new score
                                if 0 <= score <= 100: # if within correct range
                                    student.CS4060 = score # change the value in the column
                                    valid3 = True # validate change
                                else: # otherwise
                                    print("invalid range, try again.") # error message
                            else: # if not
                                valid3 = True # mark as validated change
                        session.commit() # save all changes made to database
                        loop_exit = True # exit back to welcome menu
                    else: # if invalid id
                        print("Student does not exist, try again.") # error message
            else: # if not 1 or 2
                print("Invalid option, try again.") # error message

########################################################################################################################
        # done
        elif choice == 6: # exit
            check = input("Are you sure you wish to exit? Y|N: ").upper() # ask user for confirmation
            if check == "Y": # if confirm
                print("Student Management System Terminated") # goodbye messages
                print("Goodbye")
                welcome_loop_end = True # end the main loop
            else: # if no
                menus.welcome() # go back to main menu
########################################################################################################################
main()