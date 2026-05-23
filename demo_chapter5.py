# CHAPTER 5 - Object Oriented Programming

class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def __str__(self):
        return f"Student: {self.name}, Age: {self.age}, Course: {self.course}"

    def greet(self):
        print(f"Hello! My name is {self.name} and I study {self.course}")

# Create student objects
student1 = Student("Ahmad", 20, "Software Engineering")
student2 = Student("Sara", 22, "Computer Science")

# Print students
print(student1)
print(student2)

# Call method
student1.greet()
student2.greet()

# Inheritance example
class MasterStudent(Student):
    def __init__(self, name, age, course, thesis):
        super().__init__(name, age, course)
        self.thesis = thesis

    def __str__(self):
        return f"Master Student: {self.name}, Thesis: {self.thesis}"

master1 = MasterStudent("Ali", 25, "Software Engineering", "AI in Healthcare")
print(master1)
master1.greet()