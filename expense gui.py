import os
import tkinter as tk
from tkinter import messagebox

# =========================
# LOGIN SYSTEM
# =========================

USER_FILE = "users.txt"

login_window = None
main_root = None

# =========================
# LOAD USERS
# =========================
def load_users():
    users = {}

    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r") as f:
            for line in f:
                data = line.strip().split(",")

                if len(data) == 2:
                    users[data[0]] = data[1]

    return users


# =========================
# SAVE USER
# =========================
def save_user(username, password):
    with open(USER_FILE, "a") as f:
        f.write(f"{username},{password}\n")


# =========================
# LOGIN CHECK
# =========================
def check_login():
    users = load_users()

    u = username_entry.get()
    p = password_entry.get()

    if u in users and users[u] == p:
        messagebox.showinfo("Login", "Login Successful!")

        login_window.destroy()

        main_app()

    else:
        messagebox.showerror(
            "Login Failed",
            "Invalid username or password"
        )


# =========================
# REGISTER USER
# =========================
def register_user():
    u = username_entry.get()
    p = password_entry.get()

    if u == "" or p == "":
        messagebox.showerror("Error", "Fill all fields")
        return

    users = load_users()

    if u in users:
        messagebox.showerror("Error", "User already exists")
        return

    save_user(u, p)

    messagebox.showinfo(
        "Success",
        "Account created successfully"
    )


# =========================
# DATA STORAGE
# =========================

expenses = []
deleted_stack = []
FILE_NAME = "expenses.txt"

# =========================
# GRAPH DATA
# =========================

MAX_USERS = 10
users = []
graph = [[0 for _ in range(MAX_USERS)] for _ in range(MAX_USERS)]

# =========================
# TREE NODE
# =========================

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


category_root = None

# =========================
# FILE HANDLING
# =========================

def load_from_file():
    global expenses
    expenses.clear()

    try:
        with open(FILE_NAME, "r") as f:
            while True:
                id_line = f.readline().strip()

                if not id_line:
                    break

                expenses.append({
                    "id": id_line,
                    "date": f.readline().strip(),
                    "category": f.readline().strip(),
                    "amount": float(f.readline().strip()),
                    "description": f.readline().strip()
                })

    except:
        pass


def save_to_file():
    with open(FILE_NAME, "w") as f:
        for e in expenses:
            f.write(f"{e['id']}\n")
            f.write(f"{e['date']}\n")
            f.write(f"{e['category']}\n")
            f.write(f"{e['amount']}\n")
            f.write(f"{e['description']}\n")


# =========================
# TREE FUNCTIONS
# =========================

def insert_category(root, value):

    if value == "":
        return root

    if root is None:
        return TreeNode(value)

    if value < root.value:
        root.left = insert_category(root.left, value)

    elif value > root.value:
        root.right = insert_category(root.right, value)

    return root


def display_tree(root, result):

    if root:
        display_tree(root.left, result)

        result.append(root.value)

        display_tree(root.right, result)


def show_categories():

    if category_root is None:
        messagebox.showinfo("Categories", "No categories yet")
        return

    result = []

    display_tree(category_root, result)

    messagebox.showinfo(
        "Categories",
        "\n".join(result)
    )


# =========================
# GRAPH FUNCTIONS
# =========================

def add_user():

    name = user_entry.get().strip()

    if name == "":
        messagebox.showerror("Error", "Enter user name")
        return

    if len(users) < MAX_USERS:
        users.append(name)

        user_entry.delete(0, tk.END)

        messagebox.showinfo("Success", "User Added!")


def add_connection():

    try:
        u = int(user1_entry.get())
        v = int(user2_entry.get())

        if u >= len(users) or v >= len(users):
            messagebox.showerror("Error", "Invalid user index")
            return

        graph[u][v] = 1
        graph[v][u] = 1

        messagebox.showinfo("Success", "Connection Added!")

    except:
        messagebox.showerror("Error", "Enter valid numbers")


def draw_graph():

    canvas.delete("all")

    if len(users) == 0:
        return

    pos = []

    spacing = 120

    for i in range(len(users)):
        x = 100 + i * spacing
        y = 100

        pos.append((x, y))

    for i in range(len(users)):
        for j in range(len(users)):

            if graph[i][j] == 1:

                x1, y1 = pos[i]
                x2, y2 = pos[j]

                canvas.create_line(
                    x1, y1,
                    x2, y2,
                    fill="white",
                    width=2
                )

    for i in range(len(users)):

        x, y = pos[i]

        canvas.create_oval(
            x - 20, y - 20,
            x + 20, y + 20,
            fill="purple"
        )

        canvas.create_text(
            x,
            y,
            text=users[i],
            fill="white"
        )


