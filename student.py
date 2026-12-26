
from database import get_connection


def add_student(first_name, last_name, gender, dob, email,
                phone, address, dept_id, admission_date):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            INSERT INTO students (
                student_id, first_name, last_name, gender, dob,
                email, phone, address, dept_id, admission_date
            )
            VALUES (
                STUDENT_SEQ.NEXTVAL,
                :1, :2, :3,
                TO_DATE(:4, 'YYYY-MM-DD'),
                :5, :6, :7, :8,
                TO_DATE(:9, 'YYYY-MM-DD')
            )
        """

        cursor.execute(query, (
            first_name,
            last_name,
            gender,
            dob,
            email,
            phone,
            address,
            dept_id,
            admission_date
        ))

        connection.commit()
        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def get_students():

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT student_id, first_name, last_name, gender,
                   dob, email, phone, address, dept_id, admission_date
            FROM students
            ORDER BY student_id
        """)

        records = cursor.fetchall()
        return records

    finally:
        cursor.close()
        connection.close()

def delete_student(student_id):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "DELETE FROM enrollments WHERE student_id = :1",
            (student_id,)
        )

        cursor.execute(
            "DELETE FROM students WHERE student_id = :1",
            (student_id,)
        )

        connection.commit()
        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()
