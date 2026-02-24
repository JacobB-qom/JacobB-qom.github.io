from sqlalchemy import *
from sqlalchemy.orm import sessionmaker, declarative_base

# create the base class
Base = declarative_base()

# create the engine object to create the db if it doesnt exist
# echo flag will give a real time activity log
engine = create_engine('sqlite:///Student.db', echo=True)


# create the student class with the super class of base
class Student(Base):
    # create the table Student
    __tablename__ = 'Student'
    # column within student tables
    id = Column(String(9), primary_key=True, unique=True)
    name = Column(String(32), nullable=False)
    age = Column(Integer)
    gender = Column(String(1))
    major = Column(String(32))
    phone = Column(String(32))


# create the user class with the super class of base
class User(Base):
    # create the table user
    __tablename__ = "User"
    # column within user table
    name = Column(String(32), primary_key=True, nullable=False)
    password = Column(String(512))


# create the score class with the super class of base
class Score(Base):
    # create the table score
    __tablename__ = "Score"
    id = Column(String(9), primary_key=True, unique=True)
    name = Column(String(32), nullable=False)
    CS1030 = Column(Integer)
    CS2030 = Column(Integer)
    CS4060 = Column(Integer)


Base.metadata.create_all(engine)

# create a session object to initiate query in the db
Session = sessionmaker(bind=engine)
session = Session()

s1 = Student(id=7001, name="jacob s", age=22, gender="M", major="CS", phone=8888888888)
session.add(s1)
session.commit()

session.add_all([Student(id=7002, name="jacob a", age=22, gender="F", major="CS", phone=8888888888),
                 Student(id=7003, name="jacob b", age=22, gender="F", major="SE", phone=8888888888),
                 Student(id=7004, name="jacob c", age=22, gender="F", major="DS", phone=8888888888),
                 Student(id=7005, name="jacob d", age=22, gender="F", major="CYBR", phone=8888888888)])
session.commit()

# select the name from the student
result = session.query(Student.name, Student.major)
print(f"Query 1: {result}")
for i in result:
    print(i.name, '|', i.major)
print()

# delete from student where the major is ds
result = session.query(Student).filter(Student.major == 'DS').delete(synchronize_session=False)
print(f"rows deleted: {result}")
session.commit()

# recount the students in the db
result = session.query(Student).count()
print("Number of students", result)
