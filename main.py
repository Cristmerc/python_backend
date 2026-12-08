from fastapi import FastAPI
from client import Client
from fastapi import HTTPException

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Mi primera API con Python"}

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
    return clients

@app.post("/clients", status_code=201)
def create_client(client: Client):

    clients.append(client.model_dump())
    return client

@app.get("/clients/{id}")
def show_client(id: int):
    for client in clients:
        
        if client["id"] == id:
            return client
    raise HTTPException(status_code=404, detail="Client not found")

