# Student Records JSON Manager

A Python CLI application for managing student records using JSON file storage. This project demonstrates file I/O operations, data serialization, and input validation without requiring a database.

## Features

- **JSON-based Storage**: Student records persisted in JSON file format
- **CRUD Operations**: Create, read, update, and delete student records
- **Input Validation**: Regex-based validation for names, phone numbers, major, and student ID
- **Dynamic ID Generation**: Auto-incremented student IDs starting at 7000000
- **Data Integrity**: Atomic read/write operations for data safety

## Tech Stack

- **Language**: Python 3
- **Data Storage**: JSON files
- **Data Validation**: Regular expressions
- **File I/O**: Native Python file operations

## Getting Started

### Prerequisites

- Python 3.7+

### Running the Application

```bash
python studentManagement.py
```

## Input Format Requirements

- **Student ID**: Range 7000000-7009999 (automatic increment)
- **Name**: `First Last` format (capitalized, 2-10 characters each)
- **Phone**: `111-111-1111` format (XXX-XXX-XXXX)
- **Major**: 2-4 uppercase letters (e.g., CS, CYBR, ENGR)

## Project Structure

```
student-records-json/
├── studentManagement.py    # Main application and menu logic
├── methods.py             # Helper functions for CRUD operations
└── students.json          # Student records storage
```

## Data Format

Students are stored in `students.json` with structure:

```json
{
  "7000000": {
    "name": "John Doe",
    "phone": "123-456-7890",
    "major": "CS"
  }
}
```

## Menu Options

1. **Add a student**: Create a new student record with validation
2. **Remove a student**: Delete a student by ID
3. **Modify a student**: Update existing student information
4. **Query student information**: Search for students by ID
5. **Display all students**: View entire roster
6. **Exit**: Save and close the application

## Features

- **Automatic ID Generation**: Next available student ID calculated from existing records
- **Input Validation**: Regex patterns ensure data quality
- **File Persistence**: Changes immediately saved to JSON file
- **User-friendly Menu**: Clear prompts and error messages

