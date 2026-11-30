
from flask import Flask, render_template, request, redirect, abort
import sqlite3
from pathlib import Path
from decimal import Decimal, InvalidOperation
from datetime import date

app = Flask(__name__)

DATABASE = Path(__file__).with_name("expenses.db")

# Create the database
def init_db():
    with sqlite3.connect(DATABASE) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL,
                amount INTEGER NOT NULL CHECK(amount > 0),
                category TEXT NOT NULL,
                date TEXT NOT NULL
            )
        """)

init_db()

# Display expenses and calculate total
@app.route("/")
def index():
    with sqlite3.connect(DATABASE) as conn:
        conn.row_factory = sqlite3.Row

        expenses = conn.execute(
            "SELECT * FROM expenses ORDER BY date DESC, id DESC"
        ).fetchall()

        total = sum(expense["amount"] for expense in expenses)

    return render_template(
        "index.html",
        expenses=expenses,
        total=total / 100
    )

# Add a new expense
@app.route("/add", methods=["POST"])
def add():
    description = request.form.get("description", "").strip()
    category = request.form.get("category", "")
    expense_date = request.form.get("date", "")

    categories = [
        "Food", "Transportation", "Housing",
        "Education", "Entertainment", "Other"
    ]

    # Validate the form data
    try:
        amount = Decimal(request.form.get("amount", ""))
        if not amount.is_finite() or not 0 < amount <= 1000000:
            abort(400, "Invalid amount")

        cents = amount * 100

        if cents != cents.to_integral_value():
            abort(400, "Invalid amount")

        date.fromisoformat(expense_date)

    except (InvalidOperation, ValueError):
        abort(400, "Invalid expense information")

    if not description or category not in categories:
        abort(400, "Invalid expense information")

    # Save the expense using a parameterized query
    with sqlite3.connect(DATABASE) as conn:
        conn.execute(
            """
            INSERT INTO expenses
            (description, amount, category, date)
            VALUES (?, ?, ?, ?)
            """,
            (description, int(cents), category, expense_date)
        )

    return redirect("/")

# Delete an expense
@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    with sqlite3.connect(DATABASE) as conn:
        conn.execute(
            "DELETE FROM expenses WHERE id = ?",
            (id,)
        )

    return redirect("/")

# Start the application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
