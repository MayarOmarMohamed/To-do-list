import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# مصفوفة لتخزين بيانات المهام بشكل منظم
tasks_data = []
# متغير لتتبع وقت آخر إشعار للاقتباس (بالساعات)
last_quote_hour = -1

def update_time():
    global last_quote_hour
    now = datetime.now()
    time_str = now.strftime("%Y-%m-%d  |  %I:%M:%S %p")
    time_label.config(text=f"⏰ {time_str}")
    
    current_time_short = now.strftime("%H:%M")
    current_hour = now.hour
    
    # 1. فحص تنبيهات المهام اليومية
    for task in tasks_data:
        if task["time"] == current_time_short and not task["notified"]:
            task["notified"] = True
            root.bell()
            messagebox.showinfo("🔔 Task Alert!", f"Time for your task:\n\n👉 {task['text']}")
            
    # 2. فحص تنبيه الاقتباسات والملاحظات (كل ساعة تلقائياً)
    if last_quote_hour == -1:
        # تعيين الساعة الحالية عند بدء تشغيل البرنامج لتجنب الإزعاج الفوري
        last_quote_hour = current_hour
    elif current_hour != last_quote_hour:
        last_quote_hour = current_hour
        # جلب النص المكتوب داخل صندوق الاقتباسات
        quote_text = quote_input.get("1.0", tk.END).strip()
        if quote_text and "Write your customized notes" not in quote_text:
            root.bell()
            messagebox.showinfo("💡 Hourly Reminder / Quote", f"Don't forget your notes today:\n\n{quote_text}")
            
    root.after(1000, update_time)

# تحديث مؤشر التقدم لنسبة الإنجاز
def update_progress():
    if not tasks_data:
        progress_bar['value'] = 0
        progress_label.config(text="Progress: 0% (No tasks)")
        return
    
    completed_count = sum(1 for task in tasks_data if task["completed"])
    total_count = len(tasks_data)
    percentage = int((completed_count / total_count) * 100)
    
    progress_bar['value'] = percentage
    progress_label.config(text=f"Progress: {percentage}% ({completed_count}/{total_count} Done)")

def make_strikethrough(text):
    return "".join([char + "\u0336" for char in text])

def add_task():
    task_text = task_entry.get().strip()
    reminder_hour = hour_spin.get()
    reminder_min = min_spin.get()
    reminder_time = f"{reminder_hour}:{reminder_min}"
    
    if task_text:
        task_info = {
            "text": task_text,
            "time": reminder_time,
            "completed": False,
            "notified": False
        }
        tasks_data.append(task_info)

        display_text = f"[ ]  [{reminder_time}]  {task_text}"
        task_tree.insert("", tk.END, values=(display_text, "Active"))
        
        task_entry.delete(0, tk.END)
        update_progress()
    else:
        messagebox.showwarning("Warning", "Please write a task title first!")

def toggle_task():
    try:
        selected_item = task_tree.selection()
        if not selected_item:
            raise IndexError
            
        item_index = task_tree.index(selected_item)
        
        tasks_data[item_index]["completed"] = not tasks_data[item_index]["completed"]
        is_done = tasks_data[item_index]["completed"]
        
        task_text = tasks_data[item_index]["text"]
        task_time = tasks_data[item_index]["time"]
        
        if is_done:

            struck_text = make_strikethrough(task_text)
            new_text = f"[✓]  [{task_time}]  {struck_text}"
            task_tree.item(selected_item, values=(new_text, "Completed"))
        else:
            
            new_text = f"[ ]  [{task_time}]  {task_text}"
            task_tree.item(selected_item, values=(new_text, "Active"))
            
        update_progress()
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task from the list to toggle status!")

def delete_task():
    try:
        selected_item = task_tree.selection()
        if not selected_item:
            raise IndexError
            
        item_index = task_tree.index(selected_item)
        tasks_data.pop(item_index)
        task_tree.delete(selected_item)
        
        update_progress()
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task from the list to delete!")

root = tk.Tk()
root.title("Premium Dark Task Manager")
root.geometry("850x640")
root.configure(bg="#121212") 

style = ttk.Style()
style.theme_use("clam")
style.configure("TProgressbar", thickness=15, troughcolor="#2c2c2c", background="#bb86fc") # شريط تقدم بنفسجي مميز
style.configure("Treeview", font=("Arial", 11), rowheight=32, background="#1e1e1e", fieldbackground="#1e1e1e", foreground="#ffffff")
style.map("Treeview", background=[('selected', '#333333')], foreground=[('selected', '#bb86fc')])

header_frame = tk.Frame(root, bg="#1e1e1e", padx=15, pady=15)
header_frame.pack(fill="x", side="top")

title_label = tk.Label(header_frame, text="♠️ DARK TASK & REMINDER HUB", fg="#bb86fc", bg="#1e1e1e", font=("Helvetica", 18, "bold"))
title_label.pack()

