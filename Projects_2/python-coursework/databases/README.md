# Databases — SQLite3 and SQLAlchemy

Python database examples using raw SQLite3 queries and the SQLAlchemy ORM.

## Files

| File | Description |
|---|---|
| `CoursesSQLite3Demo.py` | Direct SQLite3 queries against `Courses.db` |
| `SQLAlchemyORMDemo.py` | SQLAlchemy ORM demo using `Student.db` |
| `Courses.db` | SQLite database for course data |
| `Student.db` | SQLite database for student data |

## Running

```bash
python CoursesSQLite3Demo.py
python SQLAlchemyORMDemo.py
```

## Requirements

- Python 3.x
- `sqlalchemy` — install with:
  ```bash
  pip install sqlalchemy
  ```
