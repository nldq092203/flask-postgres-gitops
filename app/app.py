import os

from flask import Flask
import psycopg2

app = Flask(__name__)


def db_connect():
    host = os.getenv("POSTGRES_HOST", "postgres-service")
    db = os.getenv("POSTGRES_DB", "appdb")
    user = os.getenv("POSTGRES_USER", "app")
    password = os.getenv("POSTGRES_PASSWORD", "")

    return psycopg2.connect(host=host, dbname=db, user=user, password=password, connect_timeout=3)


@app.get("/")
def index():
    try:
        conn = db_connect()
        cur = conn.cursor()
        cur.execute("SELECT 1")
        cur.fetchone()
        cur.close()
        conn.close()
        return "✅ Flask OK — Connexion PostgreSQL OK\n"
    except Exception as exc:
        return f"❌ Erreur PostgreSQL: {exc}\n", 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