# =========================
# EXPENSE FUNCTIONS
# =========================

def refresh():

    listbox.delete(0, tk.END)

    for e in expenses:

        listbox.insert(
            tk.END,
            f"ID:{e['id']} | "
            f"{e['category']} | "
            f"{e['amount']} | "
            f"{e['date']} | "
            f"{e['description']}"
        )


def clear_inputs():

    for entry in [
        id_entry,
        date_entry,
        category_entry,
        amount_entry,
        desc_entry
    ]:
        entry.delete(0, tk.END)


def add_expense():

    global category_root

    try:
        category = category_entry.get()

        category_root = insert_category(
            category_root,
            category
        )

        expenses.append({
            "id": id_entry.get(),
            "date": date_entry.get(),
            "category": category,
            "amount": float(amount_entry.get()),
            "description": desc_entry.get()
        })

        save_to_file()

        refresh()

        clear_inputs()

        messagebox.showinfo(
            "Success",
            "Expense Added!"
        )

    except:
        messagebox.showerror(
            "Error",
            "Invalid input!"
        )


def search_expense():

    for e in expenses:

        if e["id"] == id_entry.get():

            messagebox.showinfo(
                "Found",
                f"{e['category']} - {e['amount']}"
            )

            return

    messagebox.showwarning(
        "Not Found",
        "Expense not found!"
    )


def delete_expense():

    for e in expenses:

        if e["id"] == id_entry.get():

            deleted_stack.append(e)

            expenses.remove(e)

            save_to_file()

            refresh()

            messagebox.showinfo(
                "Deleted",
                "Removed!"
            )

            return

    messagebox.showwarning(
        "Not Found",
        "Expense not found!"
    )


def undo_delete():

    if deleted_stack:

        expenses.append(
            deleted_stack.pop()
        )

        save_to_file()

        refresh()

        messagebox.showinfo(
            "Undo",
            "Restored!"
        )

    else:
        messagebox.showwarning(
            "Undo",
            "Nothing to undo!"
        )


def update_expense():

    for e in expenses:

        if e["id"] == id_entry.get():

            e["date"] = date_entry.get()
            e["category"] = category_entry.get()
            e["amount"] = float(amount_entry.get())
            e["description"] = desc_entry.get()

            save_to_file()

            refresh()

            messagebox.showinfo(
                "Updated",
                "Updated!"
            )

            return

    messagebox.showwarning(
        "Not Found",
        "Expense not found!"
    )


def sort_expenses():

    expenses.sort(
        key=lambda x: x["amount"]
    )

    refresh()


def total_expense():

    total = sum(
        e["amount"] for e in expenses
    )

    messagebox.showinfo(
        "Total",
        f"{total}"
    )


# =========================
# LOGOUT
# =========================

def logout():

    global main_root

    main_root.destroy()

    open_login()


# =========================
# THEME
# =========================

BG = "#0f0a1e"
PANEL = "#1a1035"
ENTRY = "#2d1f55"
TEXT = "#ede9fe"
LABEL = "#c4b5fd"

BTN1 = "#7c3aed"
BTN2 = "#5b21b6"
BTN3 = "#b45309"
BTN4 = "#be185d"
BTN5 = "#374151"
BTN6 = "#0e7490"
BTN7 = "#9333ea"
BTN8 = "#1e1b4b"


# =========================
# MAIN APP
# =========================

