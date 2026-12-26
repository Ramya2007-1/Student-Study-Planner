
from datetime import date
from flask import Flask, render_template, request, redirect
from database import get_connection

app = Flask(__name__)


# Home page - Display, Search, Filter and Sort Tasks
@app.route('/')
def home():

    search = request.args.get('search', '')
    status = request.args.get('status', '')
    subject = request.args.get('subject', '')
    sort_order = request.args.get('sort', 'asc')

    conn = get_connection()
    cursor = conn.cursor()

    # Search Tasks
    query = "SELECT * FROM tasks WHERE subject LIKE ? AND task LIKE ?"
    values = ['%' + search + '%', '%' + search + '%']

    # Day 11 - Subject-wise Filter
    if subject != '':
        query += " AND subject = ?"
        values.append(subject)

    # Filter Tasks by Status
    if status != '':
        query += " AND status = ?"
        values.append(status)

    # Day 12 - Sort Tasks by Deadline
    if sort_order == 'desc':
        query += " ORDER BY deadline DESC"
    else:
        query += " ORDER BY deadline ASC"

    cursor.execute(query, values)
    tasks = cursor.fetchall()

    # Dashboard - Total Tasks
    cursor.execute("SELECT COUNT(*) FROM tasks")
    total_tasks = cursor.fetchone()[0]

    # Dashboard - Pending Tasks
    cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE status = 'Pending'"
    )
    pending_tasks = cursor.fetchone()[0]

    # Dashboard - Completed Tasks
    cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE status = 'Completed'"
    )
    completed_tasks = cursor.fetchone()[0]

    # Day 9 - Deadline Alerts
    task_alerts = {}

    today = date.today()

    for task in tasks:

        deadline = date.fromisoformat(task[3])

        if task[4] == 'Completed':
            alert = 'Completed'

        elif deadline < today:
            alert = 'Overdue'

        elif deadline == today:
            alert = 'Due Today'

        else:
            alert = 'Upcoming'

        task_alerts[task[0]] = alert

    conn.close()

    return render_template(
        "index.html",
        tasks=tasks,
        search=search,
        status=status,
        selected_subject=subject,
        sort_order=sort_order,
        total_tasks=total_tasks,
        pending_tasks=pending_tasks,
        completed_tasks=completed_tasks,
        task_alerts=task_alerts
    )


# Day 13 - Add Task with Validation
@app.route('/add', methods=['POST'])
def add_task():

    subject = request.form.get('subject', '').strip()
    task = request.form.get('task', '').strip()
    deadline = request.form.get('deadline', '').strip()

    # Validate Subject
    if subject == '':
        return "Error: Subject cannot be empty!", 400

    # Validate Task
    if task == '':
        return "Error: Study task cannot be empty!", 400

    # Validate Deadline
    if deadline == '':
        return "Error: Please select a deadline!", 400

    # Validate Date Format
    try:
        date.fromisoformat(deadline)
    except ValueError:
        return "Error: Invalid deadline format!", 400

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tasks (subject, task, deadline) VALUES (?, ?, ?)",
        (subject, task, deadline)
    )

    conn.commit()
    conn.close()

    return redirect('/')


# Complete a task
@app.route('/complete/<int:id>', methods=['POST'])
def complete_task(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET status = 'Completed' WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')


# Delete a task
@app.route('/delete/<int:id>', methods=['POST'])
def delete_task(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')


# Day 6 - Edit Task Page
@app.route('/edit/<int:id>')
def edit_task(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (id,)
    )

    task = cursor.fetchone()

    conn.close()

    if task is None:
        return "Task not found", 404

    return render_template("edit.html", task=task)


# Day 13 - Update Task with Validation
@app.route('/update/<int:id>', methods=['POST'])
def update_task(id):

    subject = request.form.get('subject', '').strip()
    task = request.form.get('task', '').strip()
    deadline = request.form.get('deadline', '').strip()

    # Validate Subject
    if subject == '':
        return "Error: Subject cannot be empty!", 400

    # Validate Task
    if task == '':
        return "Error: Study task cannot be empty!", 400

    # Validate Deadline
    if deadline == '':
        return "Error: Please select a deadline!", 400

    # Validate Date Format
    try:
        date.fromisoformat(deadline)
    except ValueError:
        return "Error: Invalid deadline format!", 400

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET subject = ?, task = ?, deadline = ? WHERE id = ?",
        (subject, task, deadline, id)
    )

    conn.commit()
    conn.close()

    return redirect('/')


# Run the Application
if __name__ == '__main__':
    app.run(debug=True)
