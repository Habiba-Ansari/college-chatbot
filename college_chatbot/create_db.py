import os
import sqlite3

# Delete old db if exists
if os.path.exists("chatbot.db"):
    os.remove("chatbot.db")

conn = sqlite3.connect('chatbot.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE faqs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT,
    answer TEXT
)
''')

# Sample data
cursor.execute("INSERT INTO faqs (question, answer) VALUES (?, ?)", 
               ("What are the admission dates?", "Admissions open from July 1st to August 15th."))
cursor.execute("INSERT INTO faqs (question, answer) VALUES (?, ?)", 
               ("Where is the admin office?", "The admin office is on the first floor near Room 101."))

conn.commit()
conn.close()

print("Database reset and sample questions added.")
