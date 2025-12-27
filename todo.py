"""
To-Do List CLI Application
Core features: add, view, delete, quit
Storage: tasks stored in a Python list
"""

tasks = []


def show_menu():
    print("\n=== To-Do Application ===")
    print("1. Add task")
    print("2. View tasks")
    print("3. Delete task")
    print("4. Quit")


def add_task():
    task = input("Enter a task: ").strip()
    if task == "":
        print("Task cannot be empty.")
    else:
        tasks.append(task)
        print("Task added!")


def view_tasks():
    if len(tasks) == 0:
        print("No tasks to view.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")


def delete_task():
    if len(tasks) == 0:
        print("No tasks to delete.")
        return

    view_tasks()
    try:
        num = int(input("Enter the task number to delete: "))
        if num < 1 or num > len(tasks):
            print("That task number does not exist.")
        else:
            removed = tasks.pop(num - 1)
            print(f"Deleted: {removed}")
    except ValueError:
        print("Invalid input. Please enter a number.")
    else:
        # else runs only if try succeeded (no exception)
        pass
    finally:
        # finally always runs
        print("Returning to menu...")


def main():
    print("Welcome to the To-Do List App!")

    while True:
        show_menu()

        try:
            choice = int(input("Choose an option (1-4): "))
        except ValueError:
            print("Invalid input. Please enter a number from 1 to 4.")
            continue
        else:
            if choice == 1:
                add_task()
            elif choice == 2:
                view_tasks()
            elif choice == 3:
                delete_task()
            elif choice == 4:
                print("Goodbye!")
                break
            else:
                print("That menu option does not exist.")
        finally:
            # This can be used to separate actions visually
            pass


if __name__ == "__main__":
    main()
