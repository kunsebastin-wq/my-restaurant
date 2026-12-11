
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("menu.html")

@app.route("/menu")
def menu():
    return render_template("menu.html")

@app.route("/orders")
def orders():
    return render_template("orders.html")

@app.route("/admin")
def admin():
    return render_template("admin.html")

@app.route("/billing")
def billing():
    return render_template("billing.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
