import sqlite3
from datetime import date

class Database:

    def __init__(self, db_name="tasks.db"):
        self.db_name = db_name
        self.create_tables()

    def get_connection(self):
        conn = sqlite3.connect(self.db_name)
        # Configure to return rows as dictionaries
        conn.row_factory = sqlite3.Row
        return conn

    def create_tables(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT,
                    project TEXT,
                    priority TEXT DEFAULT 'Medium',
                    status TEXT DEFAULT 'To Do',
                    due_date TEXT,
                    created_date TEXT        
                )
            ''')
            conn.commit()

    def add_task(self, title, description="", project="", priority="Medium",
                 status="To Do", due_date=""):
        
        day_created = date.today().isoformat()

        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO tasks (title, description, project, priority, status, due_date, created_date)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (title, description, project, priority, status, due_date, day_created))
            conn.commit()
            return cursor.lastrowid
    
    def view_all_tasks(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM tasks ORDER BY id')
            return [dict(row) for row in cursor.fetchall()]
    
    def get_task_by_id(self, task_id):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
    
    def search_by_title(self, search_term):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM tasks
                WHERE title LIKE ?
                ORDER BY id
            ''', (f"%{search_term}%",))
            return [dict(row) for row in cursor.fetchall()]
    
    def search_by_status(self, status):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM tasks
                WHERE status = ?
                ORDER BY id
            ''', (status,))
            return [dict(row) for row in cursor.fetchall()]
    
    def search_by_project(self, project):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM tasks
                WHERE project = ?
                ORDER BY id
            ''', (project,))
            return [dict(row) for row in cursor.fetchall()]
    
    def update_task(self, task_id, **kwargs):
        from models import Task
        allowed_fields = Task.get_allowed_update_fields()

        updates = []
        values = []

        for field, value in kwargs.items():
            if field in allowed_fields and value is not None:
                updates.append(f"{field} = ?")
                values.append(value)

        if not updates:
            return False

        values.append(task_id)
        query = f"UPDATE tasks SET {', '.join(updates)} WHERE id = ?"

        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, values)
            conn.commit()
            return cursor.rowcount > 0
    
    def delete_task(self, task_id):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    def get_statistics(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT status, COUNT(*) as count
                FROM tasks
                GROUP BY status
            ''')
            return [dict(row) for row in cursor.fetchall()]
    
    def get_overdue(self):
        today = date.today().isoformat()
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM tasks
                WHERE due_date < ? AND status != 'Done'
            ''', (today,))
            return [dict(row) for row in cursor.fetchall()]