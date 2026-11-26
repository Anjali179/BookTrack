import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()


def create_connection():

    try:
        conn = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME", "booktrack")
        )

        if conn.is_connected():
            print("Connected to BookTrack successfully!")

        return conn

    except mysql.connector.Error as e:
        print("Database connection error:", e)
        return None