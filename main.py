import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import database


# ---------------- DATABASE INITIALIZATION ----------------

database.create_table()


# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("Personal Expense Tracker")
root.geometry("1100x800")
root.minsize(950, 700)
root.configure(bg="#F1F5F9")


# ---------------- HEADER ----------------

header = tk.Frame(root, bg="#1E293B", height=80)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="PERSONAL EXPENSE TRACKER",
    font=("Arial", 23, "bold"),
    bg="#1E293B",
    fg="white"
).pack(expand=True)


# ---------------- DASHBOARD ----------------

dashboard = tk.Frame(root, bg="#F1F5F9")
dashboard.pack(fill="x", padx=30, pady=15)

card = tk.Frame(
    dashboard,
    bg="#2563EB",
    width=350,
    height=110
)

card.pack(side="left", padx=10)
card.pack_propagate(False)

tk.Label(
    card,
    text="TOTAL EXPENSE",
    font=("Arial", 14, "bold"),
    bg="#2563EB",
    fg="white"
).pack(pady=10)

total_label = tk.Label(
    card,
    text="₹ 0.00",
    font=("Arial", 25, "bold"),
    bg="#2563EB",
    fg="white"
)

total_label.pack()


# ---------------- ADD EXPENSE FORM ----------------

form = tk.LabelFrame(
    root,
    text=" Add New Expense ",
    font=("Arial", 14, "bold"),
    bg="white",
    padx=20,
    pady=15
)

form.pack(fill="x", padx=35, pady=10)


# Expense Name

tk.Label(
    form,
    text="Expense Name",
    bg="white",
    font=("Arial", 11)
).grid(row=0, column=0, padx=10, pady=12)

name_entry = tk.Entry(
    form,
    width=25,
    font=("Arial", 11)
)

name_entry.grid(row=0, column=1, padx=10, pady=12)


# Amount

tk.Label(
    form,
    text="Amount (₹)",
    bg="white",
    font=("Arial", 11)
).grid(row=0, column=2, padx=10, pady=12)

amount_entry = tk.Entry(
    form,
    width=25,
    font=("Arial", 11)
)

amount_entry.grid(row=0, column=3, padx=10, pady=12)


# Category

tk.Label(
    form,
    text="Category",
    bg="white",
    font=("Arial", 11)
).grid(row=1, column=0, padx=10, pady=12)

category_box = ttk.Combobox(
    form,
    values=[
        "Food",
        "Travel",
        "Shopping",
        "Education",
        "Bills",
        "Health",
        "Entertainment",
        "Other"
    ],
    state="readonly",
    width=22,
    font=("Arial", 11)
)

category_box.grid(row=1, column=1, padx=10, pady=12)
category_box.set("Food")


# Date

tk.Label(
    form,
    text="Date (DD-MM-YYYY)",
    bg="white",
    font=("Arial", 11)
).grid(row=1, column=2, padx=10, pady=12)

date_entry = tk.Entry(
    form,
    width=25,
    font=("Arial", 11)
)

date_entry.grid(row=1, column=3, padx=10, pady=12)

date_entry.insert(
    0,
    datetime.now().strftime("%d-%m-%Y")
)


# ---------------- EXPENSE TABLE ----------------

table_frame = tk.LabelFrame(
    root,
    text=" Expense History ",
    font=("Arial", 14, "bold"),
    bg="white",
    padx=15,
    pady=15
)

table_frame.pack(
    fill="both",
    expand=True,
    padx=35,
    pady=10
)

columns = ("ID", "Name", "Amount", "Category", "Date")

expense_table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=8,
    selectmode="extended"
)

for col in columns:

    expense_table.heading(col, text=col)

    expense_table.column(
        col,
        width=180,
        anchor="center"
    )

expense_table.pack(
    fill="both",
    expand=True
)


# ---------------- UPDATE TOTAL ----------------

def update_total():

    data = database.get_expenses()

    total = sum(float(row[2]) for row in data)

    total_label.config(
        text=f"₹ {total:.2f}"
    )


# ---------------- LOAD EXPENSES ----------------

def load_expenses():

    for item in expense_table.get_children():
        expense_table.delete(item)

    data = database.get_expenses()

    for row in data:

        expense_table.insert(
            "",
            "end",
            values=(
                row[0],
                row[1],
                f"₹ {float(row[2]):.2f}",
                row[3],
                row[4]
            )
        )

    update_total()


# ---------------- SAVE EXPENSE ----------------

