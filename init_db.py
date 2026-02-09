import sqlite3
import os
from dotenv import load_dotenv

# Load ENV để lấy DB_PATH
load_dotenv()

DB = os.getenv("DB_PATH", "users.db")

conn = sqlite3.connect(DB)

conn.execute("""
CREATE TABLE IF NOT EXISTS users (
    chat_id INTEGER PRIMARY KEY,
    is_on INTEGER DEFAULT 0
)
""")

conn.commit()
conn.close()

print("✅ Database initialized:", DB)
