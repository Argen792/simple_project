# Student Management System

A simple Django-based application to manage student records. It allows you to view a list of students, add new students, edit existing student details, and delete students. The search feature enables filtering students by their names.

## Setup Instructions

Follow these steps to set up and run the project locally:

1. **Install dependencies**:
   Ensure you have Python installed. Then, install the required packages using pip:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run migrations**:
   Apply the database migrations to set up your local SQLite database:
   ```bash
   python manage.py migrate
   ```

3. **Start the development server**:
   Run the local web server:
   ```bash
   python manage.py runserver
   ```

The application will be accessible at `http://127.0.0.1:8000/`.