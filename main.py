import base64
import json
import os
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# File paths
USER_FILE = "users.json"
CONFIG_FILE = "config.json"

# Helper for encoding/decoding passwords
def encode_password(password):
    return base64.b64encode(password.encode()).decode()

def decode_password(encoded):
    return base64.b64decode(encoded.encode()).decode()

# Load and save users
def load_users():
    return json.load(open(USER_FILE)) if os.path.exists(USER_FILE) else []

def save_users(users):
    json.dump(users, open(USER_FILE, "w"))

# Save/load config (current logged in user)
def save_config(username, lang="English"):
    json.dump({"username": username, "lang": lang}, open(CONFIG_FILE, "w"))

def load_config():
    if os.path.exists(CONFIG_FILE):
        return json.load(open(CONFIG_FILE))
    else:
        return {"username": None, "lang": "English"}

# Load/save user books from a user-specific file
def user_books_file(username):
    return f"{username}_reading.json"

def load_user_books(username):
    file = user_books_file(username)
    if os.path.exists(file):
        return json.load(open(file))
    else:
        return []

def save_user_books(username, books):
    json.dump(books, open(user_books_file(username), "w"))

# -------- User Management UI --------

def signup_page():
    def signup():
        uname = username_var.get().strip()
        pwd = password_var.get().strip()

        if not uname or not pwd:
            messagebox.showwarning("Input Error", "Username and Password required.")
            return

        users = load_users()
        if any(u["username"] == uname for u in users):
            messagebox.showwarning("Exists", "Username already exists.")
            return

        users.append({"username": uname, "password": encode_password(pwd)})
        save_users(users)
        messagebox.showinfo("Success", "Account created. Please log in.")
        win.destroy()
        login_page()

    win = tk.Tk()
    win.title("Sign Up")
    win.geometry("400x340")
    win.configure(bg="#d6eaf8")

    username_var, password_var = tk.StringVar(), tk.StringVar()

    tk.Label(win, text="🔐 Create Username:", font=("Verdana", 12, "bold"), bg="#d6eaf8", fg="#1a237e").pack(pady=10)
    tk.Entry(win, textvariable=username_var, font=("Segoe UI", 11), width=30).pack()
    tk.Label(win, text="🔑 Create Password:", font=("Verdana", 12, "bold"), bg="#d6eaf8", fg="#1a237e").pack(pady=10)
    tk.Entry(win, textvariable=password_var, show="*", font=("Segoe UI", 11), width=30).pack()

    tk.Button(win, text="🚀 Sign Up", command=signup, bg="#4CAF50", fg="white", font=("Verdana", 11, "bold"), width=20).pack(pady=15)
    tk.Button(win, text="🔙 Back to Login", command=lambda: [win.destroy(), login_page()], font=("Segoe UI", 10)).pack()

    win.mainloop()


def login_page():
    def login():
        uname = username_var.get().strip()
        pwd = password_var.get().strip()

        users = load_users()
        for u in users:
            if u["username"] == uname and decode_password(u["password"]) == pwd:
                save_config(uname)
                win.destroy()
                language_selection_page()
                return
        messagebox.showerror("Login Failed", "Invalid credentials.")

    win = tk.Tk()
    win.title("Login")
    win.geometry("400x320")
    win.configure(bg="#d6eaf8")

    username_var, password_var = tk.StringVar(), tk.StringVar()

    tk.Label(win, text="👤 Username:", font=("Verdana", 12, "bold"), bg="#d6eaf8", fg="#1a237e").pack(pady=10)
    tk.Entry(win, textvariable=username_var, font=("Segoe UI", 11), width=30).pack()
    tk.Label(win, text="🔑 Password:", font=("Verdana", 12, "bold"), bg="#d6eaf8", fg="#1a237e").pack(pady=10)
    tk.Entry(win, textvariable=password_var, show="*", font=("Segoe UI", 11), width=30).pack()

    tk.Button(win, text="➡️ Login", command=login, bg="#2196F3", fg="white", font=("Verdana", 11, "bold"), width=20).pack(pady=15)
    tk.Button(win, text="🆕 Sign Up", command=lambda: [win.destroy(), signup_page()], font=("Segoe UI", 10)).pack()

    win.mainloop()


