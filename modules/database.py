import sqlite3
from datetime import datetime

DB_PATH = "database/talentscout.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Candidates Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS candidates (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        phone TEXT,
        experience TEXT,
        position TEXT,
        location TEXT,
        tech_stack TEXT,
        created_at TEXT
    )
    """)

    # Answers Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS answers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        candidate_id INTEGER,
        technology TEXT,
        question TEXT,
        answer TEXT
    )
    """)

    # Final Evaluation Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS evaluations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        candidate_id INTEGER,
        total_score INTEGER,
        percentage REAL,
        decision TEXT,
        report TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_candidate(data):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO candidates 
    (name, email, phone, experience, position, location, tech_stack, created_at)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["name"],
        data["email"],
        data["phone"],
        data["experience"],
        data["position"],
        data["location"],
        data["tech_stack"],
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    candidate_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return candidate_id


def insert_answer(candidate_id, technology, question, answer):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO answers (candidate_id, technology, question, answer)
    VALUES (?, ?, ?, ?)
    """, (candidate_id, technology, question, answer))

    conn.commit()
    conn.close()


def insert_evaluation(candidate_id, total_score, percentage, decision, report):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO evaluations 
    (candidate_id, total_score, percentage, decision, report)
    VALUES (?, ?, ?, ?, ?)
    """, (candidate_id, total_score, percentage, decision, report))

    conn.commit()
    conn.close()