def save_expense():

    name = name_entry.get().strip()
    amount = amount_entry.get().strip()
    category = category_box.get()
    date = date_entry.get().strip()

    if not name or not amount or not category or not date:

        messagebox.showwarning(
            "Warning",
            "Please fill all fields!"
        )

        return

    try:

        amount = float(amount)

        if amount <= 0:
            raise ValueError

    except ValueError:

        messagebox.showerror(
            "Invalid Amount",
            "Please enter a valid amount greater than zero!"
        )

        return

    try:

        datetime.strptime(date, "%d-%m-%Y")

    except ValueError:

        messagebox.showerror(
            "Invalid Date",
            "Enter date in DD-MM-YYYY format!"
        )

        return

    try:

        database.add_expense_db(
            name,
            amount,
            category,
            date
        )

        messagebox.showinfo(
            "Success",
            "Expense Saved Successfully!"
        )

        name_entry.delete(0, tk.END)
        amount_entry.delete(0, tk.END)

        category_box.set("Food")

        date_entry.delete(0, tk.END)

        date_entry.insert(
            0,
            datetime.now().strftime("%d-%m-%Y")
        )

        load_expenses()

    except Exception as error:

        messagebox.showerror(
            "Database Error",
            str(error)
        )


# ---------------- DELETE EXPENSE ----------------

def delete_expense():

    selected = expense_table.selection()

    if not selected:

        messagebox.showwarning(
            "Warning",
            "Please select an expense from the table!"
        )

        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete selected expense?"
    )

    if confirm:

        try:

            for item in selected:

                values = expense_table.item(item, "values")

                expense_id = int(values[0])

                database.delete_expense_db(expense_id)

            load_expenses()

            messagebox.showinfo(
                "Success",
                "Expense Deleted Successfully!"
            )

        except Exception as error:

            messagebox.showerror(
                "Delete Error",
                str(error)
            )
            # ---------------- UPDATE EXPENSE ----------------

selected_expense_id = None


def select_expense(event):

    global selected_expense_id

    selected = expense_table.selection()

    if not selected:
        return

    values = expense_table.item(selected[0], "values")

    selected_expense_id = int(values[0])

    name_entry.delete(0, tk.END)
    name_entry.insert(0, values[1])

    amount_entry.delete(0, tk.END)
    amount_entry.insert(0, str(values[2]).replace("₹ ", ""))

    category_box.set(values[3])

    date_entry.delete(0, tk.END)
    date_entry.insert(0, values[4])


expense_table.bind("<<TreeviewSelect>>", select_expense)


def update_expense():

    global selected_expense_id

    if selected_expense_id is None:

        messagebox.showwarning(
            "Warning",
            "Please select an expense first!"
        )

        return

    name = name_entry.get().strip()
    amount = amount_entry.get().strip()
    category = category_box.get()
    date = date_entry.get().strip()

    if not name or not amount or not category or not date:

        messagebox.showwarning(
            "Warning",
            "Please fill all fields!"
        )

        return

    try:

        amount = float(amount)

        if amount <= 0:
            raise ValueError

    except ValueError:

        messagebox.showerror(
            "Invalid Amount",
            "Enter a valid amount!"
        )

        return

    try:

        datetime.strptime(date, "%d-%m-%Y")

    except ValueError:

        messagebox.showerror(
            "Invalid Date",
            "Enter date in DD-MM-YYYY format!"
        )

        return

    confirm = messagebox.askyesno(
        "Confirm Update",
        "Are you sure you want to update this expense?"
    )

    if confirm:

        try:

            database.update_expense_db(
                selected_expense_id,
                name,
                amount,
                category,
                date
            )

            messagebox.showinfo(
                "Success",
                "Expense Updated Successfully!"
            )

            selected_expense_id = None

            name_entry.delete(0, tk.END)
            amount_entry.delete(0, tk.END)

            category_box.set("Food")

            date_entry.delete(0, tk.END)
            date_entry.insert(
                0,
                datetime.now().strftime("%d-%m-%Y")
            )

            load_expenses()

        except Exception as error:

            messagebox.showerror(
                "Update Error",
                str(error)
            )


# ---------------- BUTTON SECTION ----------------

button_frame = tk.Frame(
    form,
    bg="white"
)

button_frame.grid(
    row=2,
    column=0,
    columnspan=4,
    pady=15
)


# SAVE BUTTON

save_button = tk.Button(
    button_frame,
    text="SAVE EXPENSE",
    command=save_expense,
    bg="#2563EB",
    fg="white",
    font=("Arial", 12, "bold"),
    width=20,
    pady=10,
    cursor="hand2"
)

save_button.pack(side="left", padx=15)


# DELETE BUTTON

delete_button = tk.Button(
    button_frame,
    text="DELETE EXPENSE",
    command=delete_expense,
    bg="#DC2626",
    fg="white",
    font=("Arial", 12, "bold"),
    width=20,
    pady=10,
    cursor="hand2"
)

delete_button.pack(side="left", padx=15)

# UPDATE BUTTON

update_button = tk.Button(
    button_frame,
    text="UPDATE EXPENSE",
    command=update_expense,
    bg="#16A34A",
    fg="white",
    font=("Arial", 12, "bold"),
    width=20,
    pady=10,
    cursor="hand2"
)

update_button.pack(side="left", padx=15)

# ---------------- START APPLICATION ----------------

try:

    load_expenses()

except Exception as error:

    messagebox.showerror(
        "Database Error",
        str(error)
    )

root.mainloop()