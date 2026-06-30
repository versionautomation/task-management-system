import os, sys
from database import Database
from task import Task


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
        input("\npress enter to continue...")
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
    if status_choice.isdigit() and 1 <= int(priority_choice) <= 3:
        status = Task.STATUS_OPTIONS[int(status_choice) - 1]
    else:
        status = "To Do"

    due_date = input("Due Date (YYYY-MM-DD):").strip()

    try:
        task_id = db.add_task(title, description, project, priority, status, due_date)
        print(f"\nTask added successfully.")
    except Exception as e:
        print(f"\nError adding task: {e}")

    input("\npress Enter to continue...")


def view_tasks(db):
    clear_screen()
    display_title("All Tasks")

    try:
        results = db.view_all_tasks()
        if not results:
            print("No tasks found, Nothing to display.")
            input("\npress enter to continue...")
            return
        
        print(f"{'ID':3} | {'Title':23} | {'Project':15} | {'Priority':15} | {'Status':10} | {'Due Date':15}")
        print("-"*96)
        for task in results:
            current = Task.from_tuple(task)
            current.display_compact()

        print("-"*96)

    except Exception as e:
        print(f"\nError displaying tasks: {e}")
    
    input("press enter to continue...")


def search_tasks_menu(db):
    clear_screen()
    display_title("Seach Task")

    print("Search by:\n")
    print("1. Title")
    print("2. Project")
    print("3. Status")

    try:
        choice = int(input("\nSelect to search: ").strip())

        if choice == 1:

            title = input("\nEnter title of task to search: ").strip()
            if not title:
                print("No title entered, operation cancelled.")
                input("\npress enter to continue...")
                return
            
            results = db.search_by_title(title)

            clear_screen()
            display_title(f"Records for {title}")

            if not results:
                print(f"\nNo records matching '{title}'")
                input("\npress enter to continue...")
                return
            else:
                print(f"\n{len(results)} total task(s)")
                for task in results:
                    current = Task.from_tuple(task)
                    current.display()

            input("\npress enter to continue...")
            return

        elif choice == 2:

            project = input("\nEnter project to search: ").strip()
            if not project:
                print("No project entered, operation cancelled.")
                input("\npress enter to continue...")
                return
            
            results = db.search_by_project(project)

            clear_screen()
            display_title(f"Records for {project}")

            if not results:
                print(f"\nNo records matching '{project}'")
                input("\npress enter to continue...")
                return
            else:
                print(f"\n{len(results)} total task(s)")
                for task in results:
                    current = Task.from_tuple(task)
                    current.display()

            input("\npress enter to continue...")
            return
        
        elif choice == 3:
            print("\nStatus Options\n")
            for i, status_option in enumerate(Task.STATUS_OPTIONS, 1):
                print(f" {i}. {status_option}")

            status_choice = input("\nSelect status to search: ").strip()
            if status_choice.isdigit() and 1 <= int(status_choice) <= 3:
                status = Task.STATUS_OPTIONS[int(status_choice) - 1]
                results_status = db.search_by_status(status)

                clear_screen()
                display_title(f"Tasks for '{status}'")

                if not results_status:
                    print(f"\nNo tasks matching '{status}'")
                    input("\npress enter to continue...")
                    return
                
                print(f"{len(results_status)} total task(s).")
                for task in results_status:
                    current = Task.from_tuple(task)
                    current.display()

    except ValueError:
        print("\nError, input must be an integer.")
    except Exception as e:
        print(f"\nError searching task: {e}")
    
    input("\npress enter to continue...")


