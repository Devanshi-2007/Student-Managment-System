
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def connect_db():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        if connection.is_connected():
            print("Database connected successfully!")

        return connection

    except mysql.connector.Error as error:
        print("Database connection failed:", error)
        return None
