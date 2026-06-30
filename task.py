class Task:

    STATUS_OPTIONS = [
        'To Do',
        'In Progress',
        'Done'
    ]

    PRIORITY_OPTIONS = [
        'Low',
        'Medium',
        'High'
    ]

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
    def from_tuple(cls, data):
        if not data:
            return None
        return cls(
            id=data[0],
            title=data[1],
            description=data[2],
            project=data[3],
            priority=data[4] if len(data) > 4 else 'Medium',
            status=data[5] if len(data) > 5 else 'To Do',
            due_date=data[6] if len(data) > 6 else "",
            created_date=data[7]
        )
    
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
        