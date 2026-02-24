# Flask Intro — Flask Web App with Bootstrap

A Flask web application demonstrating URL routing, redirects, and Jinja2 templating with Bootstrap styling.

## Files

| File | Description |
|---|---|
| `app.py` | Flask application with routes for home, user, and admin pages |
| `templates/base.html` | Base Jinja2 template with Bootstrap layout |
| `templates/index.html` | Home page template |
| `templates/send_message.html` | Message sending page template |
| `static/` | Static assets (CSS, JS) |
| `package.json` | npm config for Bootstrap dependency |

## Routes

| Route | Description |
|---|---|
| `/` | Home page (renders `index.html`) |
| `/<name>` | Personalized greeting page |
| `/admin` | Redirects to the user route with name "Admin!" |

## Running

```bash
pip install flask
flask run
```

Then open `http://127.0.0.1:5000` in your browser.

## Requirements

- Python 3.x
- Flask (`pip install flask`)
