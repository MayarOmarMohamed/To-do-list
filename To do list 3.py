import tkinter as tk
from tkinter import messagebox
from datetime import datetime

def update_time():
    now = datetime.now().strftime("%Y-%m-%d  |  %I:%M:%S %p")
    time_label.config(text=f"⏰ {now}")
    root.after(1000, update_time)

# 1. Function to add a new task
def add_task():
    task = task_entry.get().strip()  # Get text from entry and remove extra spaces
    if task:  # Check if entry is not empty
        task_listbox.insert(tk.END, f"✔️ {task}")  # Add task to the bottom of the list
        task_entry.delete(0, tk.END)  # Clear the entry field
    else:
        messagebox.showwarning("Warning", "Please write a task first!")

# 2. Function to delete the selected task
def delete_task():
    try:
        selected_index = task_listbox.curselection()  # Get index of selected task
        task_listbox.delete(selected_index)  # Delete it from the listbox
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task from the list to delete!")

root = tk.Tk()
root.title("My Tasks")
root.geometry("750x550")
root.configure(bg="#f4f6f9")

header_frame = tk.Frame(root, bg="#4a90e2", padx=10, pady=10)
header_frame.pack(fill="x", side="top")

title_label = tk.Label(header_frame, text="My Tasks", fg="white", bg="#4a90e2", font=("Arial", 16, "bold"))
title_label.pack()

time_label = tk.Label(header_frame, text="", fg="#e0f0ff", bg="#4a90e2", font=("Arial", 12, "bold"))
time_label.pack(pady=5)

main_content = tk.Frame(root, bg="#f4f6f9", padx=15, pady=15)
main_content.pack(fill="both", expand=True)

# 3. Task List Frame (Left side in English layout)
task_frame = tk.LabelFrame(main_content, text=" 📋 Daily Tasks Schedule ", labelanchor="nw", bg="white", fg="#333", padx=10, pady=10)
task_frame.pack(side="left", fill="both", expand=True, padx=10)

task_entry = tk.Entry(task_frame, justify="left", relief="solid", bd=1, font=("Arial", 11))
task_entry.pack(fill="x", pady=5)

task_listbox = tk.Listbox(task_frame, justify="left", relief="solid", bd=1, font=("Arial", 11))
task_listbox.insert(1, "✔️ First experimental mission (basic structure)")
task_listbox.insert(2, "❌ Second experimental mission")
task_listbox.pack(fill="both", expand=True, pady=5)

btn_frame = tk.Frame(task_frame, bg="white")
btn_frame.pack(fill="x")

add_btn = tk.Button(btn_frame, text="Add Task", bg="#4a90e2", fg="white", relief="flat", command=add_task)
add_btn.pack(side="left", fill="x", expand=True, padx=2)

del_btn = tk.Button(btn_frame, text="Delete", bg="#e74c3c", fg="white", relief="flat", command=delete_task)
del_btn.pack(side="right", fill="x", expand=True, padx=2)

# 4. Quote Frame (Right side in English layout)
quote_frame = tk.LabelFrame(main_content, text=" Today's reminder and quote box ", labelanchor="nw", bg="white", fg="#333", padx=10, pady=10)
quote_frame.pack(side="right", fill="both", expand=True, padx=10)

quote_hint = tk.Label(quote_frame, text="Today's reminder and quote box: ", bg="white", fg="gray", font=("Arial", 10))
quote_hint.pack(anchor="w", pady=2)

quote_input = tk.Text(quote_frame, height=8, bg="#fafafa", relief="solid", bd=1)
quote_input.insert("1.0", "Write your quote: ")
quote_input.pack(fill="both", expand=True, pady=5)

update_time()
root.mainloop()
