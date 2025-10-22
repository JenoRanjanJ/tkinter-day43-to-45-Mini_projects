import tkinter as tk
from tkinter import messagebox

class CustomEntryButton(tk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.configure(bg='#f0f0f0')

        # Entry widget
        self.entry = tk.Entry(self, font=('Arial', 12), bg='white', fg='black', width=30)
        self.entry.pack(side=tk.LEFT, padx=5, pady=5)
        self.entry.bind('<KeyRelease>', self.validate_input)

        # Button widget
        self.button = tk.Button(self, text="Submit", command=self.submit, bg='#4CAF50', fg='white', state=tk.DISABLED)
        self.button.pack(side=tk.LEFT, padx=5, pady=5)

    def validate_input(self, event):
        text = self.entry.get().strip()
        if text:
            self.button.config(state=tk.NORMAL, bg='#4CAF50')
        else:
            self.button.config(state=tk.DISABLED, bg='#cccccc')

    def submit(self):
        text = self.entry.get().strip()
        if text:
            messagebox.showinfo("Submitted", f"You entered: {text}")
            self.entry.delete(0, tk.END)
            self.button.config(state=tk.DISABLED, bg='#cccccc')

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Custom Text Entry Box")
    root.geometry("400x200")
    root.configure(bg='#f0f0f0')

    custom_widget = CustomEntryButton(root)
    custom_widget.pack(pady=20)

    root.mainloop()
