from flask import Flask, jsonify
import requests

app = Flask(__name__)

USERS_URL = "http://service_users:5001/users"
ORDERS_URL = "http://service_orders:5002/orders"

@app.route("/users")
def proxy_users():
    resp = requests.get(USERS_URL)
    return jsonify(resp.json())

@app.route("/orders")
def proxy_orders():
    resp = requests.get(ORDERS_URL)
    return jsonify(resp.json())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)