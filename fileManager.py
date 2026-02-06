import os
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog

#Main Window
root = tk.Tk()
root.title("File Manager")
root.geometry("700x400")

current_path = tk.StringVar()
current_path.set(os.getcwd())

# Listbox with scrollbar
frame = tk.Frame(root)
frame.pack(fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

listbox = tk.Listbox(frame, font=("Arial", 12), yscrollcommand=scrollbar.set)
listbox.pack(fill=tk.BOTH, expand=True)

scrollbar.config(command=listbox.yview)

# Functions
def update_listbox(path):
    listbox.delete(0, tk.END)
    try:
        for item in os.listdir(path):
            listbox.insert(tk.END, item)
    except PermissionError:
        messagebox.showerror("Error", "Permission Denied")

def browse_folder():
    folder = filedialog.askdirectory()
    if folder:
        current_path.set(folder)
        update_listbox(folder)

def open_item():
    selected = listbox.curselection()
    if not selected:
        return
    item = listbox.get(selected)
    path = os.path.join(current_path.get(), item)

    if os.path.isdir(path):
        current_path.set(path)
        update_listbox(path)
    else:
        os.startfile(path)

def delete_item():
    selected = listbox.curselection()
    if not selected:
        return
    item = listbox.get(selected)
    path = os.path.join(current_path.get(), item)

    confirm = messagebox.askyesno("Confirm Delete", f"Delete '{item}'?")
    if confirm:
        try:
            if os.path.isfile(path):
                os.remove(path)
            else:
                os.rmdir(path)
            update_listbox(current_path.get())
        except Exception as e:
            messagebox.showerror("Error", str(e))

def rename_item():
    selected = listbox.curselection()
    if not selected:
        return
    old_name = listbox.get(selected)
    old_path = os.path.join(current_path.get(), old_name)

    new_name = simpledialog.askstring("Rename", "Enter new name:")
    if new_name:
        new_path = os.path.join(current_path.get(), new_name)
        try:
            os.rename(old_path, new_path)
            update_listbox(current_path.get())
        except Exception as e:
            messagebox.showerror("Error", str(e))

def create_folder():
    name = simpledialog.askstring("New Folder", "Folder name:")
    if name:
        path = os.path.join(current_path.get(), name)
        try:
            os.mkdir(path)
            update_listbox(current_path.get())
        except Exception as e:
            messagebox.showerror("Error", str(e))

# Buttons
btn_frame = tk.Frame(root)
btn_frame.pack(fill=tk.X)

tk.Button(btn_frame, text="Browse", command=browse_folder).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="Open", command=open_item).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="Delete", command=delete_item).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="Rename", command=rename_item).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="New Folder", command=create_folder).pack(side=tk.LEFT, padx=5)

# Initial load
update_listbox(current_path.get())

root.mainloop()