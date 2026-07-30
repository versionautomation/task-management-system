class Task:
    # Class-level constants for status and priority options
    STATUS_OPTIONS = ['To Do', 'In Progress', 'Done']
    PRIORITY_OPTIONS = ['Low', 'Medium', 'High']

    def __init__(self, id=None, title="", description="", project="",
                 priority="Medium", status="To Do", due_date="", created_date=""):
        self.id = id
        self.title = title
        self.description = description
        self.project = project
        self.priority = priority
        self.status = status
        self.due_date = due_date
        self.created_date = created_date

    @classmethod
    def from_dict(cls, data):
        """Create Task instance from dictionary"""
        if not data:
            return None
        return cls(
            id=data.get('id'),
            title=data.get('title', ''),
            description=data.get('description', ''),
            project=data.get('project', ''),
            priority=data.get('priority', 'Medium'),
            status=data.get('status', 'To Do'),
            due_date=data.get('due_date', ''),
            created_date=data.get('created_date', '')
        )

    @classmethod
    def get_allowed_update_fields(cls):
        """Return list of fields that can be updated"""
        return ['title', 'description', 'project', 'priority', 'status', 'due_date']

    @classmethod
    def get_status_options(cls):
        """Return list of valid status options"""
        return cls.STATUS_OPTIONS

    @classmethod
    def get_priority_options(cls):
        """Return list of valid priority options"""
        return cls.PRIORITY_OPTIONS

    def to_dict(self):
        """Convert instance to dictionary"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'project': self.project,
            'priority': self.priority,
            'status': self.status,
            'due_date': self.due_date,
            'created_date': self.created_date
        }

    def display(self):
        print("\n" + "="*70 + "\n")
        print(f"ID: {self.id}")
        print(f"Title: {self.title}")
        print(f"Description: {self.description}")
        print(f"Project: {self.project}")
        print(f"Priority: {self.priority}")
        print(f"Status: {self.status}")
        print(f"Due-Date: {self.due_date or 'Not Specified'}")
        print(f"Date Created: {self.created_date}")
        print("\n" + "-"*70)

    def display_compact(self):
        print(f"{self.id:3} | {self.title:23} | {self.project:15} | {self.priority:15} | {self.status:10} | {self.due_date:15}")