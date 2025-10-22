import tkinter as tk
from tkinter import messagebox, filedialog, simpledialog
import sqlite3

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SQLite Todo Application")
        self.root.geometry("600x500")
        self.root.configure(bg='#f0f0f0')

        # Database setup
        self.conn = sqlite3.connect('todo.db')
        self.create_table()

        # GUI Elements
        self.task_entry = tk.Entry(self.root, font=('Arial', 12), bg='white', fg='black', width=40)
        self.task_entry.pack(pady=10)

        self.add_btn = tk.Button(self.root, text="Add Task", command=self.add_task, bg='#4CAF50', fg='white')
        self.add_btn.pack(pady=5)

        self.task_listbox = tk.Listbox(self.root, font=('Arial', 12), bg='white', fg='black', selectmode=tk.SINGLE, height=15)
        self.task_listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.update_btn = tk.Button(self.root, text="Update Task", command=self.update_task, bg='#2196F3', fg='white')
        self.update_btn.pack(side=tk.LEFT, padx=10, pady=5)

        self.delete_btn = tk.Button(self.root, text="Delete Task", command=self.delete_task, bg='#f44336', fg='white')
        self.delete_btn.pack(side=tk.LEFT, padx=10, pady=5)

        self.export_btn = tk.Button(self.root, text="Export Tasks", command=self.export_tasks, bg='#FF9800', fg='white')
        self.export_btn.pack(side=tk.RIGHT, padx=10, pady=5)

        # Load tasks
        self.load_tasks()

    def create_table(self):
        cursor = self.conn.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS tasks (
                            id INTEGER PRIMARY KEY,
                            task TEXT NOT NULL,
                            status TEXT DEFAULT 'pending'
                          )''')
        self.conn.commit()

    def add_task(self):
        task = self.task_entry.get().strip()
        if task:
            cursor = self.conn.cursor()
            cursor.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
            self.conn.commit()
            self.task_entry.delete(0, tk.END)
            self.load_tasks()
        else:
            messagebox.showwarning("Input Error", "Please enter a task.")

    def update_task(self):
        selected = self.task_listbox.curselection()
        if selected:
            task_id = self.task_listbox.get(selected).split(' - ')[0]
            new_task = simpledialog.askstring("Update Task", "Enter new task:")
            if new_task:
                cursor = self.conn.cursor()
                cursor.execute("UPDATE tasks SET task = ? WHERE id = ?", (new_task, task_id))
                self.conn.commit()
                self.load_tasks()
        else:
            messagebox.showwarning("Selection Error", "Please select a task to update.")

    def delete_task(self):
        selected = self.task_listbox.curselection()
        if selected:
            task_id = self.task_listbox.get(selected).split(' - ')[0]
            if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this task?"):
                cursor = self.conn.cursor()
                cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
                self.conn.commit()
                self.load_tasks()
        else:
            messagebox.showwarning("Selection Error", "Please select a task to delete.")

    def load_tasks(self):
        self.task_listbox.delete(0, tk.END)
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, task, status FROM tasks")
        rows = cursor.fetchall()
        for row in rows:
            self.task_listbox.insert(tk.END, f"{row[0]} - {row[1]} ({row[2]})")

    def export_tasks(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        if file_path:
            cursor = self.conn.cursor()
            cursor.execute("SELECT task, status FROM tasks")
            rows = cursor.fetchall()
            with open(file_path, 'w') as f:
                for row in rows:
                    f.write(f"{row[0]} - {row[1]}\n")
            messagebox.showinfo("Exported", "Tasks exported successfully!")

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
