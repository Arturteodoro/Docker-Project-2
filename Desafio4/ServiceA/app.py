from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/users")
def get_users():
    users = [
        {"id": 1, "nome": "Artur", "ativo_desde": "2021-05-10"},
        {"id": 2, "nome": "Maria", "ativo_desde": "2022-01-20"},
        {"id": 3, "nome": "João", "ativo_desde": "2023-03-15"}
    ]
    return jsonify(users)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
