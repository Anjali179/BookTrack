
-- =====================================================
-- BOOKTRACK - LIBRARY MANAGEMENT SYSTEM
-- Database: MySQL
-- =====================================================


-- 1. DATABASE CREATION

CREATE DATABASE booktrack;
USE booktrack;


-- 2. TABLE CREATION

CREATE TABLE books (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    author VARCHAR(100),
    category VARCHAR(50),
    total_copies INT NOT NULL,
    available_copies INT NOT NULL
);


CREATE TABLE students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    department VARCHAR(50),
    email VARCHAR(100)
);


CREATE TABLE borrow_records (
    borrow_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT,
    book_id INT,
    borrow_date DATE,
    due_date DATE,
    return_date DATE,
    status VARCHAR(20) DEFAULT 'Borrowed',

    FOREIGN KEY (student_id)
        REFERENCES students(student_id),

    FOREIGN KEY (book_id)
        REFERENCES books(book_id)
);


-- 3. SAMPLE BOOK DATA

INSERT INTO books
(title, author, category, total_copies, available_copies)
VALUES
('Python Programming', 'John Smith', 'Programming', 5, 4),
('SQL Fundamentals', 'David Lee', 'Database', 4, 3),
('Data Science Basics', 'Anna Thomas', 'Data Science', 3, 3),
('Machine Learning', 'Chris Anderson', 'AI', 2, 2),
('Clean Code', 'Robert Martin', 'Programming', 3, 2);


-- 4. SAMPLE STUDENT DATA

INSERT INTO students
(name, department, email)
VALUES
('Arun', 'IT', 'arun@example.com'),
('Meera', 'CSE', 'meera@example.com'),
('Rahul', 'ECE', 'rahul@example.com'),
('Anu', 'IT', 'anu@example.com');


-- 5. SAMPLE BORROWING RECORDS

INSERT INTO borrow_records
(student_id, book_id, borrow_date, due_date, return_date, status)
VALUES
(1, 1, DATE_SUB(CURDATE(), INTERVAL 5 DAY),
 DATE_ADD(CURDATE(), INTERVAL 5 DAY), NULL, 'Borrowed'),

(2, 2, DATE_SUB(CURDATE(), INTERVAL 10 DAY),
 DATE_SUB(CURDATE(), INTERVAL 3 DAY), NULL, 'Borrowed'),

(3, 3, DATE_SUB(CURDATE(), INTERVAL 7 DAY),
 DATE_SUB(CURDATE(), INTERVAL 1 DAY), CURDATE(), 'Returned'),

(4, 5, DATE_SUB(CURDATE(), INTERVAL 4 DAY),
 DATE_ADD(CURDATE(), INTERVAL 6 DAY), NULL, 'Borrowed');


-- 6. DATABASE VERIFICATION

SELECT * FROM books;
SELECT * FROM students;
SELECT * FROM borrow_records;

DESC books;
DESC students;
DESC borrow_records;


-- 7. BORROWING RECORDS WITH STUDENT AND BOOK DETAILS

SELECT
    br.borrow_id,
    s.name AS student_name,
    b.title AS book_title,
    br.borrow_date,
    br.due_date,
    br.return_date,
    br.status
FROM borrow_records br
JOIN students s
    ON br.student_id = s.student_id
JOIN books b
    ON br.book_id = b.book_id;


-- 8. INVENTORY ANALYSIS

SELECT COUNT(*) AS total_book_titles
FROM books;


SELECT SUM(total_copies) AS total_copies
FROM books;


SELECT
    SUM(total_copies) AS total_copies,
    SUM(available_copies) AS available_copies,
    SUM(total_copies - available_copies) AS borrowed_copies
FROM books;


-- 9. MOST POPULAR BOOKS

SELECT
    b.title,
    COUNT(br.borrow_id) AS borrowing_count
FROM books b
JOIN borrow_records br
    ON b.book_id = br.book_id
GROUP BY b.book_id, b.title
ORDER BY borrowing_count DESC;


-- 10. STUDENT BORROWING ANALYSIS

SELECT
    s.name,
    COUNT(br.borrow_id) AS books_borrowed
FROM students s
JOIN borrow_records br
    ON s.student_id = br.student_id
GROUP BY s.student_id, s.name
ORDER BY books_borrowed DESC;


-- 11. CATEGORY-WISE BORROWING ANALYSIS

SELECT
    b.category,
    COUNT(br.borrow_id) AS total_borrowings
FROM books b
JOIN borrow_records br
    ON b.book_id = br.book_id
GROUP BY b.category
ORDER BY total_borrowings DESC;


-- 12. OVERDUE BOOKS

SELECT
    s.name,
    b.title,
    br.borrow_date,
    br.due_date
FROM borrow_records br
JOIN students s
    ON br.student_id = s.student_id
JOIN books b
    ON br.book_id = b.book_id
WHERE br.due_date < CURDATE()
AND br.status = 'Borrowed';


-- 13. BORROWING STATUS ANALYSIS

SELECT
    status,
    COUNT(*) AS total_records
FROM borrow_records
GROUP BY status;


-- 14. CATEGORY-WISE BOOK COUNT

SELECT
    category,
    COUNT(*) AS total_books
FROM books
GROUP BY category;
