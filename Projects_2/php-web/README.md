# PHP Web Projects

A collection of PHP web development projects. Projects are designed to run under a local PHP/MySQL stack such as MAMP or XAMPP.

## Projects

| Directory | Description |
|---|---|
| `assignments/` | Introductory PHP syntax exercises — arithmetic, string concatenation, primes, hello world |
| `mamp-projects/` | Full MAMP-served project set covering CRUD, login/register/sessions, security demos (XSS, SQL injection), and course assignments 2–8 plus a midterm |

## Requirements

- PHP 7.4+
- MySQL (for database-backed pages)
- A local server stack: [MAMP](https://www.mamp.info/) (macOS/Windows) or XAMPP

## Running with MAMP

1. Copy the desired project folder into MAMP's `htdocs/` directory.
2. Start MAMP and ensure Apache and MySQL are running.
3. Open `http://localhost:8888/<project-folder>/` in your browser.

## Running `assignments/` (no database needed)

Place the `assignments/` folder inside `htdocs/` (or equivalent) and visit `http://localhost/assignments/` in your browser.
