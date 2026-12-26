
from database import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
    INSERT INTO tasks (subject, task, deadline)
    VALUES (?, ?, ?)
""", ("Python", "Practice Arrays", "2026-12-26"))

cursor.execute("""
    INSERT INTO tasks (subject, task, deadline)
    VALUES (?, ?, ?)
""", ("SQL", "Learn Joins", "2026-12-27"))

conn.commit()
conn.close()

print("Sample tasks inserted successfully!")
