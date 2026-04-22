# SISTEMA DE CITAS VETERINARIAS
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

DB = "citas.db"

def get_db_connection():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

# Crear BD automáticamente
def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS pacientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            mascota TEXT NOT NULL,
            propietario TEXT NOT NULL,
            especie TEXT,
            fecha TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# 📋 Agenda (Inicio)
@app.route("/")
def index():
    conn = get_db_connection()
    citas = conn.execute("SELECT * FROM pacientes").fetchall()
    conn.close()
    return render_template("index.html", citas=citas)

# ➕ Agregar cita
@app.route("/agregar", methods=("GET", "POST"))
def agregar():
    if request.method == "POST":
        mascota = request.form["mascota"]
        propietario = request.form["propietario"]
        especie = request.form["especie"]
        fecha = request.form["fecha"]

        conn = get_db_connection()
        conn.execute(
            "INSERT INTO pacientes (mascota, propietario, especie, fecha) VALUES (?, ?, ?, ?)",
            (mascota, propietario, especie, fecha)
        )
        conn.commit()
        conn.close()
        return redirect(url_for("index"))

    return render_template("agregar.html")

# ✏️ Editar cita
@app.route("/editar/<int:id>", methods=("GET", "POST"))
def editar(id):
    conn = get_db_connection()
    cita = conn.execute("SELECT * FROM pacientes WHERE id = ?", (id,)).fetchone()

    if request.method == "POST":
        mascota = request.form["mascota"]
        propietario = request.form["propietario"]
        especie = request.form["especie"]
        fecha = request.form["fecha"]

        conn.execute("""
            UPDATE pacientes
            SET mascota=?, propietario=?, especie=?, fecha=?
            WHERE id=?
        """, (mascota, propietario, especie, fecha, id))
        conn.commit()
        conn.close()
        return redirect(url_for("index"))

    conn.close()
    return render_template("editar.html", cita=cita)

# ❌ Eliminar cita
@app.route("/eliminar/<int:id>")
def eliminar(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM pacientes WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)