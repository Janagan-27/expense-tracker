
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

expenses = []

@app.route("/")
def home():

    total = sum(item["amount"] for item in expenses)

    return render_template(
        "index.html",
        expenses=expenses,
        total=total
    )


@app.route("/add", methods=["POST"])
def add_expense():

    name = request.form.get("name", "").strip()
    amount = request.form.get("amount", "")

    try:
        amount = float(amount)

        if name and amount > 0:
            expenses.append({
                "name": name,
                "amount": amount
            })

    except ValueError:
        pass

    return redirect(url_for("home"))


@app.route("/delete/<int:index>", methods=["POST"])
def delete_expense(index):

    if 0 <= index < len(expenses):
        expenses.pop(index)

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
