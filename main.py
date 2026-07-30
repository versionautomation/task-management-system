import os
import sys
from database import Database
from models import Task 

def clear_screen():
    os.system('cls')

def display_title(title):
    print("\n" + "-"*70)
    print(f" Version Automation - {title}")
    print("-"*70 + "\n")

def show_menu():
    clear_screen()
    display_title("Main Menu")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Search Tasks")
    print("4. Update Task")
    print("5. Delete Task")
    print("6. View Statistics")
    print("0. Exit")
    print("-"*70)

def add_task_menu(db):
    clear_screen()
    display_title("Add New Task")

    print("\nFill in task info (press Enter to skip optional fields):\n")

    title = input("Title (required): ").strip()
    if not title:
        print("[Error] Title is required")
        input("\nPress Enter to continue...")
        return
    
    description = input("Description: ").strip()
    project = input("Project (e.g., 'Website', 'Marketing', 'Personal'): ").strip()
    
    print("\nPriority Options:\n")
    for i, priority_option in enumerate(Task.PRIORITY_OPTIONS, 1):
        print(f" {i}. {priority_option}")

    priority_choice = input("\nSelect priority (1-3, Default is 2): ").strip()
    if priority_choice.isdigit() and 1 <= int(priority_choice) <= 3:
        priority = Task.PRIORITY_OPTIONS[int(priority_choice) - 1]
    else:
        priority = "Medium"

    print("\nStatus Options:\n")
    for i, status_option in enumerate(Task.STATUS_OPTIONS, 1):
        print(f" {i}. {status_option}")

    status_choice = input("\nSelect status (1-3, Default is 1): ").strip()
    if status_choice.isdigit() and 1 <= int(status_choice) <= 3:
        status = Task.STATUS_OPTIONS[int(status_choice) - 1]
    else:
        status = "To Do"

    due_date = input("Due Date (YYYY-MM-DD): ").strip()

    try:
        task_id = db.add_task(title, description, project, priority, status, due_date)
        print(f"\nTask added successfully (ID: {task_id})")
    except Exception as e:
        print(f"\nError adding task: {e}")

    input("\nPress Enter to continue...")

def view_tasks(db):
    clear_screen()
    display_title("All Tasks")

    try:
        results = db.view_all_tasks()
        if not results:
            print("No tasks found.")
            input("\nPress Enter to continue...")
            return
        
        print(f"{'ID':3} | {'Title':23} | {'Project':15} | {'Priority':15} | {'Status':10} | {'Due Date':15}")
        print("-"*96)
        for task_data in results:
            task = Task.from_dict(task_data)
            task.display_compact()
        print(f"\nTotal tasks: {len(results)}")
        print("-"*96)

    except Exception as e:
        print(f"\nError displaying tasks: {e}")
    
    input("\nPress Enter to continue...")

def search_tasks_menu(db):
    clear_screen()
    display_title("Search Task")

    print("Search by:\n")
    print("1. Title")
    print("2. Project")
    print("3. Status")

    try:
        choice = int(input("\nSelect to search: ").strip())

        if choice == 1:
            title = input("\nEnter title to search: ").strip()
            if not title:
                print("No title entered, operation cancelled.")
                input("\nPress Enter to continue...")
                return
            
            results = db.search_by_title(title)
            clear_screen()
            display_title(f"Records for '{title}'")

            if not results:
                print(f"\nNo records matching '{title}'")
            else:
                print(f"\n{len(results)} total task(s) found")
                print("-"*70)
                for task_data in results:
                    task = Task.from_dict(task_data)
                    task.display()

        elif choice == 2:
            project = input("\nEnter project to search: ").strip()
            if not project:
                print("No project entered, operation cancelled.")
                input("\nPress Enter to continue...")
                return
            
            results = db.search_by_project(project)
            clear_screen()
            display_title(f"Records for '{project}'")

            if not results:
                print(f"\nNo records matching '{project}'")
            else:
                print(f"\n{len(results)} total task(s) found")
                print("-"*70)
                for task_data in results:
                    task = Task.from_dict(task_data)
                    task.display()
        
        elif choice == 3:
            print("\nStatus Options\n")
            for i, status_option in enumerate(Task.STATUS_OPTIONS, 1):
                print(f" {i}. {status_option}")

            status_choice = input("\nSelect status to search: ").strip()
            if status_choice.isdigit() and 1 <= int(status_choice) <= 3:
                status = Task.STATUS_OPTIONS[int(status_choice) - 1]
                results = db.search_by_status(status)

                clear_screen()
                display_title(f"Tasks for '{status}'")

                if not results:
                    print(f"\nNo tasks with status '{status}'")
                else:
                    print(f"\n{len(results)} total task(s) found")
                    print("-"*70)
                    for task_data in results:
                        task = Task.from_dict(task_data)
                        task.display()
            else:
                print("\nInvalid status selection")

    except ValueError:
        print("\nError: Input must be a number")
    except Exception as e:
        print(f"\nError searching task: {e}")
    
    input("\nPress Enter to continue...")

