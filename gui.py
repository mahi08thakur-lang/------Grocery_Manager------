import tkinter as tk
from tkinter import messagebox
from functions import add_item, remove_item, load_data

data = load_data()

def create_gui():
    root = tk.Tk()
    root.title("Grocery Manager")
    root.geometry("400x400")

    def add():
        item = entry.get()
        if item:
            add_item(data, item)
            listbox.insert(tk.END, item)
            entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Enter item")

    def remove():
        try:
            index = listbox.curselection()[0]
            removed = remove_item(data, index)
            listbox.delete(index)
        except:
            messagebox.showwarning("Warning", "Select item")

    entry = tk.Entry(root)
    entry.pack()

    tk.Button(root, text="Add", command=add).pack()
    tk.Button(root, text="Remove", command=remove).pack()

    listbox = tk.Listbox(root)
    listbox.pack()

    # Load existing items
    for item in data:
        listbox.insert(tk.END, item)

    root.mainloop()