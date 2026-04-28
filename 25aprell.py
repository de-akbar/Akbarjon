import sqlite3

conn = sqlite3.connect("info.db")
ishlatish = conn.cursor()

# conn.execute("""
#     CREATE TABLE students (
#         id INTEGER,
#         namee TEXT,
#         age INTEGER
#          ); 
# """)

conn.execute("INSERT INTO students (id, namee, age) VALUES (?, ?, ?)",(1, "Akbarjon", 15)) 
conn.commit()   

conn.execute("UPDATE students SET age = 21 WHERE id = 1")



conn.execute("DELETE FROM students WHERE id = 1")
conn.commit()