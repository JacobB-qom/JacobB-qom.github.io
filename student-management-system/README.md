# Student Management System

A comprehensive Python CLI application for managing student records, authentication, and grade tracking. This project demonstrates ORM usage, data validation, and secure authentication practices.

## Features

- **User Authentication**: Secure login and registration with MD5 password hashing
- **Student Records**: Full CRUD operations for student profiles
- **Grade Management**: Track and manage student grades across multiple courses
- **Input Validation**: Regex-based validation for usernames, passwords, names, phone numbers, and majors
- **Course Tracking**: Grade management for CS1030, CS2030, and CS4060 courses
- **Persistent Storage**: SQLite database with SQLAlchemy ORM

## Tech Stack

- **Language**: Python 3
- **Database**: SQLite with SQLAlchemy ORM
- **Authentication**: MD5 password hashing
- **Data Validation**: Regular expressions

## Getting Started

### Prerequisites

- Python 3.7+
- pip

### Installation

```bash
pip install sqlalchemy
```

### Running the Application

```bash
python studentManagement.py
```

## Input Format Requirements

The application enforces strict input validation:

- **Username**: Format like `LastFirst111` (3+ letter surname, 3+ letters first name, 3 digits)
- **Password**: `!@#$%^&*` + digit + lowercase + uppercase (6-12 characters)
- **Name**: `First Last` (capitalized, 2-10 characters each)
- **Phone**: `111-111-1111` format
- **Major**: 2-4 uppercase letters (e.g., CS, CYBR)

## Project Structure

```
student-management-system/
├── studentManagement.py    # Main application and database models
├── menus.py               # Menu display logic
└── students.db            # SQLite database (auto-created)
```

## Database Schema

- **User**: Stores login credentials with hashed passwords
- **Student**: Contains student ID, name, age, gender, major, phone
- **Score**: Tracks grades for individual students across courses

## Features

1. **Register/Login**: Authenticate with username and password
2. **Add Student**: Create new student records with validation
3. **Remove Student**: Delete student records from database
4. **Modify Student**: Update student information
5. **Query Student**: Search for students by ID or name
6. **Display All**: View complete student roster with grades

