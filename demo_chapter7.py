# CHAPTER 7 - SQLite Database

import sqlite3

print("=== SQLITE DATABASE ===")

# PART 1 - Connect to database
con = sqlite3.connect('students_demo.db')
cursorObj = con.cursor()
print("Connection established!")

# PART 2 - Create table
cursorObj.execute('''CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    course TEXT
)''')
con.commit()
print("Table created!")

# PART 3 - Clear table so we can run this demo multiple times
cursorObj.execute("DELETE FROM students")
con.commit()
print("Table cleared for fresh demo!")

# PART 4 - Insert single student
cursorObj.execute("INSERT INTO students VALUES(1, 'Ahmad', 20, 'Software Engineering')")
con.commit()
print("First student added!")

# PART 5 - Insert multiple students
data = [
    (2, "Sara", 22, "Computer Science"),
    (3, "Ali", 25, "Data Science"),
    (4, "John", 21, "Cybersecurity")
]
cursorObj.executemany("INSERT INTO students VALUES(?, ?, ?, ?)", data)
con.commit()
print("Multiple students added!")

# PART 6 - Select all students
print("\n=== ALL STUDENTS ===")
cursorObj.execute("SELECT * FROM students")
rows = cursorObj.fetchall()
for row in rows:
    print(row)

# PART 7 - Select with condition
print("\n=== STUDENTS OLDER THAN 21 ===")
cursorObj.execute("SELECT * FROM students WHERE age > 21")
rows = cursorObj.fetchall()
for row in rows:
    print(row)

# PART 8 - Count students
cursorObj.execute("SELECT COUNT(*) FROM students")
count = cursorObj.fetchone()
print(f"\nTotal students in database: {count[0]}")

# PART 9 - Delete a student
cursorObj.execute("DELETE FROM students WHERE id = 1")
con.commit()
print("\nStudent with id 1 deleted!")

# PART 10 - Show remaining students
print("\n=== REMAINING STUDENTS ===")
cursorObj.execute("SELECT * FROM students")
rows = cursorObj.fetchall()
for row in rows:
    print(row)

# PART 11 - Close connection
con.close()
print("\nDatabase connection closed!")