def main_app():

    global main_root
    global listbox
    global canvas

    global id_entry
    global date_entry
    global category_entry
    global amount_entry
    global desc_entry

    global user_entry
    global user1_entry
    global user2_entry

    main_root = tk.Tk()

    root = main_root

    root.title("💼 Expense Manager Pro")
    root.geometry("950x550")
    root.configure(bg=BG)

    # LEFT PANEL

    left = tk.Frame(
        root,
        bg=PANEL,
        padx=25,
        pady=25
    )

    left.pack(
        side=tk.LEFT,
        fill=tk.Y
    )

    title = tk.Label(
        left,
        text="💰 Expense Manager",
        bg=PANEL,
        fg=TEXT,
        font=("Arial", 18, "bold")
    )

    title.pack(pady=10)

    def make_label(text):

        tk.Label(
            left,
            text=text,
            bg=PANEL,
            fg=LABEL,
            font=("Arial", 10, "bold")
        ).pack(
            anchor="w",
            pady=(8, 0)
        )

    def make_entry():

        e = tk.Entry(
            left,
            width=30,
            bg=ENTRY,
            fg=TEXT,
            insertbackground=TEXT,
            relief="flat"
        )

        e.pack(pady=3)

        return e

    make_label("ID")
    id_entry = make_entry()

    make_label("Date")
    date_entry = make_entry()

    make_label("Category")
    category_entry = make_entry()

    make_label("Amount")
    amount_entry = make_entry()

    make_label("Description")
    desc_entry = make_entry()

    def btn(text, color, cmd):

        tk.Button(
            left,
            text=text,
            command=cmd,
            bg=color,
            fg="white",
            width=28,
            relief="flat",
            font=("Arial", 10, "bold")
        ).pack(pady=3)

    btn("➕ Add Expense", BTN1, add_expense)
    btn("🔍 Search", BTN2, search_expense)
    btn("✏ Update", BTN3, update_expense)
    btn("🗑 Delete", BTN4, delete_expense)
    btn("↩ Undo", BTN5, undo_delete)
    btn("🔃 Sort", BTN6, sort_expenses)
    btn("💰 Total", BTN7, total_expense)
    btn("🧹 Clear", BTN8, clear_inputs)
    btn("🚪 Logout", BTN4, logout)

    # =========================
    # MIDDLE PANEL
    # =========================

    right = tk.Frame(
        root,
        bg=BG
    )

    right.pack(
        side=tk.LEFT,
        fill=tk.BOTH,
        expand=True
    )

    tk.Label(
        right,
        text="📋 Expense Records",
        bg=BG,
        fg=TEXT,
        font=("Arial", 18, "bold")
    ).pack(pady=10)

    scroll = tk.Scrollbar(right)

    scroll.pack(
        side=tk.RIGHT,
        fill=tk.Y
    )

    listbox = tk.Listbox(
        right,
        width=80,
        height=25,
        bg="#160e30",
        fg=TEXT,
        selectbackground="#6d28d9",
        selectforeground="white",
        font=("Arial", 10),
        relief="flat",
        yscrollcommand=scroll.set
    )

    listbox.pack(
        padx=10,
        pady=10
    )

    scroll.config(command=listbox.yview)

    tk.Button(
        right,
        text="📂 Show Categories",
        command=show_categories,
        bg=BTN6,
        fg="white"
    ).pack(pady=5)

    # =========================
    # RIGHT PANEL
    # =========================

    graph_panel = tk.Frame(
        root,
        bg=BG
    )

    graph_panel.pack(
        side=tk.RIGHT,
        fill=tk.Y
    )

    tk.Label(
        graph_panel,
        text="👥 GRAPH SYSTEM",
        bg=BG,
        fg=TEXT,
        font=("Arial", 12, "bold")
    ).pack(pady=5)

    user_entry = tk.Entry(graph_panel)
    user_entry.pack()

    tk.Button(
        graph_panel,
        text="Add User",
        command=add_user,
        bg=BTN1,
        fg="white"
    ).pack(pady=2)

    user1_entry = tk.Entry(graph_panel)
    user1_entry.pack()

    user2_entry = tk.Entry(graph_panel)
    user2_entry.pack()

    tk.Button(
        graph_panel,
        text="Add Connection",
        command=add_connection,
        bg=BTN2,
        fg="white"
    ).pack(pady=2)

    tk.Button(
        graph_panel,
        text="Draw Graph",
        command=draw_graph,
        bg=BTN7,
        fg="white"
    ).pack(pady=5)

    canvas = tk.Canvas(
        graph_panel,
        bg="black",
        height=250
    )

    canvas.pack()

    load_from_file()

    refresh()

    root.mainloop()


# =========================
# OPEN LOGIN WINDOW
# =========================

def open_login():

    global login_window
    global username_entry
    global password_entry

    login_window = tk.Tk()

    login_window.title("Login System")
    login_window.geometry("300x220")
    login_window.configure(bg="#1a1035")

    tk.Label(
        login_window,
        text="Login / Register",
        bg="#1a1035",
        fg="white",
        font=("Arial", 14, "bold")
    ).pack(pady=10)

    tk.Label(
        login_window,
        text="Username",
        bg="#1a1035",
        fg="white"
    ).pack()

    username_entry = tk.Entry(login_window)

    username_entry.pack()

    tk.Label(
        login_window,
        text="Password",
        bg="#1a1035",
        fg="white"
    ).pack()

    password_entry = tk.Entry(
        login_window,
        show="*"
    )

    password_entry.pack()

    tk.Button(
        login_window,
        text="Login",
        command=check_login,
        bg="#7c3aed",
        fg="white"
    ).pack(pady=5)

    tk.Button(
        login_window,
        text="Register",
        command=register_user,
        bg="#5b21b6",
        fg="white"
    ).pack(pady=5)

    login_window.mainloop()


# =========================
# START
# =========================

open_login()