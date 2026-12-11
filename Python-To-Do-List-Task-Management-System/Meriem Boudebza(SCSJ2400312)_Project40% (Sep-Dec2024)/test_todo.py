import unittest  
from Question2 import add_task, mark_complete, remove_task, filter_tasks, validate_date


class TestTodoList(unittest.TestCase): 

    def setUp(self): 
        self.tasks = {} 
        add_task(self.tasks, "Task 1", "High", "2025-01-01") 
        add_task(self.tasks, "Task 2", "Medium", "2025-01-02") 
        add_task(self.tasks, "Task 3", "Low", "2025-01-03") 

       # Test Case 1: Add valid task 
    def test_add_valid_task(self): 
        result = add_task(self.tasks, "New Task", "Medium", "2025-01-04") 
        self.assertEqual(result, "Task 'New Task' added successfully.") 
        self.assertIn("New Task", self.tasks) 
        



    # Test Case 2: Add task with invalid priority 
    def test_add_invalid_priority(self): 
        with self.assertRaises(ValueError): 
            add_task(self.tasks, "Invalid Task", "Urgent", "2025-01-05") 

    # Test Case 3: Mark task as complete 
    def test_mark_complete(self): 
        result = mark_complete(self.tasks, "Task 1") 
        self.assertEqual(result, "Task 'Task 1' marked as completed.") 
        self.assertEqual(self.tasks["Task 1"]['status'], "Completed") 

    # Test Case 4: Mark non-existent task 
    def test_mark_nonexistent_task(self): 
        result = mark_complete(self.tasks, "Nonexistent Task") 
        self.assertEqual(result, "Task not found.") 

    # Test Case 5: Filter tasks by priority 
    def test_filter_by_priority(self): 
        filtered = filter_tasks(self.tasks, 'priority', 'High') 
        self.assertEqual(len(filtered), 1) 
        self.assertIn("Task 1", filtered) 

    # Edge Case 1: Empty task name 
    def test_empty_task_name(self): 
        with self.assertRaises(ValueError): 
            add_task(self.tasks, "", "High", "2025-01-06") 

    # Edge Case 2: Invalid date format 
    def test_invalid_date_format(self): 
        with self.assertRaises(ValueError): 
            add_task(self.tasks, "Date Test", "High", "01-01-2025") 

    # Edge Case 3: Remove non-existent task 
    def test_remove_nonexistent_task(self): 
        result = remove_task(self.tasks, "Nonexistent Task") 
        self.assertEqual(result, "Task not found.") 

if __name__ == '__main__': 

    unittest.main() 
    
        

 