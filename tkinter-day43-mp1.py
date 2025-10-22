import tkinter as tk
from tkinter import messagebox, filedialog, simpledialog
import pickle
import os

class PersonalOrganizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Organizer")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')

        # Data structures
        self.notes_content = ""
        self.tasks = []

        # Menu
        self.create_menu()

        # PanedWindow for layout
        self.main_paned = tk.PanedWindow(self.root, orient=tk.VERTICAL, bg='#f0f0f0')
        self.main_paned.pack(fill=tk.BOTH, expand=True)

        # Toolbar
        self.toolbar = tk.Frame(self.main_paned, bg='#e0e0e0', height=50)
        self.main_paned.add(self.toolbar)

        self.add_task_btn = tk.Button(self.toolbar, text="Add Task", command=self.add_task, bg='#4CAF50', fg='white')
        self.add_task_btn.pack(side=tk.LEFT, padx=5, pady=5)

        self.delete_task_btn = tk.Button(self.toolbar, text="Delete Task", command=self.delete_task, bg='#f44336', fg='white')
        self.delete_task_btn.pack(side=tk.LEFT, padx=5, pady=5)

        self.complete_task_btn = tk.Button(self.toolbar, text="Complete Task", command=self.complete_task, bg='#2196F3', fg='white')
        self.complete_task_btn.pack(side=tk.LEFT, padx=5, pady=5)

        # Content PanedWindow
        self.content_paned = tk.PanedWindow(self.main_paned, orient=tk.HORIZONTAL, bg='#f0f0f0')
        self.main_paned.add(self.content_paned)

        # Notes section
        self.notes_frame = tk.Frame(self.content_paned, bg='#f0f0f0')
        self.content_paned.add(self.notes_frame)

        self.notes_label = tk.Label(self.notes_frame, text="Notes", bg='#f0f0f0', font=('Arial', 12, 'bold'))
        self.notes_label.pack(pady=5)

        self.notes_text = tk.Text(self.notes_frame, wrap=tk.WORD, bg='white', fg='black')
        self.notes_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # To-Do List section
        self.todo_frame = tk.Frame(self.content_paned, bg='#f0f0f0')
        self.content_paned.add(self.todo_frame)

        self.todo_label = tk.Label(self.todo_frame, text="To-Do List", bg='#f0f0f0', font=('Arial', 12, 'bold'))
        self.todo_label.pack(pady=5)

        self.todo_listbox = tk.Listbox(self.todo_frame, bg='white', fg='black', selectmode=tk.SINGLE)
        self.todo_listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Load initial data if exists
        self.load_data()

    def create_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Save", command=self.save_data)
        file_menu.add_command(label="Load", command=self.load_data)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)

    def add_task(self):
        task = simpledialog.askstring("Add Task", "Enter task description:")
        if task:
            self.tasks.append(task)
            self.update_listbox()

    def delete_task(self):
        selected = self.todo_listbox.curselection()
        if selected:
            if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this task?"):
                del self.tasks[selected[0]]
                self.update_listbox()
        else:
            messagebox.showwarning("No Selection", "Please select a task to delete.")

    def complete_task(self):
        selected = self.todo_listbox.curselection()
        if selected:
            task = self.tasks[selected[0]]
            messagebox.showinfo("Task Completed", f"Task '{task}' has been completed!")
            del self.tasks[selected[0]]
            self.update_listbox()
        else:
            messagebox.showwarning("No Selection", "Please select a task to complete.")

    def update_listbox(self):
        self.todo_listbox.delete(0, tk.END)
        for task in self.tasks:
            self.todo_listbox.insert(tk.END, task)

    def save_data(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".pkl", filetypes=[("Pickle files", "*.pkl")])
        if file_path:
            data = {
                'notes': self.notes_text.get(1.0, tk.END).strip(),
                'tasks': self.tasks
            }
            with open(file_path, 'wb') as f:
                pickle.dump(data, f)
            messagebox.showinfo("Saved", "Data saved successfully!")

    def load_data(self):
        file_path = filedialog.askopenfilename(filetypes=[("Pickle files", "*.pkl")])
        if file_path and os.path.exists(file_path):
            with open(file_path, 'rb') as f:
                data = pickle.load(f)
            self.notes_text.delete(1.0, tk.END)
            self.notes_text.insert(tk.END, data.get('notes', ''))
            self.tasks = data.get('tasks', [])
            self.update_listbox()
            messagebox.showinfo("Loaded", "Data loaded successfully!")
        elif file_path:
            messagebox.showerror("Error", "File not found.")

if __name__ == "__main__":
    root = tk.Tk()
    app = PersonalOrganizer(root)
    root.mainloop()
