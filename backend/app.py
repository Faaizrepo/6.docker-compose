from flask import Flask
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="db",
    user="root",
    password="root",
    database="appdb"
)

@app.route("/")
def home():
    return "Backend is connected to MySQL successfully!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
