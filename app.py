
from flask import Flask

# Create Flask application
app = Flask(__name__)

# Homepage route
@app.route("/")
def home():
    return "<h1>Welcome to My Python Web Application!</h1><p>This is my first Flask application.</p>"

# About page route
@app.route("/about")
def about():
    return """
    <h1>About This Application</h1>
    <p>This application is built using Python and Flask.</p>
    <p>It is a beginner-level web development project.</p>
    """

# Run application on port 5000
# if __name__ == "__main__":
#     app.run(host="127.0.0.1", port=5000, debug=True)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)