
from flask import Flask, request, jsonify
import sqlite3
import os

app = Flask(__name__)

# Database location
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "expense_tracker.db")


# Connect to database
def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# Create database table automatically
def create_database():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# Validate expense information
def validate_data(data):
    if not isinstance(data, dict):
        return "Please provide valid JSON data."

    required_fields = ["title", "amount", "category", "date"]

    for field in required_fields:
        if field not in data or data[field] is None:
            return field + " is required."

    if not isinstance(data["title"], str) or not data["title"].strip():
        return "Title must be a non-empty string."

    if not isinstance(data["category"], str) or not data["category"].strip():
        return "Category must be a non-empty string."

    try:
        amount = float(data["amount"])
        if amount <= 0:
            return "Amount must be greater than zero."
    except (ValueError, TypeError):
        return "Amount must be a valid number."

    if not isinstance(data["date"], str) or not data["date"].strip():
        return "Please provide a valid date."

    return None


# HOME API
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to Expense Tracker API",
        "status": "API is running successfully"
    })


# CREATE - Add expense
@app.route("/expenses", methods=["POST"])
def add_expense():

    data = request.get_json(silent=True)
    error = validate_data(data)

    if error:
        return jsonify({"error": error}), 400

    connection = get_db_connection()

    cursor = connection.execute("""
        INSERT INTO expenses (title, amount, category, date)
        VALUES (?, ?, ?, ?)
    """, (
        data["title"].strip(),
        float(data["amount"]),
        data["category"].strip(),
        data["date"].strip()
    ))

    expense_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return jsonify({
        "message": "Expense added successfully!",
        "expense_id": expense_id
    }), 201


# READ - View all expenses
@app.route("/expenses", methods=["GET"])
def get_expenses():

    connection = get_db_connection()

    expenses = connection.execute(
        "SELECT * FROM expenses ORDER BY id"
    ).fetchall()

    connection.close()

    return jsonify([dict(expense) for expense in expenses])


# READ - View one expense
@app.route("/expenses/<int:expense_id>", methods=["GET"])
def get_expense(expense_id):

    connection = get_db_connection()

    expense = connection.execute(
        "SELECT * FROM expenses WHERE id = ?",
        (expense_id,)
    ).fetchone()

    connection.close()

    if expense is None:
        return jsonify({"error": "Expense not found"}), 404

    return jsonify(dict(expense))


# UPDATE - Modify expense
@app.route("/expenses/<int:expense_id>", methods=["PUT"])
def update_expense(expense_id):

    data = request.get_json(silent=True)
    error = validate_data(data)

    if error:
        return jsonify({"error": error}), 400

    connection = get_db_connection()

    cursor = connection.execute("""
        UPDATE expenses
        SET title = ?, amount = ?, category = ?, date = ?
        WHERE id = ?
    """, (
        data["title"].strip(),
        float(data["amount"]),
        data["category"].strip(),
        data["date"].strip(),
        expense_id
    ))

    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Expense not found"}), 404

    return jsonify({
        "message": "Expense updated successfully!"
    })


# DELETE - Remove expense
@app.route("/expenses/<int:expense_id>", methods=["DELETE"])
def delete_expense(expense_id):

    connection = get_db_connection()

    cursor = connection.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Expense not found"}), 404

    return jsonify({
        "message": "Expense deleted successfully!"
    })


# Start application
if __name__ == "__main__":

    create_database()

    print("Expense Tracker API Started!")
    print("Database is ready!")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )
