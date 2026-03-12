import tkinter as tk
from tkinter import messagebox
from collections import OrderedDict

# ---------------- LRU LOGIC ----------------

class LRUCache:
    def __init__(self, capacity):
        self.cache = OrderedDict()
        self.capacity = capacity

    def get(self, key):
        if key not in self.cache:
            return None
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        evicted = None

        if key in self.cache:
            self.cache.move_to_end(key)

        self.cache[key] = value

        if len(self.cache) > self.capacity:
            evicted = self.cache.popitem(last=False)

        return evicted

    def items(self):
        return list(self.cache.items())

# ---------------- GUI SETUP ----------------

root = tk.Tk()
root.title("LRU Cache - Table Visualization")
root.geometry("700x500")
root.configure(bg="#19183B")

lru = None

# ---------------- FUNCTIONS ----------------

def set_capacity():
    global lru
    try:
        cap = int(capacity_entry.get())
        lru = LRUCache(cap)
        update_table()
        status_label.config(text=f"Capacity Set to {cap}", fg="#708993")
    except:
        messagebox.showerror("Error", "Enter valid capacity")

def put_value():
    if lru is None:
        messagebox.showerror("Error", "Set capacity first")
        return

    key = key_entry.get()
    value = value_entry.get()

    if key and value:
        evicted = lru.put(key, value)
        update_table()

        if evicted:
            status_label.config(text=f"Evicted: {evicted[0]}", fg="red")
        else:
            status_label.config(text=f"Inserted: {key}", fg="#708993")

def get_value():
    if lru is None:
        messagebox.showerror("Error", "Set capacity first")
        return

    key = key_entry.get()
    result = lru.get(key)

    if result:
        status_label.config(text=f"HIT → {result}", fg="#708993")
    else:
        status_label.config(text="MISS", fg="red")

    update_table()

def update_table():
    for widget in table_frame.winfo_children():
        widget.destroy()

    # Header
    headers = ["Index", "Key", "Value"]
    for col, text in enumerate(headers):
        tk.Label(table_frame,
                 text=text,
                 bg="#2F5755",
                 fg="white",
                 width=15,
                 font=("Consolas", 12, "bold"),
                 relief="ridge").grid(row=0, column=col)

    if lru:
        items = lru.items()
        for i, (key, value) in enumerate(items):
            tk.Label(table_frame,
                     text=i,
                     bg="#708993",
                     fg="white",
                     width=15,
                     relief="ridge").grid(row=i+1, column=0)

            tk.Label(table_frame,
                     text=key,
                     bg="#19183B",
                     fg="white",
                     width=15,
                     relief="ridge").grid(row=i+1, column=1)

            tk.Label(table_frame,
                     text=value,
                     bg="#19183B",
                     fg="white",
                     width=15,
                     relief="ridge").grid(row=i+1, column=2)

# ---------------- HEADER ----------------

tk.Label(root,
         text="LRU CACHE TABLE ENGINE",
         bg="#2F5755",
         fg="white",
         font=("Consolas", 16, "bold"),
         pady=10).pack(fill="x")

# ---------------- CONTROL PANEL ----------------

control = tk.Frame(root, bg="#19183B")
control.pack(pady=20)

tk.Label(control, text="Capacity:",
         bg="#19183B", fg="white").grid(row=0, column=0)

capacity_entry = tk.Entry(control, width=10,
                          bg="#708993",
                          fg="white")
capacity_entry.grid(row=0, column=1, padx=10)

tk.Button(control, text="Set",
          command=set_capacity,
          bg="#2F5755",
          fg="white").grid(row=0, column=2)

tk.Label(control, text="Key:",
         bg="#19183B", fg="white").grid(row=1, column=0)

key_entry = tk.Entry(control,
                     bg="#708993",
                     fg="white",
                     width=10)
key_entry.grid(row=1, column=1)

tk.Label(control, text="Value:",
         bg="#19183B", fg="white").grid(row=1, column=2)

value_entry = tk.Entry(control,
                       bg="#708993",
                       fg="white",
                       width=10)
value_entry.grid(row=1, column=3)

tk.Button(control, text="PUT",
          command=put_value,
          bg="#2F5755",
          fg="white").grid(row=2, column=1, pady=10)

tk.Button(control, text="GET",
          command=get_value,
          bg="#708993",
          fg="white").grid(row=2, column=2)

# ---------------- STATUS ----------------

status_label = tk.Label(root,
                        text="Status Panel",
                        bg="#19183B",
                        fg="#708993",
                        font=("Consolas", 12))
status_label.pack(pady=10)

# ---------------- TABLE FRAME ----------------

table_frame = tk.Frame(root, bg="#19183B")
table_frame.pack(pady=10)

root.mainloop()