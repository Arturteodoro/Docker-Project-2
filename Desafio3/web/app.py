from flask import Flask
import psycopg2
import redis

app = Flask(__name__)

# Configurações do banco e cache
DB_HOST = "db"
DB_NAME = "desafio3db"
DB_USER = "user"
DB_PASS = "password"

CACHE_HOST = "cache"

@app.route("/")
def index():
    # Conectar ao Redis
    r = redis.Redis(host=CACHE_HOST, port=6379)
    visitas = r.incr("visitas")

    # Conectar ao PostgreSQL
    conn = psycopg2.connect(
        host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASS
    )
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS usuarios (id SERIAL PRIMARY KEY, nome VARCHAR(50));")
    cur.execute("INSERT INTO usuarios (nome) VALUES ('Artur') ON CONFLICT DO NOTHING;")
    conn.commit()
    cur.execute("SELECT * FROM usuarios;")
    usuarios = cur.fetchall()
    cur.close()
    conn.close()

    return f"Visitas: {visitas} | Usuários: {usuarios}"