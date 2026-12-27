
tasks = []

while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Mark Task as Completed")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task name: ")
        tasks.append({"task": task, "done": False})
        print("Task added successfully!")

    elif choice == "2":
        print("\nYour Tasks:")
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            for i, t in enumerate(tasks):
                status = "Completed" if t["done"] else "Pending"
                print(i + 1, ".", t["task"], "-", status)

    elif choice == "3":
        num = int(input("Enter task number to delete: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)
            print("Task deleted successfully!")
        else:
            print("Invalid task number!")

    elif choice == "4":
        num = int(input("Enter task number: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = True
            print("Task completed!")
        else:
            print("Invalid task number!")

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