def language_selection_page():
    def select(lang):
        config = load_config()
        config["lang"] = lang
        json.dump(config, open(CONFIG_FILE, "w"))
        win.destroy()
        welcome_page()

    win = tk.Tk()
    win.title("🌐 Select Language")
    win.geometry("350x220")
    win.configure(bg="#d6eaf8")

    tk.Label(win, text="Choose your language / अपनी भाषा चुनें", font=("Segoe UI", 12), bg="#d6eaf8").pack(pady=15)
    tk.Button(win, text="English", command=lambda: select("English"), font=("Segoe UI", 11), width=25).pack(pady=8)
    tk.Button(win, text="हिन्दी", command=lambda: select("Hindi"), font=("Segoe UI", 11), width=25).pack(pady=8)

    win.mainloop()


def welcome_page():
    config = load_config()
    username = config.get("username", "User")
    lang = config.get("lang", "English")

    labels = {
        "English": {
            "welcome": f"👋 Welcome, {username}!",
            "info": "You are now logged in. Let's explore your library 📚",
            "line2": "We’re glad you’re here — get ready to track your books!",
            "extra": "📌 Tip: You can set goals and reminders to stay on track.",
            "continue": "Continue to Menu"
        },
        "Hindi": {
            "welcome": f"👋 स्वागत है, {username}!",
            "info": "आप सफलतापूर्वक लॉगिन हो गए हैं। अपनी लाइब्रेरी देखें 📚",
            "line2": "यहाँ होने के लिए धन्यवाद — अब अपनी किताबें ट्रैक करें!",
            "extra": "📌 सुझाव: लक्ष्य और रिमाइंडर सेट करें ट्रैक पर रहने के लिए।",
            "continue": "मेनू पर जाएं"
        }
    }

    win = tk.Tk()
    win.title("👋 Welcome")
    win.geometry("480x360")
    win.configure(bg="#d6eaf8")

    tk.Label(win, text="📖 Book Reading Tracker App", font=("Verdana", 10, "italic"), bg="#d6eaf8", fg="#666").pack(pady=5)
    tk.Label(win, text="---------------------------------------------", font=("Segoe UI", 10), bg="#d6eaf8", fg="#ccc").pack()

    tk.Label(win, text=labels[lang]["welcome"], font=("Arial Rounded MT Bold", 16), fg="#0d47a1", bg="#d6eaf8").pack(pady=15)
    tk.Label(win, text=labels[lang]["info"], font=("Comic Sans MS", 10), bg="#d6eaf8").pack(pady=5)
    tk.Label(win, text=labels[lang]["line2"], font=("Comic Sans MS", 10), bg="#d6eaf8").pack(pady=5)
    tk.Label(win, text=labels[lang]["extra"], font=("Comic Sans MS", 10, "italic"), bg="#d6eaf8", fg="#666").pack(pady=5)

    tk.Label(win, text="---------------------------------------------", font=("Segoe UI", 10), bg="#d6eaf8", fg="#ccc").pack()
    tk.Label(win, text="📅 Happy Reading! Stay Organized!", font=("Comic Sans MS", 10), bg="#d6eaf8", fg="#444").pack(pady=10)

    tk.Button(win, text=labels[lang]["continue"], font=("Segoe UI", 11, "bold"), width=25, bg="#4CAF50", fg="white", command=lambda: [win.destroy(), menu_page()]).pack(pady=20)

    win.mainloop()

# -------- Book Tracker UI --------