def update_task_menu(db):
    clear_screen()
    display_title("Update Task")

    results = db.view_all_tasks()
    if not results:
        print("\nNothing to update, no tasks found!")
        input("\npress enter to continue...")
        return
    
    print(f"{'ID':3} | {'Title':23} | {'Project':15} | {'Priority':15} | {'Status':10} | {'Due Date':15}")
    for task_data in results:
        current_data = Task.from_tuple(task_data)
        current_data.display_compact()

    updates = {}

    try:
        task_id = int(input("\nEnter task ID to update: ").strip())
        
        current = Task.from_tuple(db.get_task_by_id(task_id))

        title = input(f"Title [{current.title}]: ").strip()
        if title:
            updates['title'] = title

        description = input(f"Description [{current.description}]: ").strip()
        if description:
            updates['description'] = description

        project = input(f"Project [{current.project}]: ").strip()
        if project:
            updates['project'] = project

        print("\nPriority Options:\n")
        for i, priority_option in enumerate(Task.PRIORITY_OPTIONS, 1):
            print(f" {i}. {priority_option}")

        priority_choice = input(f"\nPriority [1-3, current: '{current.priority}']: ").strip()
        if priority_choice.isdigit() and 1 <= int(priority_choice) <= 3:
            priority = Task.PRIORITY_OPTIONS[int(priority_choice) - 1]
            updates['priority'] = priority
    
        print("\nStatus Options:\n")
        for i, status_option in enumerate(Task.STATUS_OPTIONS, 1):
            print(f" {i}. {status_option}")

        status_choice = input(f"\nStatus [1-3, current: '{current.status}']: ").strip()
        if status_choice.isdigit() and 1 <= int(status_choice) <= 3:
            status = Task.STATUS_OPTIONS[int(status_choice) - 1]
            updates['status'] = status

        due_date = input(f"Due Date [{current.due_date}]: ").strip()
        if due_date:
            updates['due_date'] = due_date

        if not updates:
            print("\nNo changes made.")
            input("\npress enter to continue...")
            return
        else:
            db.update_task(task_id, **updates)
            print(f"\nTask {current.title} successfully updates.")
            input("\npress enter to continue...")
            return
    except ValueError:
        print("\nError: task ID must be a numerical value.")
    except Exception as e:
        print(f"\nError updating task: {e}")
    
    input("\npress enter to continue...")


def delete_task(db):
    clear_screen()
    display_title("Delete Task")

    results = db.view_all_tasks()
    if not results:
        print("\nNothing to delete, no tasks found!")
        input("\npress enter to continue...")
        return
    
    print(f"{'ID':3} | {'Title':23} | {'Project':15} | {'Priority':15} | {'Status':10} | {'Due Date':15}")
    for task_data in results:
        current_data = Task.from_tuple(task_data)
        current_data.display_compact()

    try:
        task_id = int(input("\nEnter task delete to update: ").strip())

        confirmation = input("\nWarning! This will permanently delete task from system.\nAre you sure ('y'or 'n'): ").strip().lower()
        
        if confirmation == "y":
            if db.delete_task(task_id):
                print(f"\nTask {task_id} deleted successfully.")
            else:
                print("\nID not found.")
        else:
            print("\nDeletion cancelled.")
        
    except ValueError:
        print("\nError, task ID must be an integer.")
    except Exception as e:
        print(f"\nError deleting task: {e}")

    input("\npress enter to continue")


def view_statistics_menu(db):
    clear_screen()
    display_title("Statistics")

    results = db.view_all_tasks()
    if not results:
        print("\nNo stats yet, tasks not registered.")
        input("\npress enter to continue...")
        return
    
    print(f"\n{len(results)} tasks found.\n")

    print("1. Get tasks by status")
    print("2. Get overdue tasks")

    try:
        choice = input("Select 1 or 2, (enter to return): ").strip()
        if not choice:
            return
        
        elif choice == "1":
            stats = db.get_statistics()
            if not stats:
                print("\nNo stats to display")
                input("\npress enter to continue...")
                return
            
            clear_screen()
            display_title("Tasks by Status:")

            print(f"{'Status':20} | {'Count'}")
            print("-"*30)
            for stats_data in stats:
                print(f"{stats_data[0]:20} | {stats_data[1]}")

        elif choice == "2":

            over_due = db.get_overdue()
            if not over_due:
                print("\nUp to date, No overdue tasks.")
                input("\npress enter to continue...")
                return
            
            clear_screen()
            display_title("Over-due Tasks")
            
            for over_due_task in over_due:
                task = Task.from_tuple(over_due_task)
                task.display_compact()

    except Exception as e:
        print(f"\nError displaying statistics: {e}")

    input("\npress enter to continue...")


def main():

    db = Database()

    while True:

        show_menu()

        action = input("Select option from menu: ").strip()
        if action == "0":
            db.close()
            print("Exiting system...")
            sys.exit(0)

        elif action == "1":
            add_task_menu(db)
        elif action == "2":
            view_tasks(db)
        elif action == "3":
            search_tasks_menu(db)
        elif action == "4":
            update_task_menu(db)
        elif action == "5":
            delete_task(db)
        elif action == "6":
            view_statistics_menu(db)
        else:
            print("\nInvalid input.")
            input("\npress enter to retry...")

if __name__ =="__main__":
    main()