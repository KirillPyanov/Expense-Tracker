import tkinter as tk
from tkinter import messagebox
import json
import os
from datetime import datetime

FILE = "data.json"

def load_data():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_expense():
    amount = entry_amount.get()
    category = entry_category.get()
    date = entry_date.get()

    try:
        amount = float(amount)
        if amount <= 0:
            raise ValueError
    except:
        messagebox.showerror("Ошибка", "Сумма должна быть положительным числом")
        return

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except:
        messagebox.showerror("Ошибка", "Дата должна быть в формате ГГГГ-ММ-ДД")
        return

    data = load_data()
    data.append({"amount": amount, "category": category, "date": date})
    save_data(data)

    listbox.insert(tk.END, f"{date} | {category} | {amount}")

def show_all():
    listbox.delete(0, tk.END)
    for item in load_data():
        listbox.insert(tk.END, f"{item['date']} | {item['category']} | {item['amount']}")

def filter_data():
    category = entry_filter_category.get()
    date = entry_filter_date.get()

    listbox.delete(0, tk.END)
    data = load_data()

    for item in data:
        if (not category or item["category"] == category) and (not date or item["date"] == date):
            listbox.insert(tk.END, f"{item['date']} | {item['category']} | {item['amount']}")

def total_sum():
    date = entry_filter_date.get()
    total = 0
    for item in load_data():
        if not date or item["date"] == date:
            total += item["amount"]
    messagebox.showinfo("Сумма", f"Общая сумма: {total}")

root = tk.Tk()
root.title("Expense Tracker")

tk.Label(root, text="Сумма").pack()
entry_amount = tk.Entry(root)
entry_amount.pack()

tk.Label(root, text="Категория").pack()
entry_category = tk.Entry(root)
entry_category.pack()

tk.Label(root, text="Дата (YYYY-MM-DD)").pack()
entry_date = tk.Entry(root)
entry_date.pack()

tk.Button(root, text="Добавить расход", command=add_expense).pack()

listbox = tk.Listbox(root)
listbox.pack()

tk.Button(root, text="Показать все", command=show_all).pack()

tk.Label(root, text="Фильтр категория").pack()
entry_filter_category = tk.Entry(root)
entry_filter_category.pack()

tk.Label(root, text="Фильтр дата").pack()
entry_filter_date = tk.Entry(root)
entry_filter_date.pack()

tk.Button(root, text="Фильтр", command=filter_data).pack()
tk.Button(root, text="Сумма за дату", command=total_sum).pack()

root.mainloop()
