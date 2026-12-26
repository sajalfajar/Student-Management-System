
from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_connection

app = Flask(__name__)
app.secret_key = "student_management_secret"


# DASHBOARD
@app.route("/")
def dashboard():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    cursor.execute("""
        SELECT student_id, first_name, last_name, email, dept_id
        FROM (
            SELECT student_id, first_name, last_name, email, dept_id
            FROM students
            ORDER BY student_id DESC
        )
        WHERE ROWNUM <= 5
    """)

    recent_students = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "dashboard.html",
        total_students=total_students,
        recent_students=recent_students
    )


# VIEW ALL STUDENTS
@app.route("/students")
def view_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT student_id, first_name, last_name, gender,
               dob, email, phone, address, dept_id, admission_date
        FROM students
        ORDER BY student_id
    """)

    students = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("view_students.html", students=students)


# ADD STUDENT
@app.route("/add", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        gender = request.form["gender"]
        dob = request.form["dob"]
        email = request.form["email"]
        phone = request.form["phone"]
        address = request.form["address"]
        dept_id = request.form["dept_id"]
        admission_date = request.form["admission_date"]

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO students
            (first_name, last_name, gender, dob, email, phone,
             address, dept_id, admission_date)
            VALUES
            (:1, :2, :3, TO_DATE(:4, 'YYYY-MM-DD'), :5, :6,
             :7, :8, TO_DATE(:9, 'YYYY-MM-DD'))
        """, (
            first_name, last_name, gender, dob, email, phone,
            address, dept_id, admission_date
        ))

        conn.commit()

        cursor.close()
        conn.close()

        flash("Student added successfully!")

        return redirect(url_for("view_students"))

    return render_template("add_student.html")


# SEARCH STUDENT
@app.route("/search", methods=["GET", "POST"])
def search_student():

    students = []

    if request.method == "POST":

        student_id = request.form["student_id"]

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT student_id, first_name, last_name, gender,
                   dob, email, phone, address, dept_id, admission_date
            FROM students
            WHERE student_id = :1
        """, (student_id,))

        students = cursor.fetchall()

        cursor.close()
        conn.close()

    return render_template("view_students.html", students=students)


# UPDATE STUDENT
@app.route("/update/<int:student_id>", methods=["GET", "POST"])
def update_student(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    if request.method == "POST":

        data = (
            request.form["first_name"],
            request.form["last_name"],
            request.form["gender"],
            request.form["dob"],
            request.form["email"],
            request.form["phone"],
            request.form["address"],
            request.form["dept_id"],
            request.form["admission_date"],
            student_id
        )

        cursor.execute("""
            UPDATE students
            SET first_name = :1,
                last_name = :2,
                gender = :3,
                dob = TO_DATE(:4, 'YYYY-MM-DD'),
                email = :5,
                phone = :6,
                address = :7,
                dept_id = :8,
                admission_date = TO_DATE(:9, 'YYYY-MM-DD')
            WHERE student_id = :10
        """, data)

        conn.commit()

        cursor.close()
        conn.close()

        flash("Student updated successfully!")

        return redirect(url_for("view_students"))

    cursor.execute("""
        SELECT student_id, first_name, last_name, gender,
               TO_CHAR(dob, 'YYYY-MM-DD'),
               email, phone, address, dept_id,
               TO_CHAR(admission_date, 'YYYY-MM-DD')
        FROM students
        WHERE student_id = :1
    """, (student_id,))

    student = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template("update_student.html", student=student)


# DELETE STUDENT
@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM enrollments WHERE student_id = :1",
        (student_id,)
    )

    cursor.execute(
        "DELETE FROM students WHERE student_id = :1",
        (student_id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    flash("Student deleted successfully!")

    return redirect(url_for("view_students"))


if __name__ == "__main__":
    app.run(debug=True)
