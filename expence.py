import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

DB_NAME = "expenses.db"

CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Education",
    "Entertainment",
    "Health",
    "Other"
]

PAYMENT_MODES = [
    "Cash",
    "UPI",
    "Card",
    "Bank Transfer",
    "Other"
]


class ExpenseDB:
    def __init__(self, db_name=DB_NAME):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                expense_date TEXT NOT NULL,
                payment_mode TEXT NOT NULL,
                note TEXT
            )
        """)
        self.conn.commit()

    def add_expense(self, amount, category, expense_date, payment_mode, note):
        self.cursor.execute("""
            INSERT INTO expenses (amount, category, expense_date, payment_mode, note)
            VALUES (?, ?, ?, ?, ?)
        """, (amount, category, expense_date, payment_mode, note))
        self.conn.commit()

    def delete_expense(self, expense_id):
        self.cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        self.conn.commit()

    def fetch_expenses(self):
        self.cursor.execute("""
            SELECT id, amount, category, expense_date, payment_mode, note
            FROM expenses
            ORDER BY expense_date DESC, id DESC
        """)
        return self.cursor.fetchall()

    def close(self):
        self.conn.close()


class ExpenseTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker Pro")
        self.root.geometry("950x620")
        self.root.minsize(850, 560)

        self.db = ExpenseDB()

        self.selected_id = None

        self.setup_style()
        self.create_widgets()
        self.refresh_table()

        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TLabel", font=("Segoe UI", 10))
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=26)
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))

    def create_widgets(self):
        top_frame = tk.Frame(self.root, bg="#f4f6f8", padx=16, pady=16)
        top_frame.pack(fill="x")

        title = tk.Label(
            top_frame,
            text="Expense Tracker Pro",
            font=("Segoe UI", 20, "bold"),
            bg="#f4f6f8",
            fg="#1f2937"
        )
        title.grid(row=0, column=0, sticky="w", columnspan=4, pady=(0, 12))

        tk.Label(top_frame, text="Amount", bg="#f4f6f8").grid(row=1, column=0, sticky="w")
        tk.Label(top_frame, text="Category", bg="#f4f6f8").grid(row=1, column=1, sticky="w")
        tk.Label(top_frame, text="Date (YYYY-MM-DD)", bg="#f4f6f8").grid(row=1, column=2, sticky="w")
        tk.Label(top_frame, text="Payment Mode", bg="#f4f6f8").grid(row=1, column=3, sticky="w")

        self.amount_var = tk.StringVar()
        self.category_var = tk.StringVar(value=CATEGORIES[0])
        self.date_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        self.payment_var = tk.StringVar(value=PAYMENT_MODES[0])
        self.note_var = tk.StringVar()

        self.amount_entry = tk.Entry(top_frame, textvariable=self.amount_var, width=22)
        self.amount_entry.grid(row=2, column=0, padx=(0, 12), pady=(4, 10), sticky="we")

        self.category_combo = ttk.Combobox(
            top_frame, textvariable=self.category_var, values=CATEGORIES, state="readonly", width=20
        )
        self.category_combo.grid(row=2, column=1, padx=(0, 12), pady=(4, 10), sticky="we")

        self.date_entry = tk.Entry(top_frame, textvariable=self.date_var, width=22)
        self.date_entry.grid(row=2, column=2, padx=(0, 12), pady=(4, 10), sticky="we")

        self.payment_combo = ttk.Combobox(
            top_frame, textvariable=self.payment_var, values=PAYMENT_MODES, state="readonly", width=20
        )
        self.payment_combo.grid(row=2, column=3, pady=(4, 10), sticky="we")

        tk.Label(top_frame, text="Note", bg="#f4f6f8").grid(row=3, column=0, sticky="w", pady=(2, 0))
        self.note_entry = tk.Entry(top_frame, textvariable=self.note_var)
        self.note_entry.grid(row=4, column=0, columnspan=4, sticky="we", pady=(4, 12))

        btn_frame = tk.Frame(top_frame, bg="#f4f6f8")
        btn_frame.grid(row=5, column=0, columnspan=4, sticky="w")

        tk.Button(
            btn_frame, text="Add Expense", bg="#2563eb", fg="white",
            activebackground="#1d4ed8", activeforeground="white",
            command=self.add_expense
        ).pack(side="left", padx=(0, 8))

        tk.Button(
            btn_frame, text="Delete Selected", bg="#dc2626", fg="white",
            activebackground="#b91c1c", activeforeground="white",
            command=self.delete_selected
        ).pack(side="left", padx=(0, 8))

        tk.Button(
            btn_frame, text="Clear Fields", bg="#6b7280", fg="white",
            activebackground="#4b5563", activeforeground="white",
            command=self.clear_fields
        ).pack(side="left")

        summary_frame = tk.Frame(self.root, bg="#ffffff", padx=16, pady=12)
        summary_frame.pack(fill="x")

        self.total_label = tk.Label(
            summary_frame, text="Total Spent: ₹0.00",
            font=("Segoe UI", 12, "bold"), bg="#ffffff", fg="#111827"
        )
        self.total_label.pack(side="left")

        self.count_label = tk.Label(
            summary_frame, text="Entries: 0",
            font=("Segoe UI", 12), bg="#ffffff", fg="#374151"
        )
        self.count_label.pack(side="left", padx=20)

        table_frame = tk.Frame(self.root, padx=16, pady=8)
        table_frame.pack(fill="both", expand=True)

        columns = ("id", "amount", "category", "expense_date", "payment_mode", "note")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=16)

        self.tree.heading("id", text="ID")
        self.tree.heading("amount", text="Amount")
        self.tree.heading("category", text="Category")
        self.tree.heading("expense_date", text="Date")
        self.tree.heading("payment_mode", text="Mode")
        self.tree.heading("note", text="Note")

        self.tree.column("id", width=60, anchor="center")
        self.tree.column("amount", width=100, anchor="e")
        self.tree.column("category", width=120, anchor="w")
        self.tree.column("expense_date", width=110, anchor="center")
        self.tree.column("payment_mode", width=120, anchor="w")
        self.tree.column("note", width=320, anchor="w")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def validate_input(self):
        amount_text = self.amount_var.get().strip()
        category = self.category_var.get().strip()
        expense_date = self.date_var.get().strip()
        payment_mode = self.payment_var.get().strip()

        if not amount_text or not category or not expense_date or not payment_mode:
            messagebox.showerror("Missing Data", "Please fill in all required fields.")
            return None

        try:
            amount = float(amount_text)
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Amount", "Amount must be a positive number.")
            return None

        try:
            datetime.strptime(expense_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Invalid Date", "Date must be in YYYY-MM-DD format.")
            return None

        note = self.note_var.get().strip()
        return amount, category, expense_date, payment_mode, note

    def add_expense(self):
        data = self.validate_input()
        if not data:
            return

        amount, category, expense_date, payment_mode, note = data
        self.db.add_expense(amount, category, expense_date, payment_mode, note)
        self.refresh_table()
        self.clear_fields()
        messagebox.showinfo("Success", "Expense added successfully.")

    def delete_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select an expense to delete.")
            return

        item = self.tree.item(selected[0])
        expense_id = item["values"][0]

        confirm = messagebox.askyesno("Confirm Delete", "Delete selected expense?")
        if confirm:
            self.db.delete_expense(expense_id)
            self.refresh_table()

    def refresh_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        expenses = self.db.fetch_expenses()
        total = 0

        for row in expenses:
            expense_id, amount, category, expense_date, payment_mode, note = row
            total += amount
            self.tree.insert("", "end", values=(
                expense_id,
                f"₹{amount:.2f}",
                category,
                expense_date,
                payment_mode,
                note
            ))

        self.total_label.config(text=f"Total Spent: ₹{total:.2f}")
        self.count_label.config(text=f"Entries: {len(expenses)}")

    def clear_fields(self):
        self.amount_var.set("")
        self.category_var.set(CATEGORIES[0])
        self.date_var.set(datetime.now().strftime("%Y-%m-%d"))
        self.payment_var.set(PAYMENT_MODES[0])
        self.note_var.set("")

    def on_close(self):
        self.db.close()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTrackerApp(root)
    root.mainloop()