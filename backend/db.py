import mysql.connector
import os

db_config = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', 'root'),
    'database': os.getenv('DB_NAME', 'appdb')
}

def get_connection():
    """Return a new MySQL connection"""
    return mysql.connector.connect(**db_config)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS dates (
            id INT AUTO_INCREMENT PRIMARY KEY,
            date_value DATE NOT NULL
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

def insert_date(date_value):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO dates (date_value) VALUES (%s)", (date_value,))
    conn.commit()
    cursor.close()
    conn.close()

