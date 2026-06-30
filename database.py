import sqlite3
from datetime import date

class Database:

    def __init__(self, db_name="tasks.db"):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()
        self.create_table()

    def create_table(self):

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                project TEXT,
                priority TEXT DEFAULT 'Medium',
                status TEXT DEFAULT 'To DO',
                due_date TEXT,
                created_date TEXT        
            )
        ''')
        self.connection.commit()
        print("Database table ready.")

    def add_task(self, title, description="", project="", priority="Medium",
                 status="To Do", due_date=""):
        
        day_created = date.today().isoformat()

        self.cursor.execute('''
            INSERT INTO tasks (title, description, project, priority, status, due_date, created_date)
            VALUES (?,?,?,?,?,?,?)
        ''', (title, description, project, priority, status, due_date, day_created))

        self.connection.commit()
        return self.cursor.lastrowid
    
    def view_all_tasks(self):

        self.cursor.execute('SELECT * FROM tasks ORDER BY id')
        return self.cursor.fetchall()
    
    def get_task_by_id(self, task_id):

        self.cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
        return self.cursor.fetchone()
    
    def search_by_title(self, search_term):

        self.cursor.execute('''
            SELECT * FROM tasks
            WHERE title LIKE ?
            ORDER BY id
        ''', (f"%{search_term}%",))
        return self.cursor.fetchall()
    
    def search_by_status(self, status):
        
        self.cursor.execute('''
            SELECT * FROM tasks
            WHERE status = ?
            ORDER BY id
        ''', (status,))
        return self.cursor.fetchall()
    
    def search_by_project(self, project):
        
        self.cursor.execute('''
            SELECT * FROM tasks
            WHERE project = ?
            ORDER BY id
        ''', (project,))
        return self.cursor.fetchall()
    
    def update_task(self, task_id, **kwargs):

        allowed_fields = ['title', 'description', 'project', 'priority', 'status', 'due_date']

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
        self.cursor.execute(query, values)
        self.connection.commit()
        return True
    
    def delete_task(self, task_id):

        self.cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
        self.connection.commit()
        return self.cursor.rowcount > 0
    
    def get_statistics(self):
         
        self.cursor.execute('''
            SELECT status, COUNT(*) as count
            FROM tasks
            GROUP BY status
            ORDER BY count
        ''')
        return self.cursor.fetchall()
    
    def get_overdue(self):

        today = date.today().isoformat()

        self.cursor.execute('''
            SELECT * FROM tasks
            WHERE due_date < ? AND status != 'Done'
        ''', (today,))
        return self.cursor.fetchall()
    
    def close(self):
        self.connection.close()