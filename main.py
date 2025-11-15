from storage import Storage

print("Welcome to the to-do list")
print("Enter a number to select your option")
print("1: View to-do list")
print("2: Add task")
print("3: Remove task")
print("4: Quit")

s = Storage()

while True:
    answer = input("Enter your choice: ")
    
    if answer == "1":
        tasks = s.view_tasks()
        print(tasks)
    if answer == "2":
        task = input("Enter the name of your task: ")
        if s.add_task(task):
            print("Task added")
        else:
            print("Task already exists")

    if answer == "3":
        task = input("Enter the name of your task to delete: ")
        if s.delete_task(task):
            print("Task deleted")
        else:
            print("Task does not exist")
    if answer == "4":
        break
    

