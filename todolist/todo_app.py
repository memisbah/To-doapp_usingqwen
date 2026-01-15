#!/usr/bin/env python3
"""
Enhanced CLI To-Do Application with Search, Filter & Sort Features
This program implements a to-do list application with the following features:
- Add tasks with description, status, priority, tags, and due date
- View all tasks
- Search tasks by keyword in description
- Filter tasks by status, priority, or tags
- Sort tasks by due date, priority, or alphabetically
- Mark tasks as completed
- Delete tasks
- Exit the application
Tasks are stored in memory using a Python list of dictionaries.
"""

from datetime import datetime


def display_menu():
    """Display the main menu options in the requested order."""
    print("\n=== ENHANCED TO-DO LIST MENU ===")
    print("1. Add task")
    print("2. View tasks")
    print("3. Search tasks")
    print("4. Filter tasks")
    print("5. Sort tasks")
    print("6. Mark task as completed")
    print("7. Delete task")
    print("8. Exit")
    print("================================")


def get_priority_input():
    """Get priority input from user with validation."""
    while True:
        print("\nPriority levels:")
        print("1. High")
        print("2. Medium")
        print("3. Low")
        priority_choice = input("Select priority (1-3): ").strip()
        
        if priority_choice == "1":
            return "high"
        elif priority_choice == "2":
            return "medium"
        elif priority_choice == "3":
            return "low"
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


def get_tags_input():
    """Get tags input from user."""
    print("\nAvailable tags: Work, Home, Personal")
    print("Enter tags separated by commas (e.g., Work,Personal) or press Enter for none:")
    tags_input = input().strip()
    
    if not tags_input:
        return []  # Return empty list if no tags entered
    
    # Split tags by comma, strip whitespace, and convert to lowercase for consistency
    tags = [tag.strip().capitalize() for tag in tags_input.split(",")]
    
    # Validate tags to ensure they match allowed values
    valid_tags = ["Work", "Home", "Personal"]
    validated_tags = []
    
    for tag in tags:
        if tag in valid_tags:
            validated_tags.append(tag)
        else:
            print(f"Warning: '{tag}' is not a recognized tag. Skipping...")
    
    return validated_tags


def get_due_date_input():
    """Get due date input from user."""
    print("\nEnter due date (YYYY-MM-DD) or press Enter for no due date:")
    due_date_input = input().strip()
    
    if not due_date_input:
        return None  # Return None if no due date entered
    
    try:
        # Try to parse the date to validate it
        due_date = datetime.strptime(due_date_input, "%Y-%m-%d")
        return due_date.strftime("%Y-%m-%d")  # Return in consistent format
    except ValueError:
        print("Invalid date format. Using no due date.")
        return None


def add_task(tasks):
    """
    Add a new task to the list with description, status, priority, tags, and due date.
    
    Args:
        tasks (list): The list of tasks to append to
    """
    # Get task description input from user
    description = input("Enter a new task description: ").strip()
    
    # Check if description is not empty
    if description:
        # Get priority input
        priority = get_priority_input()
        
        # Get tags input
        tags = get_tags_input()
        
        # Get due date input
        due_date = get_due_date_input()
        
        # Create a task dictionary with description, status, priority, tags, and due date
        task = {
            "description": description,
            "status": "incomplete",  # Status is 'incomplete' by default
            "priority": priority,
            "tags": tags,
            "due_date": due_date
        }
        
        # Add the task dictionary to the list
        tasks.append(task)
        due_date_display = due_date if due_date else "No due date"
        print(f"Task '{description}' added successfully with priority: {priority}, tags: {tags if tags else 'None'}, due date: {due_date_display}!")
    else:
        print("Task description cannot be empty!")


def display_tasks(tasks_list, title="YOUR TASKS"):
    """
    Display a list of tasks with their descriptions, statuses, priorities, tags, and due dates.
    
    Args:
        tasks_list (list): The list of tasks to display
        title (str): The title to display above the tasks
    """
    # Check if there are any tasks
    if not tasks_list:
        print("No tasks found.")
    else:
        print(f"\n=== {title} ===")
        # Loop through tasks with index starting from 1
        for index, task in enumerate(tasks_list, start=1):
            tags_str = ", ".join(task['tags']) if task['tags'] else "None"
            due_date_str = task['due_date'] if task['due_date'] else "No due date"
            print(f"{index}. [{task['status'].upper()}] {task['description']}")
            print(f"    Priority: {task['priority'].capitalize()}, Tags: {tags_str}, Due: {due_date_str}")
        print("==================")


