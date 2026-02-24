from flask import Flask, redirect, url_for, render_template

app = Flask(__name__)


# home page
@app.route('/')
def home():
    # return 'Hello this is the home page! <h1>HELLO<h1>'
    return render_template("index.html", content="Testing")


# passing an entry into the page
@app.route("/<name>")
def user(name):
    return f"Hello {name}"


# redirect to another page
@app.route("/admin")
def admin():
    # to home page
    # return redirect(url_for("home")
    
    # redirect to a function with parameters
    return redirect(url_for("user", name="Admin!"))


if __name__ == '__main__':
    app.run(debug=True)
