import os
from functools import wraps

from flask import Flask, redirect, render_template, request, session, url_for, flash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-me")

# Usuário de demonstração
DEMO_USER = {"email": "demo@finapp.com", "password": "demo123", "name": "Demo"}

TRANSACTIONS = [
    {"date": "10/12", "desc": "Salário", "category": "Receita", "value": 8500.00},
    {"date": "09/12", "desc": "Aluguel", "category": "Moradia", "value": -2200.00},
    {"date": "08/12", "desc": "Supermercado", "category": "Alimentação", "value": -640.35},
    {"date": "06/12", "desc": "Dividendos", "category": "Investimentos", "value": 312.80},
    {"date": "05/12", "desc": "Streaming", "category": "Lazer", "value": -39.90},
]


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)

    return wrapped


@app.route("/")
def landing():
    return render_template("landing.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if email == DEMO_USER["email"] and password == DEMO_USER["password"]:
            session["user"] = DEMO_USER["name"]
            return redirect(url_for("dashboard"))
        flash("E-mail ou senha inválidos.")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("landing"))


@app.route("/dashboard")
@login_required
def dashboard():
    income = sum(t["value"] for t in TRANSACTIONS if t["value"] > 0)
    expenses = -sum(t["value"] for t in TRANSACTIONS if t["value"] < 0)
    return render_template(
        "dashboard.html",
        user=session["user"],
        balance=12480.55,
        income=income,
        expenses=expenses,
        transactions=TRANSACTIONS,
    )


if __name__ == "__main__":
    app.run(debug=True)
