
from flask import Flask

# Create Flask application
app = Flask(__name__)

# Home route
@app.route("/")
def home():
    return "Welcome to My First Flask Application!"

# About route
@app.route("/about")
def about():
    return "This is my Python Flask Project."

# Start the application
if __name__ == "__main__":
    app.run(debug=True)
