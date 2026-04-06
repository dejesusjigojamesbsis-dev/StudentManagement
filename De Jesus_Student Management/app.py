from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector

app = Flask(__name__)
app.secret_key = "secret_key_for_flask"

# MySQL connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  # XAMPP default
    database="student_db"  # your database name
)

cursor = db.cursor(dictionary=True)

# Home page - list students
@app.route('/')
def index():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    return render_template("index.html", students=students)

# Add student
@app.route('/add', methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form['name']
        email = request.form['email']
        course = request.form['course']

        sql = "INSERT INTO students (name, email, course) VALUES (%s, %s, %s)"
        cursor.execute(sql, (name, email, course))
        db.commit()
        flash("Student added successfully!")
        return redirect(url_for('index'))
    return render_template("add.html")

# Edit student
@app.route('/edit/<int:id>', methods=["GET", "POST"])
def edit_student(id):
    cursor.execute("SELECT * FROM students WHERE id=%s", (id,))
    student = cursor.fetchone()

    if request.method == "POST":
        name = request.form['name']
        email = request.form['email']
        course = request.form['course']

        sql = "UPDATE students SET name=%s, email=%s, course=%s WHERE id=%s"
        cursor.execute(sql, (name, email, course, id))
        db.commit()
        flash("Student updated successfully!")
        return redirect(url_for('index'))
    return render_template("edit.html", student=student)

# Delete student
@app.route('/delete/<int:id>')
def delete_student(id):
    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    db.commit()
    flash("Student deleted successfully!")
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)