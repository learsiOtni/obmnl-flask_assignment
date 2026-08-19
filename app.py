# Import libraries
from flask import Flask, request, url_for, redirect, render_template

# Instantiate Flask functionality
app = Flask(__name__)

# Sample data
transactions = [
    {'id': 1, 'date': '2023-06-01', 'amount': 100},
    {'id': 2, 'date': '2023-06-02', 'amount': -200},
    {'id': 3, 'date': '2023-06-03', 'amount': 300}
]

# Read operation
@app.route("/")
def get_transactions():
    return render_template("transactions.html", transactions=transactions)

# Create operation
@app.route("/add", methods=["GET", "POST"])
def add_transaction():
    if request.method == "POST":
        id = len(transactions) + 1
        date = request.form['date']
        amount = float(request.form['amount'])

        transactions.apend({
            'id': id,
            'date': date,
            'amount': amount
        })

        return redirect(url_for("get_transactions"))
    
    return render_template("form.html")

# Update operation
@app.route("/edit/<int:transaction_id>", methods=['GET', 'POST'])
def edit_transaction(transaction_id):
    active_transaction_id = ''

    for transaction in transactions:
        if transaction['id'] == transaction_id:
            active_transaction_id = transaction['id']
            break

    if (active_transaction_id == ''):
        return {"message": "Transaction not found"}, 404

    if request.method == 'POST':
        date = request.form['date']
        amount = float(request.form['amount'])

        transactions[active_transaction_id - 1]['date'] = date
        transactions[active_transaction_id - 1]['amount'] = amount
        return redirect(url_for("get_transactions"))

    return render_template(edit.html, transaction=transactions[active_transaction_id -1])

# Delete operation
@app.route("/delete/<int:transaction_id")
def delete_transaction(transaction_id):
    for transaction in transactions:
        if transaction['id'] == transaction_id:
            transactions.remove(transaction)
            return redirect(url_for("get_transactions"))
    
    return {"message": "Transaction not found"}, 404

# Run the Flask app
    