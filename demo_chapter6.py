# CHAPTER 6 - File Handling and Exception Handling

import os

# PART 1 - Write to a file
print("=== FILE HANDLING ===")

# Writing to a file
f = open("students.txt", "w")
f.write("Ahmad, 20, Software Engineering\n")
f.write("Sara, 22, Computer Science\n")
f.write("Ali, 25, Data Science\n")
f.close()
print("File created and written successfully!")

# Reading from a file
f = open("students.txt", "r")
print("\nReading file contents:")
for line in f:
    print(line.strip())
f.close()

# Appending to a file
f = open("students.txt", "a")
f.write("John, 21, Cybersecurity\n")
f.close()
print("\nNew student appended to file!")

# PART 2 - Exception Handling
print("\n=== EXCEPTION HANDLING ===")

# Example 1 - Division by zero
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error caught: Cannot divide by zero!")

# Example 2 - Wrong input type
try:
    age = int("twenty")
except ValueError:
    print("Error caught: Age must be a number!")

# Example 3 - File not found
try:
    f = open("missing_file.txt", "r")
except FileNotFoundError:
    print("Error caught: File does not exist!")

# Example 4 - Real world example
print("\n=== REAL WORLD EXAMPLE ===")
try:
    name = "Ahmad"
    age = int("20")
    course = "Software Engineering"
    print(f"Student saved: {name}, {age}, {course}")
except ValueError as e:
    print(f"Error saving student: {e}")
finally:
    print("Process completed!")

# PART 3 - OS Module
print("\n=== OS MODULE ===")
print("Current directory:", os.getcwd())
print("Files in directory:", os.listdir())