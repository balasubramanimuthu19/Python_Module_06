
from flask import Flask, request

app = Flask(__name__)

# GET method
@app.route("/", methods=["GET"])
def home():
    return """
        <h1>Welcome to Flask</h1>
        <p>This is a GET request.</p>
    """

# POST method
@app.route("/submit", methods=["GET", "POST"])
def submit():

    if request.method == "POST":
        name = request.form.get("name")

        return f"<h2>Hello, {name}! Your data was submitted.</h2>"

    return """
        <h2>Student Registration</h2>

        <form method="POST">
            <label>Enter Your Name:</label>
            <input type="text" name="name" required>

            <button type="submit">Submit</button>
        </form>
    """

if __name__ == "__main__":
    app.run(debug=True)