def run_book_tracker():
    # We will build the book tracker UI here, but scoped to current user
    config = load_config()
    username = config.get("username")
    if not username:
        messagebox.showerror("Error", "No logged-in user found!")
        login_page()
        return

    # All your existing book tracker code here but reading/saving books per user
    # Adapted to use user_books_file(username)

    global root, books, title_var, page_var, total_page_var, deadline_var, status_var, search_var, status_filter_var, fav_filter_var, tree

    def load_data():
        return load_user_books(username)

    def save_data():
        save_user_books(username, books)

    def format_deadline_input(event, entry):
        value = entry.get().replace("/", "")
        if len(value) >= 2:
            value = value[:2] + '/' + value[2:]
        if len(value) >= 5:
            value = value[:5] + '/' + value[5:]
        entry.delete(0, tk.END)
        entry.insert(0, value[:10])

    def add_book():
        title = title_var.get().strip()
        page = page_var.get().strip()
        total = total_page_var.get().strip()
        status = status_var.get()
        deadline = deadline_var.get().strip()

        if not title or not page.isdigit() or not total.isdigit():
            messagebox.showwarning("Input Error", "Enter valid title and numeric values for pages.")
            return

        if any(b["title"].lower() == title.lower() for b in books):
            messagebox.showwarning("Duplicate", f"'{title}' already exists.")
            return

        book = {
            "title": title,
            "page": int(page),
            "total": int(total),
            "status": status,
            "deadline": deadline,
            "favorite": False
        }
        books.append(book)
        save_data()
        refresh()
        title_var.set(""); page_var.set(""); total_page_var.set("")
        status_var.set("To Read"); deadline_var.set("")

    def update_book():
        selected = tree.selection()
        if selected:
            idx = int(selected[0].replace("book_", ""))
            old = books[idx]

            edit_win = tk.Toplevel(root)
            edit_win.title("Edit Book Details")
            edit_win.geometry("320x350")
            edit_win.grab_set()

            def label_entry(label, val):
                tk.Label(edit_win, text=label).pack()
                e = tk.Entry(edit_win)
                e.insert(0, val)
                e.pack()
                return e

            title_entry = label_entry("New Title:", old["title"])
            page_entry = label_entry("Pages Read:", str(old["page"]))
            total_entry = label_entry("Total Pages:", str(old.get("total", 0)))
            deadline_entry = label_entry("Deadline (DD/MM/YYYY):", old.get("deadline", ""))

            deadline_entry.bind("<KeyRelease>", lambda e: format_deadline_input(e, deadline_entry))

            tk.Label(edit_win, text="Status:").pack()
            status_combo = ttk.Combobox(edit_win, values=["To Read", "Reading", "Completed"], state="readonly")
            status_combo.set(old.get("status", "To Read"))
            status_combo.pack()

            fav_var = tk.BooleanVar(value=old.get("favorite", False))
            tk.Checkbutton(edit_win, text="⭐ Favorite", variable=fav_var).pack(pady=5)

            def save_changes():
                new_title = title_entry.get().strip()
                page = page_entry.get().strip()
                total = total_entry.get().strip()
                deadline = deadline_entry.get().strip()
                status = status_combo.get()

                if not new_title or not page.isdigit() or not total.isdigit():
                    messagebox.showwarning("Invalid Input", "Please provide valid values.")
                    return

                books[idx] = {
                    "title": new_title,
                    "page": int(page),
                    "total": int(total),
                    "status": status,
                    "deadline": deadline,
                    "favorite": fav_var.get()
                }
                save_data(); refresh(); edit_win.destroy()

            tk.Button(edit_win, text="Save", command=save_changes).pack(pady=10)

    def delete_book():
        selected = tree.selection()
        if selected:
            idx = int(selected[0].replace("book_", ""))
            confirm = messagebox.askyesno("Confirm", f"Delete '{books[idx]['title']}'?")
            if confirm:
                books.pop(idx); save_data(); refresh()

    def refresh(*args):
        tree.delete(*tree.get_children())
        search_title = search_var.get().lower().strip()
        selected_status = status_filter_var.get().lower().strip()
        only_fav = fav_filter_var.get()

        filtered = []
        for i, b in enumerate(books):
            title, status = b["title"].lower(), b.get("status", "to read").lower()
            matches = (search_title in title) and (selected_status == "all" or status == selected_status)
            if matches and (not only_fav or b.get("favorite")):
                filtered.append((i, b))

        status_order = {"to read": 0, "reading": 1, "completed": 2}
        filtered.sort(key=lambda x: (status_order.get(x[1].get("status", "").lower(), 3), x[1].get("title", "").lower()))

        for display_no, (i, b) in enumerate(filtered, start=1):
            status = b.get("status", "to read").lower()
            icon = {"to read": "📘 To Read", "reading": "📖 Reading", "completed": "✅ Completed"}.get(status, status.title())
            fav = "⭐ " if b.get("favorite") else ""
            deadline = b.get("deadline", "")

            try:
                overdue = datetime.strptime(deadline, "%d/%m/%Y") < datetime.now() if deadline else False
            except:
                overdue = False

            progress = f"{round((b['page']/b.get('total',1))*100)}%"
            tree.insert("", "end", iid=f"book_{i}", values=(display_no, fav + b["title"], b["page"], b.get("total", ""), icon, progress, deadline))

    root = tk.Tk()
    root.title(f"📖 Book Tracker Pro - {username}")
    root.geometry("800x720")

    books = load_data()
    title_var, page_var, total_page_var, deadline_var = tk.StringVar(), tk.StringVar(), tk.StringVar(), tk.StringVar()
    status_var = tk.StringVar(value="To Read")
    search_var = tk.StringVar()
    status_filter_var = tk.StringVar(value="All")
    fav_filter_var = tk.BooleanVar()

    frame = tk.LabelFrame(root, text="➕ Add Book", padx=10, pady=10)
    frame.pack(fill="x", padx=10, pady=5)

    tk.Label(frame, text="Title:").grid(row=0, column=0, sticky="w")
    tk.Entry(frame, textvariable=title_var, width=35).grid(row=0, column=1, sticky="w", padx=5)

    tk.Label(frame, text="Pages Read:").grid(row=0, column=2, sticky="w")
    tk.Entry(frame, textvariable=page_var, width=10).grid(row=0, column=3, padx=5)

    tk.Label(frame, text="Total Pages:").grid(row=0, column=4, sticky="w")
    tk.Entry(frame, textvariable=total_page_var, width=10).grid(row=0, column=5, padx=5)

    tk.Label(frame, text="Status:").grid(row=1, column=0, sticky="w")
    ttk.Combobox(frame, textvariable=status_var, values=["To Read", "Reading", "Completed"], state="readonly", width=15).grid(row=1, column=1, padx=5, sticky="w")

    tk.Label(frame, text="Deadline:").grid(row=1, column=2, sticky="w")
    deadline_entry = tk.Entry(frame, textvariable=deadline_var, width=15)
    deadline_entry.grid(row=1, column=3, padx=5, sticky="w")
    deadline_entry.bind("<KeyRelease>", lambda e: format_deadline_input(e, deadline_entry))

    tk.Button(frame, text="➕ Add Book", command=add_book, width=15).grid(row=1, column=4, columnspan=2, pady=5)

    search_frame = tk.LabelFrame(root, text="🔍 Search & Filters", padx=10, pady=10)
    search_frame.pack(fill="x", padx=10, pady=5)

    tk.Label(search_frame, text="Title:").grid(row=0, column=0, sticky="w")
    tk.Entry(search_frame, textvariable=search_var, width=40).grid(row=0, column=1, padx=5)

    tk.Label(search_frame, text="Status:").grid(row=0, column=2, sticky="w")
    ttk.Combobox(search_frame, textvariable=status_filter_var, values=["All", "To Read", "Reading", "Completed"], state="readonly", width=15).grid(row=0, column=3, padx=5)

    tk.Checkbutton(search_frame, text="⭐ Only Favorites", variable=fav_filter_var).grid(row=0, column=4, padx=10)

    search_var.trace_add("write", refresh)
    status_filter_var.trace_add("write", refresh)
    fav_filter_var.trace_add("write", refresh)

    tree = ttk.Treeview(root, columns=("No", "Title", "Page", "Total", "Status", "Progress", "Deadline"), show="headings", height=20)
    for col in tree["columns"]:
        tree.heading(col, text=col)
    tree.column("No", width=40, anchor="center")
    tree.column("Page", width=70, anchor="center")
    tree.column("Total", width=70, anchor="center")
    tree.column("Status", width=100, anchor="center")
    tree.column("Progress", width=80, anchor="center")
    tree.column("Deadline", width=100, anchor="center")
    tree.pack(fill="both", expand=True, padx=10, pady=10)

    btn_frame = tk.Frame(root)
    btn_frame.pack(pady=5)

    tk.Button(btn_frame, text="✏️ Edit", command=update_book, bg="#007BFF", fg="white", width=12).grid(row=0, column=0, padx=5)
    tk.Button(btn_frame, text="🗑 Delete", command=delete_book, bg="#FF4136", fg="white", width=12).grid(row=0, column=1, padx=5)

    refresh()
    root.mainloop()

def menu_page():
    config = load_config()
    lang = config.get("lang", "English")

    labels = {
        "English": {
            "title": "📋 Menu",
            "tracker": "📚 Book Tracker",
            "logout": "🚪 Logout"
        },
        "Hindi": {
            "title": "📋 मेनू",
            "tracker": "📚 पुस्तक ट्रैकर",
            "logout": "🚪 लॉग आउट"
        }
    }

    win = tk.Tk()
    win.title(labels[lang]["title"])
    win.geometry("350x250")
    win.configure(bg="#d6eaf8")

    tk.Label(win, text=labels[lang]["title"], font=("Arial Rounded MT Bold", 14), bg="#d6eaf8", fg="#004d40").pack(pady=15)
    tk.Button(win, text=labels[lang]["tracker"], width=25, font=("Comic Sans MS", 11), command=lambda: [win.destroy(), run_book_tracker()]).pack(pady=10)
    tk.Button(win, text=labels[lang]["logout"], width=25, font=("Comic Sans MS", 11), command=lambda: [win.destroy(), login_page()]).pack(pady=10)

    win.mainloop()

# Start the app
login_page()
