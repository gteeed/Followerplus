from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>FOLLOWERPLUS</title>
        <style>
            body {
                background: #101827;
                color: white;
                font-family: Arial;
                text-align: center;
                padding: 40px 15px;
            }
            h1 { color: #38bdf8; font-size: 36px; }
            .card {
                background: #1e293b;
                padding: 25px;
                margin: 20px auto;
                border-radius: 15px;
                max-width: 400px;
            }
            button {
                background: #0284c7;
                color: white;
                border: 0;
                padding: 14px;
                border-radius: 9px;
                width: 100%;
                font-size: 16px;
                margin-top: 10px;
            }
        </style>
    </head>
    <body>
        <h1>FOLLOWERPLUS</h1>
        <p>Telegram Channel Promotion Platform</p>
        <div class="card">
            <h2>Mutual Promotion</h2>
            <p>Promote your Telegram channel</p>
            <button>Start</button>
        </div>
        <div class="card">
            <h2>Paid Advertising</h2>
            <p>Reach more Telegram users</p>
            <button>Start</button>
        </div>
        <div class="card">
            <h2>Statistics</h2>
            <p>Track your promotion</p>
            <button>View</button>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
