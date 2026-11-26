from validation import get_positive_integer, get_nonempty_input


def add_book(conn):

    cursor = conn.cursor()

    try:

        title = get_nonempty_input("Enter book title: ")
        author = get_nonempty_input("Enter author name: ")
        category = get_nonempty_input("Enter category: ")

        total_copies = get_positive_integer(
            "Enter total copies: "
        )

        query = """
        INSERT INTO books
        (title, author, category, total_copies, available_copies)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            title,
            author,
            category,
            total_copies,
            total_copies
        )

        cursor.execute(query, values)
        conn.commit()

        print("Book added successfully!")

    except Exception as e:
        conn.rollback()
        print("Error adding book:", e)

    finally:
        cursor.close()



# 2
def view_books(conn):

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")

    books = cursor.fetchall()

    print("\n========== BOOK LIST ==========")

    print("{:<5} {:<25} {:<20} {:<15} {:<10} {:<10}".format(
        "ID", "Title", "Author", "Category", "Total", "Available"
    ))

    print("-" * 90)

    for book in books:
        print("{:<5} {:<25} {:<20} {:<15} {:<10} {:<10}".format(*book))

    cursor.close()


# 3
def update_book(conn):

    cursor = conn.cursor()

    book_id = int(input("Enter book ID to update: "))

    title = input("Enter new book title: ")
    author = input("Enter new author name: ")
    category = input("Enter new category: ")

    query = """
    UPDATE books
    SET title = %s,
        author = %s,
        category = %s
    WHERE book_id = %s
    """

    values = (title, author, category, book_id)

    cursor.execute(query, values)

    conn.commit()

    if cursor.rowcount > 0:
        print("Book updated successfully!")
    else:
        print("Book ID not found.")

    cursor.close()

# 4

def delete_book(conn):

    cursor = conn.cursor()

    book_id = int(input("Enter book ID to delete: "))

    query = "DELETE FROM books WHERE book_id = %s"

    cursor.execute(query, (book_id,))

    conn.commit()

    if cursor.rowcount > 0:
        print("Book deleted successfully!")
    else:
        print("Book ID not found.")

    cursor.close()