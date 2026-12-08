from fastapi import FastAPI
from client import Client
from fastapi import HTTPException
import sqlite3

app = FastAPI()

clients = [
    {
        "id": 1,
        "name": "Carlos",
        "email": "carlos@email.com"
    },
    {
        "id": 2,
        "name": "Ana",
        "email": "ana@email.com"
    }
]
@app.get("/clients")
def get_clients():

    conn = sqlite3.connect("practica.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.execute("SELECT * FROM clients")
    rows = cursor.fetchall() # Obtener todas las filas del conjunto de resultados

    result = []

    for row in rows:
        result.append(dict(row))

    conn.close()
    return result

@app.post("/clients", status_code=201)
def create_client(client: Client):

    conn = sqlite3.connect("practica.db")
    cursor = conn.execute("INSERT INTO clients (name, email) VALUES (?, ?)", (client.name, client.email)) # Ejecutamos la consulta de inserción
    new_id = cursor.lastrowid # Obtenemos el ID del nuevo cliente insertado
    conn.commit()

    client.id = new_id
    conn.close()
    return client

@app.get("/clients/{id}")
def show_client(id: int):
   
    conn = sqlite3.connect("practica.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.execute("SELECT * FROM clients where id = ?", (id,))
    row = cursor.fetchone() # Obtenemos la primera fila del conjunto de resultados
    conn.close()

    if row is None:
        raise HTTPException(status_code=404, detail="Client not found")
    return dict(row)

