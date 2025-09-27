import os
from dotenv import load_dotenv
import pyodbc
from lib.db_manager import select_all

load_dotenv(override=True)

conn_str = os.getenv("conn_str")

conn = pyodbc.connect(conn_str)
cursor = conn.cursor()

select_all(cursor)

cursor.close()
conn.close()
