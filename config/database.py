import sqlite3
from config.settings import DATABASE_NAME


def get_connection():
    return sqlite3.connect(f"database/{DATABASE_NAME}")