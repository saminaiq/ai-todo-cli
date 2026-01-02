import json
import os
import sys
from datetime import datetime
from ai import ask_llm

DB_FILE = "todos.json"

def load_todos():
    if not os.path.exists(DB_FILE):
        return []
    with open(DB_FILE, "r") as f:
        return json.load(f)

def save_todos(todos):
    with open(DB_FILE, "w") as f:
        json.dump(todos, f, indent=2)

def add_todo(task):
    todos = load_todos()
    todo = {
        "id": len(todos) + 1,
        "task": task,
        "done": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    todos.append(todo)
    save_todos(todos)
    print("✅ Todo added")

def list_todos():
    todos = load_todos()
    if not todos:
        print("📭 No todos found")
        return
    for t in todos:
        status = "✅ Done" if t["done"] else "⏳ Pending"
        print(f'{t["id"]}. {t["task"]} [{status}]')

def mark_done(todo_id):
    todos = load_todos()
    for t in todos:
        if t["id"] == todo_id:
            t["done"] = True
            save_todos(todos)
            print("✔ Todo completed")
            return
    print("❌ Todo not found")

def ai_help(text):
    print("🤖 AI working...")
    result = ask_llm(text)
    print("\n✨ AI Response:\n", result)

def help_menu():
    print("""
🧠 AI Todo CLI Commands

add "task"       Add todo
list             Show todos
done <id>        Mark done
ai "question"    Ask AI
help             Show help

Example:
python main.py ai "Make a study plan"
""")

def main():
    if len(sys.argv) < 2:
        help_menu()
        return

    cmd = sys.argv[1]

    if cmd == "add":
        add_todo(" ".join(sys.argv[2:]))
    elif cmd == "list":
        list_todos()
    elif cmd == "done":
        mark_done(int(sys.argv[2]))
    elif cmd == "ai":
        ai_help(" ".join(sys.argv[2:]))
    else:
        help_menu()

if __name__ == "__main__":
    main()
