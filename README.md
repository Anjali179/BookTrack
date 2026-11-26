# BookTrack – Library Management & Analytics System

## Project Overview

BookTrack is a Python and MySQL-based Library Management and Analytics System designed to manage books, students, and borrowing activities. It provides essential library operations along with data analysis and visualization features to help understand book inventory and borrowing patterns.

## Technologies Used

- Python
- MySQL
- MySQL Connector
- Pandas
- Matplotlib
- Streamlit

## Features

### 1. Book Management
- Add new books
- View available books
- Update book details
- Delete book records

### 2. Student Management
- Register students
- View student records

### 3. Borrowing Management
- Borrow books
- Return books
- Maintain borrowing and return records
- Track due dates

### 4. SQL Analytics
- Library inventory analysis
- Most borrowed books
- Overdue book identification

### 5. Data Analysis using Pandas
- Category-wise book analysis
- Borrowing status analysis
- Popular book analysis
- Student borrowing analysis

### 6. Data Visualization
- Book distribution by category
- Borrowing status distribution
- Most borrowed books

## Database Structure

The project uses three main tables:

- **books** – Stores book information and inventory details.
- **students** – Stores student information.
- **borrow_records** – Maintains book borrowing and return records.

## Project Structure

```text
BookTrack/
│
├── database/
│   └── booktrack.sql
│
├── database.py
├── validation.py
├── books.py
├── students.py
├── borrowing.py
├── analysis.py
├── pandas_analysis.py
├── visualization.py
├── main.py
├── app.py
├── style.css
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Execution

1. Clone or download the repository.

2. Install the required Python packages:

   ```bash
   pip install -r requirements.txt
   ```

3. Open MySQL Workbench and execute the SQL script:

   `database/booktrack.sql`

4. Create a local `.env` file using `.env.example` as a reference and configure your MySQL credentials.

5. Run the Streamlit application:

   ```bash
   streamlit run app.py
   ```

6. Alternatively, run the terminal application:

   ```bash
   python main.py
   ```

## Project Objective

To demonstrate the integration of Python programming, SQL database management, data manipulation, analytical queries, and data visualization in a practical library management application.