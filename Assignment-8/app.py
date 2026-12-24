from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    email = request.form["email"]
    course = request.form["course"]

    return f"""
    <h1>Registration Successful!</h1>
    <p>Name: {name}</p>
    <p>Email: {email}</p>
    <p>Course: {course}</p>
    """

if __name__ == "__main__":
    app.run(debug=True)