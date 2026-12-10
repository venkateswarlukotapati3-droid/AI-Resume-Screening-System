
from db_config import get_db_connection

try:
    connection = get_db_connection()

    if connection.is_connected():
        print("Successfully connected to MySQL!")
        print("Database: ai_resume_db")

    connection.close()

except Exception as error:
    print("Database connection failed:")
    print(error)
