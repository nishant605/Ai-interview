import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def connect_to_database():
    try:
        Connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "mysql_db"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", "1234"),
            database=os.getenv("DB_NAME", "ai")
        )
        print("Connected to the database successfully!")
        return Connection
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return None