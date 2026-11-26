from database import create_connection

from books import add_book, view_books, update_book, delete_book
from students import add_student, view_students
from borrowing import borrow_book, return_book

from analysis import inventory_analysis, popular_books, overdue_books
from pandas_analysis import pandas_analysis
from visualization import create_visualizations


# ==============================================
# MAIN MENU
# ==============================================

def main():

    conn = create_connection()

    if conn is None:
        print("Unable to connect to the database.")
        return

    try:

        while True:

            print("\n======================================")
            print(" BOOKTRACK - LIBRARY MANAGEMENT SYSTEM")
            print("======================================")

            print("1. Add Book")
            print("2. View Books")
            print("3. Update Book")
            print("4. Delete Book")

            print("5. Add Student")
            print("6. View Students")

            print("7. Borrow Book")
            print("8. Return Book")

            print("9. Inventory Analysis")
            print("10. Popular Books")
            print("11. Overdue Books")

            print("12. Pandas Analysis")
            print("13. Visualizations")

            print("0. Exit")

            choice = input("\nEnter your choice: ")


            # ==================================
            # BOOK MANAGEMENT
            # ==================================

            if choice == "1":
                add_book(conn)

            elif choice == "2":
                view_books(conn)

            elif choice == "3":
                update_book(conn)

            elif choice == "4":
                delete_book(conn)


            # ==================================
            # STUDENT MANAGEMENT
            # ==================================

            elif choice == "5":
                add_student(conn)

            elif choice == "6":
                view_students(conn)


            # ==================================
            # BORROWING MANAGEMENT
            # ==================================

            elif choice == "7":
                borrow_book(conn)

            elif choice == "8":
                return_book(conn)


            # ==================================
            # SQL ANALYSIS
            # ==================================

            elif choice == "9":
                inventory_analysis(conn)

            elif choice == "10":
                popular_books(conn)

            elif choice == "11":
                overdue_books(conn)


            # ==================================
            # PANDAS ANALYSIS
            # ==================================

            elif choice == "12":
                pandas_analysis(conn)


            # ==================================
            # VISUALIZATION
            # ==================================

            elif choice == "13":
                create_visualizations(conn)


            # ==================================
            # EXIT
            # ==================================

            elif choice == "0":
                print("Thank you for using BookTrack!")
                break

            else:
                print("Invalid choice! Please try again.")


    except KeyboardInterrupt:
        print("\nProgram interrupted.")

    finally:
        conn.close()
        print("Database connection closed.")


# ==============================================
# PROGRAM EXECUTION
# ==============================================

if __name__ == "__main__":
    main()