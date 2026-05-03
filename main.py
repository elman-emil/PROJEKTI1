import sqlite3
import tkinter as tk

# --- DATABASE SETUP ---
conn = sqlite3.connect("database.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    title TEXT,
    description TEXT
)
""")

conn.commit()
conn.close()


# --- FUNCTIONS ---

def open_tasks(user_id):
    task_window = tk.Toplevel(root)
    task_window.title("Your Tasks")
    task_window.geometry("400x400")

    tk.Label(task_window, text="Your Tasks").pack()

    
    tk.Label(task_window, text="Task Title").pack()
    title_entry = tk.Entry(task_window)
    title_entry.pack()

    tk.Label(task_window, text="Description").pack()
    desc_entry = tk.Entry(task_window)
    desc_entry.pack()

    
    def add_task():
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO tasks (user_id, title, description) VALUES (?, ?, ?)",
            (user_id, title_entry.get(), desc_entry.get())
        )

        conn.commit()
        conn.close()

        print("Task added")

    tk.Button(task_window, text="Add Task", command=add_task).pack()


def login():
    username = username_entry.get()
    password = password_entry.get()

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = cursor.fetchone()

    if user:
        print("Login successful")
        open_tasks(user[0])
    else:
        print("Login failed")

    conn.close()


def register():
    username = username_entry.get()
    password = password_entry.get()

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
    conn.commit()
    conn.close()

    print("User registered")


# --- GUI ---
root = tk.Tk()
root.title("Login")
root.geometry("300x250")

tk.Label(root, text="Username").pack()
username_entry = tk.Entry(root)
username_entry.pack()

tk.Label(root, text="Password").pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack()

tk.Button(root, text="Login", command=login).pack()
tk.Button(root, text="Register", command=register).pack()

root.mainloop()
