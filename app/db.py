import sqlite3
from .config import DB

def get_db():
    return sqlite3.connect(DB, check_same_thread=False)