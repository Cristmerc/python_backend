from fastapi import FastAPI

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

@app.post()