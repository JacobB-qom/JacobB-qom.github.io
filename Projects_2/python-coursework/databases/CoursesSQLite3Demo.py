import sqlite3

# connecting to sqlite database by using connect() method
# if that database does not exist, make one
conn = sqlite3.connect("Courses.db")

# returns a database cursor object to execute sql statements
cursor = conn.cursor()

# drop tables if it exists
cursor.execute("DROP TABLE IF EXISTS User")
cursor.execute("DROP TABLE IF EXISTS Course")
cursor.execute("DROP TABLE IF EXISTS Student")

# create the user table
cursor.execute("create table User ( " + "userId integer not null, username varchar(32) not null, " +
               "password varchar(512) not null, " + "primary key (userId))")

# insert user entry
cursor.execute("insert into User (userId, username, password)" + "values (1, 'stan0001', '@cHapter1')")
cursor.execute("insert into User (userId, username, password) " + "values (2, 'britt0002', 'password123')")
# create the Course table
cursor.execute("create table Course ( " +
               "courseId char(5), subjectId char(4) not null, " +
               "courseNumber integer, title varchar(50) not null, " +
               "numOfCredits integer, primary key (courseId))")

# insert course entries
cursor.execute("insert into Course (courseId, subjectId, " +
               "courseNumber, title, numOfCredits) " +
               "values ('11111', 'CS', '1030', 'Python Programming 1', 3)")
cursor.execute("insert into Course (courseId, subjectId, " +
               "courseNumber, title, numOfCredits) " +
               "values ('11112', 'CS', '2030', 'Python Programming 2', 3)")

# create the student table
cursor.execute("create table Student(studentId integer, name char(30), age integer, " +
               "gender char(1), major char(6), phone varchar(12), userId integer, " +
               "foreign key(userId) references Course(userId), primary key (studentId))")

# insert student entry
cursor.execute("insert into Student(studentId,name,age,gender,major,phone,userId) " +
               "values (700300001, 'Jacob Brenner', '22', 'M', 'CS', '555-555-5555', 1)")
cursor.execute("insert into Student(studentId,name,age,gender,major,phone,userId) " +
               "values (700300002, 'Jake Brenner', '21', 'M', 'CYBR', '555-555-5556', 2)")

# commits any pending changes to the database
conn.commit()
cursor.execute("select * from Course")
rows = cursor.fetchmany(2)  # return list consisting of tuples
for i in rows:
    print(i)
print()

# display students
cursor.execute("select * from Student")
rows = cursor.fetchone()
print(rows)
print()

# display user
cursor.execute("select * from User")
rows = cursor.fetchone()
print(rows)
print()

# update a new user
studentId = 700300003
name = input("Please enter the student name: ")
age = int(input("Please enter the student age: "))
gender = input("Gender: ")
major = input("Major: ")
phone = input("Phone Number: ")
userId = 3
cursor.execute("insert into Student(studentId, name, age, gender, major, phone, userId)" +
               f"values ('{studentId}', '{name}', '{age}', '{gender}', '{major}', '{phone}', '{userId}')")
conn.commit()
cursor.execute("select * from Student")
rows = cursor.fetchall()
for i in rows:
    print(i)
print()

# updating
cursor.execute('''update User set password = 'newpassword' where userId == 1;''')
cursor.execute('''update Student set major = 'CYBR' where userId == 1;''')


