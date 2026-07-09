import json

# 🎯 Task class - ek task ka blueprint
class Task:
    def __init__(self, title, description, category, completed=False):
        self.title = title
        self.description = description
        self.category = category
        self.completed = completed   # load from JSON if present

    def mark_completed(self):
        self.completed = True    # task ko complete mark karne ka method

# 💾 Save tasks into JSON file
def save_tasks(tasks):
    with open('tasks.json', 'w') as f:
        json.dump([task.__dict__ for task in tasks], f, indent=4)

# 📂 Load tasks from JSON file
def load_tasks():
    try:
        with open('tasks.json', 'r') as f:
            data = f.read().strip()
            if not data:   # agar file empty hai
                return []
            return [Task(**task) for task in json.loads(data)]
    except FileNotFoundError:
        return []

# 👀 Display tasks neatly
def view_tasks(tasks):
    if not tasks:
        print("\n📭 No tasks available.\n")
        return
    print("\n📝 Your Tasks:")
    for i, task in enumerate(tasks, start=1):
        status = "✔ Completed" if task.completed else "❌ Pending"
        print(f"{i}. {task.title} [{task.category}] - {task.description} ({status})")
    print()

# 🖥️ Main menu loop
def main():
    tasks = load_tasks()

    while True:
        print("\n--- Personal To-Do List ---")
        print("1️⃣ Add Task")
        print("2️⃣ View Tasks")
        print("3️⃣ Mark Task Completed")
        print("4️⃣ Delete Task")
        print("5️⃣ Exit")

        choice = input("👉 Choose an option: ")

        if choice == '1':
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            category = input("Enter task category (Work/Personal/Urgent): ")
            tasks.append(Task(title, description, category))
            print("✅ Task added successfully!")

        elif choice == '2':
            view_tasks(tasks)

        elif choice == '3':
            view_tasks(tasks)
            try:
                index = int(input("Enter task number to mark completed: ")) - 1
                tasks[index].mark_completed()
                print("🎉 Task marked as completed!")
            except (ValueError, IndexError):
                print("⚠ Invalid task number.")

        elif choice == '4':
            view_tasks(tasks)
            try:
                index = int(input("Enter task number to delete: ")) - 1
                deleted_task = tasks.pop(index)
                print(f"🗑 Deleted task: {deleted_task.title}")
            except (ValueError, IndexError):
                print("⚠ Invalid task number.")

        elif choice == '5':
            save_tasks(tasks)
            print("💾 Tasks saved. Exiting... Goodbye 👋")
            break

        else:
            print("⚠ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
