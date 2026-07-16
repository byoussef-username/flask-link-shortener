import string
import random
import tkinter as tk
from tkinter import ttk, messagebox

from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["link_shortener"]
links = db["links"]

links.create_index("short_code", unique=True)

BASE_URL = "http://localhost:5000/"


def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    return "".join(random.choice(chars) for _ in range(length))


def code_exists(code):
    return links.find_one({"short_code": code}) is not None


def shorten_url():
    original_url = url_entry.get().strip()

    if not original_url:
        messagebox.showwarning("Missing URL", "Please paste a URL first.")
        return

    if not original_url.startswith(("http://", "https://")):
        original_url = "https://" + original_url

    code = generate_short_code()
    while code_exists(code):
        code = generate_short_code()

    links.insert_one({
        "short_code": code,
        "original_url": original_url,
        "clicks": 0,
    })

    short_url = BASE_URL + code
    result_var.set(f"Short link: {short_url}")

    url_entry.delete(0, tk.END)
    refresh_table()


def refresh_table():
    for row in tree.get_children():
        tree.delete(row)

    for link in links.find().sort("_id", -1):
        tree.insert("", tk.END, values=(link["short_code"], link["original_url"], link["clicks"]))


root = tk.Tk()
root.title("Link Shortener")
root.geometry("600x420")
root.resizable(False, False)

frame_top = tk.Frame(root, padx=20, pady=20)
frame_top.pack(fill=tk.X)

tk.Label(frame_top, text="Link Shortener", font=("Arial", 16, "bold")).pack(anchor="w")

input_frame = tk.Frame(frame_top, pady=15)
input_frame.pack(fill=tk.X)

url_entry = tk.Entry(input_frame, font=("Arial", 11))
url_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

shorten_btn = tk.Button(input_frame, text="Shorten", command=shorten_url)
shorten_btn.pack(side=tk.LEFT)

result_var = tk.StringVar()
result_label = tk.Label(frame_top, textvariable=result_var, fg="#2563eb", font=("Arial", 10))
result_label.pack(anchor="w")

frame_table = tk.Frame(root, padx=20, pady=10)
frame_table.pack(fill=tk.BOTH, expand=True)

columns = ("code", "url", "clicks")
tree = ttk.Treeview(frame_table, columns=columns, show="headings")
tree.heading("code", text="Code")
tree.heading("url", text="Original URL")
tree.heading("clicks", text="Clicks")
tree.column("code", width=80)
tree.column("url", width=350)
tree.column("clicks", width=60, anchor="center")
tree.pack(fill=tk.BOTH, expand=True)

refresh_table()

root.mainloop()