tasks = []

while True:
    print("\nTask Manager")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        task = input("Enter a task: ")
        tasks.append(task)
        print("Task added!")

    elif choice == "2":
        print("\nYour Tasks:")
        for t in tasks:
            print("-", t)

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option")
