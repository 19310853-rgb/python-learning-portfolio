tasks = []

try:
    with open("tasks.txt", "r") as file:
        tasks = [line.strip()for line in file]
except FileNotFoundError:
    tasks = []

def save_tasks():
    with open("tasts.txt", "w") as file:
        for t in tasks:
            file.write(t + "\n")

def show_menu():
    print("\nTo-Do list")
    print("----------")
    print("1. Add a Task")
    print("2. View task")
    print("3. Mark task as done")
    print("4. exit")

while True:
    show_menu()
    choice = input("Choose an option: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        save_tasks()
        print(f"Task '{task}' added!")

    elif choice == "2":
        if not tasks:
             print("No tasks yet.")
        else:
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t}")

    elif choice == "3":
        if not tasks:
            print("No tasks to mark as done.")
        else:
            try:
                num = int(input("Enter task number to mark as done: "))
                if 1 <= num <= len(tasks):
                   task = tasks.pop(num - 1)
                   save_tasks()
                   print(f"Task '{task}' marked as done!")
                else:
                    print("That number isn't on the list")
            except ValueError:
                print("Please type a number.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option")