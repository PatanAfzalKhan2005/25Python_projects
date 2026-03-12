#import sections
import shutil#width of terminal
import os
from os import path
import tkinter as tk #GUI library
from tkinter import messagebox, simpledialog

def print_centre(s):
    try:
        width = shutil.get_terminal_size().columns
    except Exception:
        width = 80
    print(str(s).center(width))
#creating file system functions
def list_files(workdir):
    files = [f for f in os.listdir(workdir) if os.path.isfile(os.path.join(workdir, f))]
    return files

def create_file(filename):
    with open(filename, "w+", encoding="utf-8") as fh:
        pass

def delete_file(filename):
    if path.exists(filename) and path.isfile(filename):
        os.remove(filename)
        return True
    return False

def rename_file(old, new):
    if path.exists(old):
        os.rename(old, new)
        return True
    return False

def append_to_file(filename, text):
    with open(filename, "a", encoding="utf-8") as fh:
        fh.write(text)

# ------------------ TKINTER PART ------------------

def create_action():
    filename = simpledialog.askstring("Create File", "Enter new file name:")
    if filename:
        create_file(filename)
        messagebox.showinfo("Success", "File created successfully!")

def rename_action():
    old = simpledialog.askstring("Rename File", "Enter file name to rename:")
    if old:
        new = simpledialog.askstring("Rename File", "Enter new name:")
        if new:
            if rename_file(old, new):
                messagebox.showinfo("Success", f"Renamed {old} -> {new}")
            else:
                messagebox.showerror("Error", "File not found!")

def insert_action():
    filename = simpledialog.askstring("Insert Text", "Enter file name:")
    if filename:
        text = simpledialog.askstring("Insert Text", "Enter message:")
        if text:
            append_to_file(filename, text)
            messagebox.showinfo("Success", "Message inserted successfully!")

def delete_action():
    filename = simpledialog.askstring("Delete File", "Enter file name to delete:")
    if filename:
        if delete_file(filename):
            messagebox.showinfo("Success", f"Deleted {filename}")
        else:
            messagebox.showerror("Error", "File not found!")

def list_action():
    files = list_files(os.getcwd())
    messagebox.showinfo("Files in Directory", "\n".join(files))

# GUI Window
root = tk.Tk()
root.title("Files Interaction Tool")
root.geometry("420x380")

# Attractive Background Color
root.configure(bg="#213C51")   # Dark Blue Background

# Title
tk.Label(
    root,
    text="WELCOME TO FILES INTERACTION TOOL",
    font=("Arial", 13, "bold"),
    bg="#213C51",
    fg="#C7EABB"
).pack(pady=20)

# Styled Buttons
btn_style = {
    "width": 25,
    "font": ("Arial", 10, "bold"),
    "bg": "#A2CB8B",
    "fg": "black",
    "activebackground": "#C7EABB",
    "bd": 0
}

tk.Button(root, text="Create File", command=create_action, **btn_style).pack(pady=6)
tk.Button(root, text="Rename File", command=rename_action, **btn_style).pack(pady=6)
tk.Button(root, text="Insert Text", command=insert_action, **btn_style).pack(pady=6)
tk.Button(root, text="Delete File", command=delete_action, **btn_style).pack(pady=6)
tk.Button(root, text="List Files", command=list_action, **btn_style).pack(pady=6)
tk.Button(root, text="Exit", command=root.quit, bg="#C94C4C", fg="white",
          font=("Arial", 10, "bold"), width=25, bd=0).pack(pady=15)

root.mainloop()