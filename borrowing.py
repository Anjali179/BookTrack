from validation import get_positive_integer
from datetime import date, timedelta


def borrow_book(conn):

    cursor = conn.cursor()

    student_id = get_positive_integer("Enter student ID: ")
    book_id = get_positive_integer("Enter book ID: ")

    # Check student
    cursor.execute(
        "SELECT * FROM students WHERE student_id = %s",
        (student_id,)
    )

    student = cursor.fetchone()

    if student is None:
        print("Student not found!")
        cursor.close()
        return

    # Check book availability
    cursor.execute(
        "SELECT available_copies FROM books WHERE book_id = %s",
        (book_id,)
    )

    book = cursor.fetchone()

    if book is None:
        print("Book not found!")
        cursor.close()
        return

    if book[0] <= 0:
        print("Book is currently unavailable!")
        cursor.close()
        return

    # Calculate borrowing and due dates
    borrow_date = date.today()
    due_date = borrow_date + timedelta(days=14)

    try:
        # Insert borrowing record
        query = """
        INSERT INTO borrow_records
        (student_id, book_id, borrow_date, due_date, status)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            student_id,
            book_id,
            borrow_date,
            due_date,
            "Borrowed"
        )

        cursor.execute(query, values)

        # Reduce available copies
        cursor.execute(
            """
            UPDATE books
            SET available_copies = available_copies - 1
            WHERE book_id = %s
            """,
            (book_id,)
        )

        conn.commit()

        print("Book borrowed successfully!")
        print("Borrow Date:", borrow_date)
        print("Due Date:", due_date)

    except Exception as e:
        conn.rollback()
        print("Error:", e)

    finally:
        cursor.close()



from datetime import date


def return_book(conn):

    cursor = conn.cursor()

    borrow_id = get_positive_integer("Enter borrowing ID: ")

    # Check borrowing record
    cursor.execute(
        """
        SELECT book_id, status
        FROM borrow_records
        WHERE borrow_id = %s
        """,
        (borrow_id,)
    )

    record = cursor.fetchone()

    if record is None:
        print("Borrowing record not found!")
        cursor.close()
        return

    book_id, status = record

    if status == "Returned":
        print("This book has already been returned!")
        cursor.close()
        return

    try:
        # Update return details
        cursor.execute(
            """
            UPDATE borrow_records
            SET return_date = %s,
                status = 'Returned'
            WHERE borrow_id = %s
            """,
            (date.today(), borrow_id)
        )

        # Increase available copies
        cursor.execute(
            """
            UPDATE books
            SET available_copies = available_copies + 1
            WHERE book_id = %s
            """,
            (book_id,)
        )

        conn.commit()

        print("Book returned successfully!")
        print("Return Date:", date.today())

    except Exception as e:
        conn.rollback()
        print("Error:", e)

    finally:
        cursor.close()