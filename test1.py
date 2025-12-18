import tkinter as tk
from datetime import datetime

def load_history():
    try:
        with open("history.txt", "r", encoding="utf-8") as file:
            lines = file.readlines()
            lines = [line.strip() for line in lines][-5:]
            for line in lines:
                history_list.insert(tk.END, line)
    except FileNotFoundError:
        pass

def save_to_history(name):
    greeting = f"{datetime.now().strftime('%H:%M:%S')} - Привет, {name}!"
    history_list.insert(tk.END, greeting)
    if history_list.size() > 5:
        history_list.delete(0)
    with open("history.txt", "w", encoding="utf-8") as file:
        for i in range(history_list.size()):
            file.write(history_list.get(i) + "\n")

def greet():
    name = name_entry.get().strip()
    if name:
        save_to_history(name)
        name_entry.delete(0, tk.END)

root = tk.Tk()
root.title("Приветствия")

name_entry = tk.Entry(root, width=30)
name_entry.pack(pady=10)

greet_button = tk.Button(root, text="Сказать привет", command=greet)
greet_button.pack(pady=5)

history_list = tk.Listbox(root, width=50, height=5)
history_list.pack(pady=10)

load_history()

root.mainloop()