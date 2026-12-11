
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Restaurant</title>
        <style>
            body {
                font-family: Arial;
                background: #f5f5f5;
                text-align: center;
                margin: 0;
            }
            header {
                background: #222;
                color: white;
                padding: 25px;
            }
            .menu {
                background: white;
                margin: 20px auto;
                padding: 25px;
                max-width: 400px;
                border-radius: 12px;
            }
            button {
                background: #e65c00;
                color: white;
                padding: 12px 25px;
                border: none;
                border-radius: 6px;
            }
        </style>
    </head>
    <body>
        <header>
            <h1>My Restaurant</h1>
            <p>Delicious Food, Happy Moments!</p>
        </header>
        <div class="menu">
            <h2>Welcome to Our Restaurant</h2>
            <p>Fresh food made with love.</p>
            <h3>Our Menu</h3>
            <p>Chicken Biriyani - ₹180</p>
            <p>Veg Meals - ₹120</p>
            <p>Chicken Fried Rice - ₹150</p>
            <button>Explore Menu</button>
        </div>
    </body>
    </html>
    """)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
