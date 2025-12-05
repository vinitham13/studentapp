from flask import Flask, render_template, request, redirect, session
import sqlite3
from database import create_db

create_db() 

app = Flask(__name__)
app.secret_key = "secret123"

def get_db():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db()
        user = conn.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password)).fetchone()
        conn.close()

        if user:
            session["logged_in"] = True
            return redirect("/students")
        else:
            return "Invalid username or password!"

    return render_template("login.html")


@app.route("/students", methods=["GET", "POST"])
def students():
    if "logged_in" not in session:
        return redirect("/")

    conn = get_db()

    if request.method == "POST":
        name = request.form["name"]
        dob = request.form["dob"]
        gender = request.form["gender"]

        conn.execute("INSERT INTO students (name, dob, gender) VALUES (?, ?, ?)", (name, dob, gender))
        conn.commit()

    rows = conn.execute("SELECT * FROM students").fetchall()
    conn.close()

    return render_template("student.html", students=rows)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