def view_tasks(tasks):
    """
    Display all tasks in the list with their descriptions, statuses, priorities, tags, and due dates.
    
    Args:
        tasks (list): The list of tasks to display
    """
    display_tasks(tasks)


def search_tasks(tasks):
    """
    Search tasks by keyword in description.
    
    Args:
        tasks (list): The list of tasks to search in
    """
    if not tasks:
        print("No tasks available to search.")
        return
    
    keyword = input("Enter keyword to search in task descriptions: ").strip().lower()
    
    if not keyword:
        print("Keyword cannot be empty!")
        return
    
    # Find tasks that contain the keyword in their description
    matching_tasks = [
        task for task in tasks 
        if keyword in task['description'].lower()
    ]
    
    display_tasks(matching_tasks, f"TASKS CONTAINING '{keyword.upper()}'")


def filter_tasks(tasks):
    """
    Filter tasks by status, priority, or tags.
    
    Args:
        tasks (list): The list of tasks to filter
    """
    if not tasks:
        print("No tasks available to filter.")
        return
    
    print("\nFilter options:")
    print("1. By status")
    print("2. By priority")
    print("3. By tags")
    
    filter_choice = input("Select filter type (1-3): ").strip()
    
    filtered_tasks = []
    
    if filter_choice == "1":
        # Filter by status
        print("\nStatus options:")
        print("1. Completed")
        print("2. Incomplete")
        status_choice = input("Select status (1-2): ").strip()
        
        if status_choice == "1":
            filtered_tasks = [task for task in tasks if task['status'] == 'complete']
        elif status_choice == "2":
            filtered_tasks = [task for task in tasks if task['status'] == 'incomplete']
        else:
            print("Invalid status choice.")
            return
            
    elif filter_choice == "2":
        # Filter by priority
        print("\nPriority options:")
        print("1. High")
        print("2. Medium")
        print("3. Low")
        priority_choice = input("Select priority (1-3): ").strip()
        
        if priority_choice == "1":
            filtered_tasks = [task for task in tasks if task['priority'] == 'high']
        elif priority_choice == "2":
            filtered_tasks = [task for task in tasks if task['priority'] == 'medium']
        elif priority_choice == "3":
            filtered_tasks = [task for task in tasks if task['priority'] == 'low']
        else:
            print("Invalid priority choice.")
            return
            
    elif filter_choice == "3":
        # Filter by tags
        print("\nAvailable tags: Work, Home, Personal")
        tag_to_filter = input("Enter tag to filter by: ").strip().capitalize()
        
        if tag_to_filter in ["Work", "Home", "Personal"]:
            filtered_tasks = [task for task in tasks if tag_to_filter in task['tags']]
        else:
            print("Invalid tag. Available tags are: Work, Home, Personal")
            return
    else:
        print("Invalid filter choice.")
        return
    
    # Display the filtered tasks
    if filter_choice == "1":
        status_text = "Completed" if status_choice == "1" else "Incomplete"
        display_tasks(filtered_tasks, f"TASKS WITH STATUS: {status_text.upper()}")
    elif filter_choice == "2":
        priority_text = ["High", "Medium", "Low"][int(priority_choice)-1]
        display_tasks(filtered_tasks, f"TASKS WITH PRIORITY: {priority_text.upper()}")
    elif filter_choice == "3":
        display_tasks(filtered_tasks, f"TASKS WITH TAG: {tag_to_filter.upper()}")


