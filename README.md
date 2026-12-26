
# Student Study Planner

## Project Overview

Student Study Planner is a simple web application
developed using Python and Flask.

It helps students organize their study tasks,
manage deadlines, track task completion,
and plan their studies efficiently.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS

## Features

- Add new study tasks
- Edit existing tasks
- Delete study tasks
- Mark tasks as completed
- Search tasks by subject or task name
- Filter tasks by status
- Organize tasks subject-wise
- Sort tasks by deadline
- Dashboard showing total, pending,
  and completed tasks
- Deadline alerts
- Input validation and error handling

## Project Structure



```text
StudentStudyPlanner/
│
├── app.py
├── database.py
├── seed.py
├── README.md
├── .gitignore
│
├── templates/
│   ├── index.html
│   └── edit.html
│
└── static/
    └── style.css
```

The SQLite database is created locally when the application runs and is excluded from GitHub.
## How to Run the Project

1. Install Python.
2. Install Flask.

   pip install flask

3. Open the project folder in VS Code.
4. Run the application.

   python app.py

5. Open your browser and visit:

   http://127.0.0.1:5000

## Project Purpose

This project was developed to practice
Python programming, Flask web development,
database operations, and basic frontend design.

## Future Improvements

- User login and registration
- Study progress reports
- Subject-wise analytics
- Reminder notifications
- Improved responsive design
