import sqlite3

def connect_db():
    return sqlite3.connect("expenses.db")


def create_table():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_expense_db(name, amount, category, date):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses (name, amount, category, date)
        VALUES (?, ?, ?, ?)
    """, (name, amount, category, date))

    conn.commit()
    conn.close()


def get_expenses():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses ORDER BY id DESC")

    data = cursor.fetchall()

    conn.close()

    return data


def delete_expense_db(expense_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    conn.commit()
    conn.close()


def update_expense_db(expense_id, name, amount, category, date):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE expenses
        SET name=?, amount=?, category=?, date=?
        WHERE id=?
    """, (name, amount, category, date, expense_id))

    conn.commit()
    conn.close()