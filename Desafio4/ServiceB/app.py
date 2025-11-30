from flask import Flask
import requests

app = Flask(__name__)

SERVICE_A_URL = "http://serviceA:5000/users"

@app.route("/info")
def get_info():
    try:
        response = requests.get(SERVICE_A_URL)
        users = response.json()
        result = []
        for u in users:
            result.append(f"Usuário {u['nome']} ativo desde {u['ativo_desde']}")
        return "<br>".join(result)
    except Exception as e:
        return f"Erro ao conectar ao Service A: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=6000)