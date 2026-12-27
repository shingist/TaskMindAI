
import sqlite3
from datetime import datetime

# Database file name
DATABASE_NAME = "taskmind.db"


# 1. Establish database connection
def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection


# 2. Create database tables
def initialize_database():

    connection = get_connection()
    cursor = connection.cursor()

    # Notes table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            summary TEXT,
            created_at TEXT NOT NULL
        )
    """)

    # Tasks table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            note_id INTEGER,
            title TEXT NOT NULL,
            owner TEXT,
            due_date TEXT,
            priority TEXT DEFAULT 'Medium',
            status TEXT DEFAULT 'Pending',
            created_at TEXT NOT NULL,
            FOREIGN KEY (note_id) REFERENCES notes(id)
        )
    """)

    connection.commit()
    connection.close()


# 3. Save a new note
def save_note(content, summary=""):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO notes (content, summary, created_at)
        VALUES (?, ?, ?)
    """, (content, summary, datetime.now().isoformat(timespec="seconds")))

    note_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return note_id


# 4. Retrieve all notes
def get_notes():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM notes
        ORDER BY created_at DESC
    """)

    notes = cursor.fetchall()
    connection.close()

    return notes


# 5. Save a task
def save_task(note_id, title, owner="", due_date="", priority="Medium"):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO tasks
        (note_id, title, owner, due_date, priority, status, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        note_id,
        title,
        owner,
        due_date,
        priority,
        "Pending",
        datetime.now().isoformat(timespec="seconds")
    ))

    task_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return task_id


# 6. Retrieve all tasks
def get_tasks():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            tasks.*,
            notes.content AS original_note
        FROM tasks
        LEFT JOIN notes ON tasks.note_id = notes.id
        ORDER BY tasks.created_at DESC
    """)

    tasks = cursor.fetchall()
    connection.close()

    return tasks


# 7. Update task status
def update_task_status(task_id, new_status):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE tasks
        SET status = ?
        WHERE id = ?
    """, (new_status, task_id))

    connection.commit()
    connection.close()


# --------------------------------
# UPDATE TASK DETAILS
# --------------------------------

def update_task_details(
    task_id,
    title,
    owner,
    due_date,
    priority
):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE tasks
        SET title = ?,
            owner = ?,
            due_date = ?,
            priority = ?
        WHERE id = ?
    """, (
        title,
        owner,
        due_date,
        priority,
        task_id
    ))

    connection.commit()
    connection.close()


# --------------------------------
# DELETE TASK
# --------------------------------

def delete_task(task_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM tasks
        WHERE id = ?
    """, (task_id,))

    connection.commit()
    connection.close()

# --------------------------------
# DELETE NOTE
# --------------------------------

def delete_note(note_id):

    connection = get_connection()
    cursor = connection.cursor()

    # Keep tasks, but disconnect them from the deleted note
    cursor.execute("""
        UPDATE tasks
        SET note_id = NULL
        WHERE note_id = ?
    """, (note_id,))

    # Delete the note
    cursor.execute("""
        DELETE FROM notes
        WHERE id = ?
    """, (note_id,))

    connection.commit()
    connection.close()


# 8. Initialise the database
initialize_database()