time_label = tk.Label(header_frame, text="", fg="#a5a5a5", bg="#1e1e1e", font=("Arial", 12))
time_label.pack(pady=5)

main_content = tk.Frame(root, bg="#121212", padx=20, pady=15)
main_content.pack(fill="both", expand=True)

task_frame = tk.LabelFrame(main_content, text=" 📋 Daily Tasks & Reminders ", labelanchor="nw", bg="#1e1e1e", fg="#bb86fc", font=("Arial", 11, "bold"), padx=15, pady=15, bd=1)
task_frame.pack(side="left", fill="both", expand=True, padx=10)

inputs_frame = tk.Frame(task_frame, bg="#1e1e1e")
inputs_frame.pack(fill="x", pady=5)

tk.Label(inputs_frame, text="Task Title:", bg="#1e1e1e", font=("Arial", 10, "bold"), fg="#ffffff").pack(anchor="w")
task_entry = tk.Entry(inputs_frame, justify="left", relief="solid", bd=1, font=("Arial", 11), bg="#2c2c2c", fg="#ffffff", insertbackground="white")
task_entry.pack(fill="x", pady=2)

time_set_frame = tk.Frame(inputs_frame, bg="#1e1e1e")
time_set_frame.pack(fill="x", pady=6)

tk.Label(time_set_frame, text="Set Alert Time (24h format): ", bg="#1e1e1e", font=("Arial", 9, "bold"), fg="#a5a5a5").pack(side="left")
hour_spin = tk.Spinbox(time_set_frame, from_=0, to=23, width=3, format="%02.0f", wrap=True, font=("Arial", 10, "bold"), justify="center", bg="#2c2c2c", fg="#ffffff")
hour_spin.pack(side="left", padx=2)
tk.Label(time_set_frame, text=":", bg="#1e1e1e", font=("Arial", 10, "bold"), fg="#ffffff").pack(side="left")
min_spin = tk.Spinbox(time_set_frame, from_=0, to=59, width=3, format="%02.0f", wrap=True, font=("Arial", 10, "bold"), justify="center", bg="#2c2c2c", fg="#ffffff")
min_spin.pack(side="left", padx=2)

columns = ("task_name", "status")
task_tree = ttk.Treeview(task_frame, columns=columns, show="headings", height=8)
task_tree.heading("task_name", text="Task Details (Select item below)")
task_tree.heading("status", text="Status")
task_tree.column("task_name", width=280, anchor="w")
task_tree.column("status", width=80, anchor="center")
task_tree.pack(fill="both", expand=True, pady=10)

progress_label = tk.Label(task_frame, text="Progress: 0% (No tasks)", bg="#1e1e1e", font=("Arial", 10, "bold"), fg="#ffffff")
progress_label.pack(anchor="w", pady=(5, 2))
progress_bar = ttk.Progressbar(task_frame, orient="horizontal", mode="determinate", style="TProgressbar")
progress_bar.pack(fill="x", pady=5)

btn_frame = tk.Frame(task_frame, bg="#1e1e1e")
btn_frame.pack(fill="x", pady=(10, 0))

add_btn = tk.Button(btn_frame, text="➕ Add Task", bg="#bb86fc", fg="#121212", font=("Arial", 10, "bold"), relief="flat", padx=10, pady=6, command=add_task, cursor="hand2")
add_btn.pack(side="left", fill="x", expand=True, padx=2)

toggle_btn = tk.Button(btn_frame, text="☑ Check/Uncheck", bg="#03dac6", fg="#121212", font=("Arial", 10, "bold"), relief="flat", padx=10, pady=6, command=toggle_task, cursor="hand2")
toggle_btn.pack(side="left", fill="x", expand=True, padx=2)

del_btn = tk.Button(btn_frame, text="🗑️ Delete", bg="#cf6679", fg="#ffffff", font=("Arial", 10, "bold"), relief="flat", padx=10, pady=6, command=delete_task, cursor="hand2")
del_btn.pack(side="left", fill="x", expand=True, padx=2)

quote_frame = tk.LabelFrame(main_content, text=" 💡 Personal Notes & Quotes ", labelanchor="nw", bg="#1e1e1e", fg="#bb86fc", font=("Arial", 11, "bold"), padx=15, pady=15, bd=1)
quote_frame.pack(side="right", fill="both", expand=True, padx=10)

quote_hint = tk.Label(quote_frame, text="The program reads these notes every hour:", bg="#1e1e1e", fg="#a5a5a5", font=("Arial", 10, "italic"))
quote_hint.pack(anchor="w", pady=2)

quote_input = tk.Text(quote_frame, height=12, bg="#2c2c2c", relief="solid", bd=1, font=("Consolas", 11), fg="#ffffff", padx=10, pady=10, insertbackground="white")
quote_input.insert("1.0", "Stay focused! This text will trigger a popup notification every hour.")
quote_input.pack(fill="both", expand=True, pady=5)

update_time()
root.mainloop()
