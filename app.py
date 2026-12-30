# Lab 5 - Student Directory (Flask)
from flask import Flask, render_template, request

app = Flask(__name__)


def make_welcome(first, last):
    return f"Welcome, {first} {last}!"


def make_school_email(student_id):
    return f"{student_id}@school.ac.th"


# Show a hello message
@app.route("/hello")
def hello():
    return "Hello, Flask!"


# Show about text
@app.route("/about")
def about():
    return "Student Directory, version 1"


# Show home page
@app.route("/")
def home():
    return render_template("home.html")


@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/students")
def students():
    return render_template("students.html")


@app.route("/profile")
def profile():
    return render_template("profile.html")


@app.route("/welcome", methods=["POST"])
def welcome():
    first = request.form.get("first_name")
    last = request.form.get("last_name")
    email = request.form.get("email")
    student_id = request.form.get("student_id")

    message = make_welcome(first, last)
    school_email = make_school_email(student_id)

    return render_template(
        "welcome.html",
        message=message,
        student_id=student_id,
        email=email,
        school_email=school_email,
    )


if __name__ == "__main__":
    app.run(debug=True)