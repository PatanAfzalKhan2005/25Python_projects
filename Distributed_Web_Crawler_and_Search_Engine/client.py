# client.py

import tkinter as tk
import requests
import threading

SERVER_URL = "http://127.0.0.1:8000"

root = tk.Tk()
root.title("Distributed Web Crawler & Search Engine")
root.geometry("800x550")
root.configure(bg="#19183B")

# ---------------- TITLE ----------------

tk.Label(root,
         text="DISTRIBUTED WEB CRAWLER & SEARCH ENGINE",
         bg="#2F5755",
         fg="white",
         font=("Consolas", 15, "bold"),
         pady=10).pack(fill="x")

# ---------------- SEARCH ----------------

search_frame = tk.Frame(root, bg="#19183B")
search_frame.pack(pady=10)

query_entry = tk.Entry(search_frame, width=40, font=("Consolas", 12))
query_entry.grid(row=0, column=0, padx=10)

result_box = tk.Text(root, height=15, bg="#2F5755", fg="white")
result_box.pack(pady=15)

def search():
    query = query_entry.get()
    try:
        response = requests.get(f"{SERVER_URL}/search?q={query}")
        results = response.json()["results"]

        result_box.delete("1.0", tk.END)

        if results:
            for r in results:
                result_box.insert(tk.END, r + "\n\n")
        else:
            result_box.insert(tk.END, "No Results Found\n")

    except:
        result_box.insert(tk.END, "Server not running\n")

tk.Button(search_frame,
          text="Search",
          command=search,
          bg="#708993",
          fg="white").grid(row=0, column=1)

# ---------------- CRAWL ----------------

crawl_frame = tk.Frame(root, bg="#19183B")
crawl_frame.pack(pady=10)

crawl_entry = tk.Entry(crawl_frame, width=40, font=("Consolas", 12))
crawl_entry.grid(row=0, column=0, padx=10)

def crawl():
    url = crawl_entry.get()
    result_box.insert(tk.END, "Crawling...\n")
    threading.Thread(target=run_crawl, args=(url,), daemon=True).start()

def run_crawl(url):
    try:
        response = requests.get(f"{SERVER_URL}/crawl?url={url}")
        status = response.json()["status"]
        result_box.insert(tk.END, f"Crawl: {status}\n")
        update_stats()
    except:
        result_box.insert(tk.END, "Server not running\n")

tk.Button(crawl_frame,
          text="Crawl URL",
          command=crawl,
          bg="#5A9690",
          fg="white").grid(row=0, column=1)

# ---------------- STATS PANEL ----------------

stats_label = tk.Label(root,
                       text="Pages: 0 | Indexed Words: 0",
                       bg="#19183B",
                       fg="white",
                       font=("Consolas", 11))
stats_label.pack(pady=5)

def update_stats():
    try:
        response = requests.get(f"{SERVER_URL}/stats")
        data = response.json()
        stats_label.config(
            text=f"Pages: {data['pages']} | Indexed Words: {data['words']}"
        )
    except:
        pass

root.mainloop()