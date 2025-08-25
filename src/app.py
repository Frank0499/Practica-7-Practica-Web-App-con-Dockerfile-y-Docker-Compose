from flask import Flask
import os
import mysql.connector

app = Flask(__name__)

@app.route("/")
def hello():
    try:
        conn = mysql.connector.connect(
            host=os.getenv("MYSQL_HOST", "db"),
            user=os.getenv("MYSQL_USER", "root"),
            password=os.getenv("MYSQL_PASSWORD", "1234"),
            database=os.getenv("MYSQL_DATABASE", "hola_mundo")
        )
        cursor = conn.cursor()
        cursor.execute("SELECT NOW();")
        result = cursor.fetchone()
        return f"¡Hola Mundo! Conectado a la BD. Fecha/Hora: {result[0]}"
    except Exception as e:
        return f"Error de conexión: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
