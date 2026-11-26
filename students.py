from validation import get_nonempty_input, get_valid_email


def add_student(conn):

    cursor = conn.cursor()

    try:

        name = get_nonempty_input("Enter student name: ")
        department = get_nonempty_input("Enter department: ")
        email = get_valid_email()

        query = """
        INSERT INTO students (name, department, email)
        VALUES (%s, %s, %s)
        """

        values = (name, department, email)

        cursor.execute(query, values)
        conn.commit()

        print("Student added successfully!")

    except Exception as e:
        conn.rollback()
        print("Error adding student:", e)

    finally:
        cursor.close()

def view_students(conn):

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    print("\n========== STUDENT DETAILS ==========")

    print("{:<10} {:<20} {:<15} {:<25}".format(
        "ID", "Name", "Department", "Email"
    ))

    print("-" * 75)

    for student in students:
        print("{:<10} {:<20} {:<15} {:<25}".format(*student))

    cursor.close()