def sort_tasks(tasks):
    """
    Sort tasks by due date, priority, or alphabetically by description.
    
    Args:
        tasks (list): The list of tasks to sort
    """
    if not tasks:
        print("No tasks available to sort.")
        return
    
    print("\nSort options:")
    print("1. By due date (earliest first)")
    print("2. By priority (High > Medium > Low)")
    print("3. Alphabetically by description")
    
    sort_choice = input("Select sort option (1-3): ").strip()
    
    if sort_choice == "1":
        # Sort by due date (earliest first)
        # Tasks without due dates will appear at the end
        def sort_by_due_date(task):
            if task['due_date'] is None:
                # Use a far future date to put tasks without due dates at the end
                return datetime.max
            else:
                return datetime.strptime(task['due_date'], "%Y-%m-%d")
        
        sorted_tasks = sorted(tasks, key=sort_by_due_date)
        display_tasks(sorted_tasks, "TASKS SORTED BY DUE DATE")
        
    elif sort_choice == "2":
        # Sort by priority (High > Medium > Low)
        priority_order = {"high": 1, "medium": 2, "low": 3}
        sorted_tasks = sorted(tasks, key=lambda task: priority_order[task['priority']])
        display_tasks(sorted_tasks, "TASKS SORTED BY PRIORITY")
        
    elif sort_choice == "3":
        # Sort alphabetically by description
        sorted_tasks = sorted(tasks, key=lambda task: task['description'].lower())
        display_tasks(sorted_tasks, "TASKS SORTED ALPHABETICALLY")
        
    else:
        print("Invalid sort choice.")


def mark_task_completed(tasks):
    """
    Mark a specific task as completed based on user selection.
    
    Args:
        tasks (list): The list of tasks to update
    """
    # Check if there are any tasks
    if not tasks:
        print("No tasks available to mark as completed.")
        return
    
    # Display tasks with numbers for user selection
    display_tasks(tasks, "SELECT TASK TO MARK AS COMPLETED")
    
    # Get user input for task number
    try:
        task_number = int(input(f"\nEnter task number (1-{len(tasks)}): "))
        
        # Validate the entered number
        if 1 <= task_number <= len(tasks):
            # Update the task status to 'complete'
            tasks[task_number - 1]['status'] = 'complete'  # Adjust for 0-based indexing
            print(f"Task '{tasks[task_number - 1]['description']}' marked as completed!")
        else:
            print(f"Invalid task number. Please enter a number between 1 and {len(tasks)}.")
    except ValueError:
        print("Invalid input. Please enter a valid number.")


def delete_task(tasks):
    """
    Delete a specific task based on user selection.
    
    Args:
        tasks (list): The list of tasks to update
    """
    # Check if there are any tasks to delete
    if not tasks:
        print("No tasks available to delete.")
        return
    
    # Display tasks with numbers for user selection
    display_tasks(tasks, "SELECT TASK TO DELETE")
    
    # Get user input for task number
    try:
        task_number = int(input(f"\nEnter task number to delete (1-{len(tasks)}): "))
        
        # Validate the entered number
        if 1 <= task_number <= len(tasks):
            # Remove the task from the list (adjust for 0-based indexing)
            deleted_task = tasks.pop(task_number - 1)
            print(f"Task '{deleted_task['description']}' has been deleted!")
        else:
            print(f"Invalid task number. Please enter a number between 1 and {len(tasks)}.")
    except ValueError:
        print("Invalid input. Please enter a valid number.")


def main():
    """Main function to run the enhanced to-do application with the updated menu order."""
    # Initialize an empty list to store tasks
    tasks = []
    
    # Print welcome message
    print("Welcome to the Enhanced To-Do List Application with Search, Filter & Sort!")
    
    # Main loop - continue until user chooses to exit
    while True:
        # Show the menu in the requested order
        display_menu()
        
        # Get user's choice
        choice = input("Select an option (1-8): ").strip()
        
        # Process user's choice in the requested order
        if choice == "1":
            # Add a new task
            add_task(tasks)
        elif choice == "2":
            # View all tasks
            view_tasks(tasks)
        elif choice == "3":
            # Search tasks
            search_tasks(tasks)
        elif choice == "4":
            # Filter tasks
            filter_tasks(tasks)
        elif choice == "5":
            # Sort tasks
            sort_tasks(tasks)
        elif choice == "6":
            # Mark a task as completed
            mark_task_completed(tasks)
        elif choice == "7":
            # Delete a task
            delete_task(tasks)
        elif choice == "8":
            # Exit the application
            print("Thank you for using the Enhanced To-Do List Application. Goodbye!")
            break
        else:
            # Handle invalid input
            print("Invalid option. Please select 1, 2, 3, 4, 5, 6, 7, or 8.")


# Standard way to run the main function
if __name__ == "__main__":
    main()