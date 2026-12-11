def add_task(tasks, name, priority, due_date, status="Pending"): 

    """Add a new task to the task dictionary""" 
    tasks[name] = { 
        'priority': priority, 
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

# Example usage 
tasks = {} 
add_task(tasks, "Buy groceries", "High", "2025-03-05") 
add_task(tasks, "Finish report", "Medium", "2025-03-07") 
mark_complete(tasks, "Buy groceries") 
display_tasks(tasks) 
display_tasks(tasks, "Pending") 
display_tasks(tasks, "Completed") 

 