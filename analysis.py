def inventory_analysis(conn):

    cursor = conn.cursor()

    query = """
    SELECT
        SUM(total_copies),
        SUM(available_copies),
        SUM(total_copies - available_copies)
    FROM books
    """

    cursor.execute(query)

    result = cursor.fetchone()

    print("\n========== LIBRARY INVENTORY ==========")
    print("Total Copies:", result[0])
    print("Available Copies:", result[1])
    print("Borrowed Copies:", result[2])

    cursor.close()


def popular_books(conn):

    cursor = conn.cursor()

    query = """
    SELECT b.title, COUNT(br.borrow_id)
    FROM books b
    JOIN borrow_records br
        ON b.book_id = br.book_id
    GROUP BY b.book_id, b.title
    ORDER BY COUNT(br.borrow_id) DESC
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n========== MOST BORROWED BOOKS ==========")

    for row in results:
        print(row[0], ":", row[1], "borrowings")

    cursor.close()


def overdue_books(conn):

    cursor = conn.cursor()

    query = """
    SELECT s.name, b.title, br.due_date
    FROM borrow_records br
    JOIN students s
        ON br.student_id = s.student_id
    JOIN books b
        ON br.book_id = b.book_id
    WHERE br.due_date < CURDATE()
    AND br.status = 'Borrowed'
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n========== OVERDUE BOOKS ==========")

    if not results:
        print("No overdue books!")

    for row in results:
        print("Student:", row[0])
        print("Book:", row[1])
        print("Due Date:", row[2])
        print("-------------------------")

    cursor.close()


def inventory_analysis(conn):

    cursor = conn.cursor()

    query = """
    SELECT
        SUM(total_copies),
        SUM(available_copies),
        SUM(total_copies - available_copies)
    FROM books
    """

    cursor.execute(query)

    result = cursor.fetchone()

    print("\n========== LIBRARY INVENTORY ==========")
    print("Total Copies:", result[0])
    print("Available Copies:", result[1])
    print("Borrowed Copies:", result[2])

    cursor.close()


def popular_books(conn):

    cursor = conn.cursor()

    query = """
    SELECT b.title, COUNT(br.borrow_id)
    FROM books b
    JOIN borrow_records br
        ON b.book_id = br.book_id
    GROUP BY b.book_id, b.title
    ORDER BY COUNT(br.borrow_id) DESC
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n========== MOST BORROWED BOOKS ==========")

    for row in results:
        print(row[0], ":", row[1], "borrowings")

    cursor.close()


def overdue_books(conn):

    cursor = conn.cursor()

    query = """
    SELECT s.name, b.title, br.due_date
    FROM borrow_records br
    JOIN students s
        ON br.student_id = s.student_id
    JOIN books b
        ON br.book_id = b.book_id
    WHERE br.due_date < CURDATE()
    AND br.status = 'Borrowed'
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n========== OVERDUE BOOKS ==========")

    if not results:
        print("No overdue books!")

    for row in results:
        print("Student:", row[0])
        print("Book:", row[1])
        print("Due Date:", row[2])
        print("-------------------------")

    cursor.close()

