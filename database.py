import sqlite3
import os
import hashlib

DB_PATH = "users.db"

def init_db():
    """
    Initialize the database with users table.
    Includes salt, failed_attempts, locked status.
    """
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            name TEXT PRIMARY KEY,
            fingerprint_path TEXT NOT NULL,
            salt BLOB NOT NULL,
            failed_attempts INTEGER DEFAULT 0,
            locked INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

def add_user(name, fp_path):
    """
    Add a new user with fingerprint path and generate a random salt.
    Raises ValueError if user exists or invalid input.
    """
    if not name or not fp_path:
        raise ValueError("Name and fingerprint path are required")
    if not os.path.isfile(fp_path):
        raise ValueError(f"Fingerprint file does not exist: {fp_path}")

    salt = os.urandom(16)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (name, fingerprint_path, salt) VALUES (?, ?, ?)", (name, fp_path, salt))
        conn.commit()
    except sqlite3.IntegrityError:
        raise ValueError(f"User {name} already exists")
    finally:
        conn.close()

def get_user(name):
    """
    Retrieve user data by name.
    Returns dict with user info or None if not found.
    """
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT name, fingerprint_path, salt, failed_attempts, locked FROM users WHERE name=?", (name,))
    row = c.fetchone()
    conn.close()
    if row:
        return {
            'name': row[0],
            'fingerprint_path': row[1],
            'salt': row[2],
            'failed_attempts': row[3],
            'locked': row[4]
        }
    return None

def increment_failed_attempts(name):
    """
    Increment failed attempts for user and lock if >= 3.
    """
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("UPDATE users SET failed_attempts = failed_attempts + 1 WHERE name=?", (name,))
    c.execute("UPDATE users SET locked = 1 WHERE name=? AND failed_attempts >= 3", (name,))
    conn.commit()
    conn.close()

def reset_failed_attempts(name):
    """
    Reset failed attempts on successful authentication.
    """
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("UPDATE users SET failed_attempts = 0 WHERE name=?", (name,))
    conn.commit()
    conn.close()