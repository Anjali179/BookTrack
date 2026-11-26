import pandas as pd
import matplotlib.pyplot as plt


def create_visualizations(conn):

    # ==============================================
    # 1. BOOK CATEGORY DISTRIBUTION
    # ==============================================

    books_query = "SELECT * FROM books"

    books_df = pd.read_sql(books_query, conn)

    category_counts = books_df.groupby("category")["book_id"].count()

    plt.figure(figsize=(8, 5))

    category_counts.plot(kind="bar")

    plt.title("Book Distribution by Category")
    plt.xlabel("Category")
    plt.ylabel("Number of Book Titles")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()


    # ==============================================
    # 2. BORROWING STATUS DISTRIBUTION
    # ==============================================

    borrowing_query = """
    SELECT status
    FROM borrow_records
    """

    borrowing_df = pd.read_sql(borrowing_query, conn)

    status_counts = borrowing_df["status"].value_counts()

    plt.figure(figsize=(6, 5))

    status_counts.plot(kind="pie", autopct="%1.1f%%")

    plt.title("Borrowing Status Distribution")
    plt.ylabel("")
    plt.tight_layout()

    plt.show()


    # ==============================================
    # 3. MOST BORROWED BOOKS
    # ==============================================

    popular_query = """
    SELECT b.title, COUNT(br.borrow_id) AS borrow_count
    FROM books b
    JOIN borrow_records br ON b.book_id = br.book_id
    GROUP BY b.book_id, b.title
    ORDER BY borrow_count DESC
    """

    popular_df = pd.read_sql(popular_query, conn)

    plt.figure(figsize=(9, 5))

    popular_df.set_index("title")["borrow_count"].plot(kind="bar")

    plt.title("Most Borrowed Books")
    plt.xlabel("Book Title")
    plt.ylabel("Number of Borrowings")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    plt.show()