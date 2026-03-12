import tkinter as tk
from tkinter import messagebox
import math

# ---------------- DOCUMENT DATABASE ----------------

documents = {
    "Doc1": "python programming language machine learning artificial intelligence",
    "Doc2": "data science machine learning deep learning python",
    "Doc3": "web development html css javascript frontend backend",
    "Doc4": "artificial intelligence robotics neural networks",
    "Doc5": "database systems sql indexing query processing"
}

# ---------------- SEARCH ENGINE LOGIC ----------------

def search_engine(query):
    results = []

    for title, text in documents.items():
        words = text.split()
        score = words.count(query.lower())

        if score > 0:
            results.append((title, score))

    results.sort(key=lambda x: x[1], reverse=True)
    return results


# ---------------- SEARCH BUTTON FUNCTION ----------------

def search():
    query = entry.get().lower()

    if query == "":
        messagebox.showwarning("Warning", "Please enter a keyword")
        return

    result_box.delete("1.0", tk.END)

    results = search_engine(query)

    if results:
        for doc, score in results:
            result_box.insert(tk.END, f"{doc}  |  Score: {score}\n\n")
    else:
        result_box.insert(tk.END, "No Results Found")


# ---------------- GUI DESIGN ----------------

root = tk.Tk()
root.title("Mini Search Engine")
root.geometry("650x450")
root.configure(bg="#1E293B")

title = tk.Label(root,
                 text="MINI SEARCH ENGINE",
                 font=("Arial", 16, "bold"),
                 bg="#334155",
                 fg="white",
                 pady=10)

title.pack(fill="x")

frame = tk.Frame(root, bg="#1E293B")
frame.pack(pady=20)

entry = tk.Entry(frame, font=("Arial", 12), width=35)
entry.grid(row=0, column=0, padx=10)

search_btn = tk.Button(frame,
                       text="Search",
                       command=search,
                       bg="#22C55E",
                       fg="white",
                       font=("Arial", 10, "bold"))

search_btn.grid(row=0, column=1)

result_box = tk.Text(root,
                     height=15,
                     width=70,
                     font=("Consolas", 11),
                     bg="#0F172A",
                     fg="white")

result_box.pack(pady=20)

root.mainloop()