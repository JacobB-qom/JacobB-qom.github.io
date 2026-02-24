# Senior Project — Flask Application Factory (Work in Progress)

An early-stage Flask web application using the application factory pattern. This project was started following the [official Flask tutorial](https://flask.palletsprojects.com/en/stable/tutorial/).

## Files

| File | Description |
|---|---|
| `app.py` | Flask app with a `create_app()` factory function and a hello-world route |
| `flaskr/` | Intended application package directory |
| `FIXES.md` | Documents a syntax error that was corrected |

## Running

```bash
pip install flask
python app.py
```

Then open `http://127.0.0.1:5000` in your browser.

## Notes

- See `FIXES.md` for details on a syntax error that was fixed in `app.py`.
- The `create_app()` factory is scaffolded but not fully implemented — it is a starting point for a larger application.

## Requirements

- Python 3.x
- Flask (`pip install flask`)
