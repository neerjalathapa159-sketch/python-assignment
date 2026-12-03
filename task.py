tasks = []
tasks.append(input("Task 1: "))
tasks.append(input("Task 2: "))
tasks.append(input("Task 3: "))
print(tasks)
print(f"You have {len(tasks)} tasks")
print(f"First job: {tasks[0]}")
task_number = int(input("Enter task number: "))

remove_task = tasks.pop(task_number-1)

print("Removed task:", remove_task)
print("Updated task:", tasks)