def update_task_menu(db):
    clear_screen()
    display_title("Update Task")

    results = db.view_all_tasks()
    if not results:
        print("\nNo tasks to update!")
        input("\nPress Enter to continue...")
        return
    
    print(f"{'ID':3} | {'Title':23} | {'Project':15} | {'Priority':15} | {'Status':10} | {'Due Date':15}")
    print("-"*96)
    for task_data in results:
        task = Task.from_dict(task_data)
        task.display_compact()
    print("-"*96)

    try:
        task_id = int(input("\nEnter task ID to update: ").strip())
        current_data = db.get_task_by_id(task_id)
        if not current_data:
            print("\nError: Task not found")
            input("\nPress Enter to continue...")
            return
        
        current = Task.from_dict(current_data)
        updates = {}

        print("\nLeave field empty to keep current value:\n")

        title = input(f"Title [{current.title}]: ").strip()
        if title:
            updates['title'] = title

        description = input(f"Description [{current.description}]: ").strip()
        if description:
            updates['description'] = description

        project = input(f"Project [{current.project}]: ").strip()
        if project:
            updates['project'] = project

        print("\nPriority Options:")
        for i, priority_option in enumerate(Task.PRIORITY_OPTIONS, 1):
            print(f" {i}. {priority_option}")
        priority_choice = input(f"\nPriority (1-3, current: '{current.priority}'): ").strip()
        if priority_choice.isdigit() and 1 <= int(priority_choice) <= 3:
            updates['priority'] = Task.PRIORITY_OPTIONS[int(priority_choice) - 1]
    
        print("\nStatus Options:")
        for i, status_option in enumerate(Task.STATUS_OPTIONS, 1):
            print(f" {i}. {status_option}")
        status_choice = input(f"\nStatus (1-3, current: '{current.status}'): ").strip()
        if status_choice.isdigit() and 1 <= int(status_choice) <= 3:
            updates['status'] = Task.STATUS_OPTIONS[int(status_choice) - 1]

        due_date = input(f"Due Date [{current.due_date}]: ").strip()
        if due_date:
            updates['due_date'] = due_date

        if not updates:
            print("\nNo changes made.")
        else:
            db.update_task(task_id, **updates)
            print(f"\nTask updated successfully")
            
    except ValueError:
        print("\nError: Invalid ID")
    except Exception as e:
        print(f"\nError updating task: {e}")
    
    input("\nPress Enter to continue...")

def delete_task_menu(db):  # Renamed for consistency
    clear_screen()
    display_title("Delete Task")

    results = db.view_all_tasks()
    if not results:
        print("\nNo tasks to delete!")
        input("\nPress Enter to continue...")
        return
    
    print(f"{'ID':3} | {'Title':23} | {'Project':15} | {'Priority':15} | {'Status':10} | {'Due Date':15}")
    print("-"*96)
    for task_data in results:
        task = Task.from_dict(task_data)
        task.display_compact()
    print("-"*96)

    try:
        task_id = int(input("\nEnter task ID to delete: ").strip())

        confirmation = input("\nWarning! This will permanently delete the task.\nAre you sure? (y/n): ").strip().lower()
        
        if confirmation == "y":
            if db.delete_task(task_id):
                print(f"\nTask {task_id} deleted successfully.")
            else:
                print("\nTask not found.")
        else:
            print("\nDeletion cancelled.")
        
    except ValueError:
        print("\nError: Invalid ID")
    except Exception as e:
        print(f"\nError deleting task: {e}")

    input("\nPress Enter to continue...")

def view_statistics_menu(db):
    clear_screen()
    display_title("Statistics")

    results = db.view_all_tasks()
    if not results:
        print("\nNo tasks found to display statistics.")
        input("\nPress Enter to continue...")
        return
    
    print(f"\nTotal tasks: {len(results)}\n")

    print("1. Tasks by Status")
    print("2. Overdue Tasks")
    print("3. Back to Main Menu")

    try:
        choice = input("Select option (1-3): ").strip()
        if not choice or choice == "3":
            return
        
        elif choice == "1":
            stats = db.get_statistics()
            if not stats:
                print("\nNo statistics available")
            else:
                clear_screen()
                display_title("Tasks by Status")
                print(f"{'Status':20} | {'Count'}")
                print("-"*30)
                for stat in stats:
                    print(f"{stat['status']:20} | {stat['count']}")

        elif choice == "2":
            overdue = db.get_overdue()
            if not overdue:
                print("\nNo overdue tasks. Everything is up to date!")
            else:
                clear_screen()
                display_title("Overdue Tasks")
                print(f"\n{len(overdue)} overdue task(s):\n")
                for task_data in overdue:
                    task = Task.from_dict(task_data)
                    task.display_compact()

        else:
            print("\nInvalid choice")

    except Exception as e:
        print(f"\nError displaying statistics: {e}")

    input("\nPress Enter to continue...")

def main():
    db = Database()

    while True:
        show_menu()
        choice = input("Select option (0-6): ").strip()

        if choice == "0":
            print("\nExiting system...")
            sys.exit(0)

        elif choice == "1":
            add_task_menu(db)
        elif choice == "2":
            view_tasks(db)
        elif choice == "3":
            search_tasks_menu(db)
        elif choice == "4":
            update_task_menu(db)
        elif choice == "5":
            delete_task_menu(db)  # Updated function name
        elif choice == "6":
            view_statistics_menu(db)
        else:
            print("\nInvalid choice. Please try again.")
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()