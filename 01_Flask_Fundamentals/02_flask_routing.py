
from flask import Flask

app = Flask(__name__)

# Home route
@app.route("/")
def home():
    return "Welcome to Home Page!"

# About route
@app.route("/about")
def about():
    return "Welcome to About Page!"

# Contact route
@app.route("/contact")
def contact():
    return "Welcome to Contact Page!"

# Dynamic URL
@app.route("/student/<int:student_id>")
def student(student_id):
    return f"Student ID: {student_id}"

if __name__ == "__main__":
    app.run(debug=True)
