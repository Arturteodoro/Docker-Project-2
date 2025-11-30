from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/orders")
def get_orders():
    orders = [
        {"id": 101, "user_id": 1, "item": "Notebook"},
        {"id": 102, "user_id": 2, "item": "Smartphone"},
        {"id": 103, "user_id": 3, "item": "Livro"}
    ]
    return jsonify(orders)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
