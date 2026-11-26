import mysql.connector
import pandas as pd


def pandas_analysis(conn):

    # ==============================================
    # 1. BOOK DATA ANALYSIS
    # ==============================================

    books_query = "SELECT * FROM books"

    books_df = pd.read_sql(books_query, conn)

    print("\n========== BOOK DATA ==========")
    print(books_df)


    # ==============================================
    # 2. CATEGORY-WISE ANALYSIS
    # ==============================================

    category_analysis = books_df.groupby("category").agg(
        total_titles=("book_id", "count"),
        total_copies=("total_copies", "sum"),
        available_copies=("available_copies", "sum")
    )

    print("\n========== CATEGORY ANALYSIS ==========")
    print(category_analysis)


    # ==============================================
    # 3. BORROWING DATA ANALYSIS
    # ==============================================

    borrowing_query = """
    SELECT
        br.borrow_id,
        s.name AS student_name,
        b.title AS book_title,
        br.borrow_date,
        br.due_date,
        br.return_date,
        br.status
    FROM borrow_records br
    JOIN students s ON br.student_id = s.student_id
    JOIN books b ON br.book_id = b.book_id
    """

    borrowing_df = pd.read_sql(borrowing_query, conn)

    print("\n========== BORROWING DATA ==========")
    print(borrowing_df)


    # ==============================================
    # 4. BORROWING STATUS ANALYSIS
    # ==============================================

    status_analysis = borrowing_df["status"].value_counts()

    print("\n========== BORROWING STATUS ==========")
    print(status_analysis)


    # ==============================================
    # 5. MOST BORROWED BOOKS USING PANDAS
    # ==============================================

    popular_books = borrowing_df["book_title"].value_counts()

    print("\n========== MOST BORROWED BOOKS ==========")
    print(popular_books)


    # ==============================================
    # 6. STUDENT BORROWING ANALYSIS
    # ==============================================

    student_analysis = borrowing_df["student_name"].value_counts()

    print("\n========== STUDENT BORROWING ANALYSIS ==========")
    print(student_analysis)