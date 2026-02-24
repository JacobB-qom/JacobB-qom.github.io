# Bug Fixes

## app.py — Syntax Error and Incomplete Code

### What was there before
```python
if test_config = None:
    # load the instance config, if it exists, when not testing
    #

@app.route('/')
def hello_world():  # put application's code here
    return 'Hello World!'


if __name__ == '__main__':
    app.run()
else:

```

### Why it was broken
1. **Syntax error on line 13:** `if test_config = None:` uses `=` (assignment operator) instead of `is` (identity comparison). Python raises a `SyntaxError` on this line, preventing the entire file from being imported or run.
2. **Incomplete `if` block:** The body of the `if` block contained only a comment, leaving it with no executable statement — Python requires at least one statement in a block.
3. **Dangling `else:` at the bottom:** An `else:` clause appeared at module level after `if __name__ == '__main__':` with an empty body, which is also a `SyntaxError`.
4. **`create_app` function never returned:** The factory function had no `return app` statement, so calling it would return `None`.

### How it was fixed
- Changed `if test_config = None:` → `if test_config is None:` (correct Python identity comparison).
- Added `pass` as the body of the now-correct `if test_config is None:` block.
- Added `return app` to close the `create_app()` factory function.
- Removed the trailing `else:` with no body.

The module-level `app` and route are kept intact as they were, so the hello-world route still works when run directly with `python app.py`.
