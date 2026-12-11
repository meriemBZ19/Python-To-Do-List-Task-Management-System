def add_task(tasks, name, priority, due_date, status="Pending"): 
    """Add a new task to the task dictionary""" 
    if not name: 
        raise ValueError("Task name cannot be empty") 
    if priority.capitalize() not in ["High", "Medium", "Low"]: 
        raise ValueError("Priority must be High, Medium, or Low") 
    if not validate_date(due_date): 
        raise ValueError("Invalid date format. Use YYYY-MM-DD") 

    tasks[name] = { 
        'priority': priority.capitalize(), 
        'due_date': due_date, 
        'status': status 
    } 
    return f"Task '{name}' added successfully." 

def mark_complete(tasks, task_name): 
    """Mark a task as completed""" 
    if task_name in tasks: 
        tasks[task_name]['status'] = "Completed" 
        return f"Task '{task_name}' marked as completed." 
    return "Task not found." 

def remove_task(tasks, task_name): 

    """Remove a task from the dictionary""" 

    if task_name in tasks: 
        del tasks[task_name] 
        return f"Task '{task_name}' removed successfully." 
    return "Task not found." 

def display_tasks(tasks, status_filter=None): 
    """Display tasks, optionally filtered by status""" 
    if status_filter: 
        filtered = {name: details for name, details in tasks.items()  
                   if details['status'] == status_filter} 
        print(f"{status_filter} Tasks:") 
    else: 
        filtered = tasks 
        print("All Tasks:")      

    for name, details in filtered.items(): 

        print(f"- {name}: Priority: {details['priority']}, Due: {details['due_date']}, Status: {details['status']}") 

def filter_tasks(tasks, filter_type, filter_value): 
    """Filter tasks by priority or due date""" 
    filtered = {} 
    for name, details in tasks.items(): 
        if details.get(filter_type) == filter_value: 
            filtered[name] = details 
    return filtered 

def validate_date(date_str): 
    """Basic date validation (YYYY-MM-DD format)""" 
    try: 
        year, month, day = map(int, date_str.split('-')) 
        if len(date_str) != 10 or date_str[4] != '-' or date_str[7] != '-': 
            return False 
        if month < 1 or month > 12 or day < 1 or day > 31: 
            return False 
        return True 
    except ValueError: 
        return False 

def todo_list_app(): 

    """Main application function""" 

    tasks = {} 
    
    while True: 
        print("\nTo-Do List Application") 
        print("1. Add Task") 
        print("2. Mark Task Complete") 
        print("3. Remove Task") 
        print("4. Display All Tasks") 
        print("5. Filter Tasks") 
        print("6. Exit") 

        try: 
            choice = input("Enter your choice (1-6): ") 

            if choice == "1": 
                name = input("Enter task name: ") 
                priority = input("Enter priority (High/Medium/Low): ") 
                due_date = input("Enter due date (YYYY-MM-DD): ") 
                print(add_task(tasks, name, priority, due_date)) 

            elif choice == "2": 
                name = input("Enter task name to mark complete: ") 
                print(mark_complete(tasks, name)) 

            elif choice == "3": 
                name = input("Enter task name to remove: ") 
                print(remove_task(tasks, name)) 

            elif choice == "4": 
                display_tasks(tasks) 

            elif choice == "5": 
                print("Filter by:") 
                print("1. Priority") 
                print("2. Due Date") 
                filter_choice = input("Enter filter choice (1-2): ") 

                if filter_choice == "1": 
                    priority = input("Enter priority to filter (High/Medium/Low): ") 
                    filtered = filter_tasks(tasks, 'priority', priority.capitalize()) 
                    display_tasks(filtered) 

                elif filter_choice == "2": 
                    date = input("Enter due date to filter (YYYY-MM-DD): ") 
                    filtered = filter_tasks(tasks, 'due_date', date) 
                    display_tasks(filtered) 

                else: 
                    print("Invalid filter choice") 

            elif choice == "6": 
                print("Exiting application...") 
                break 

            else: 
                print("Invalid choice. Please enter a number between 1-6.") 

        except ValueError as e: 
            print(f"Error: {e}") 

        except Exception as e: 
            print(f"An unexpected error occurred: {e}") 

# Run the application 
if __name__ == "__main__": 
    
    todo_list_app() 