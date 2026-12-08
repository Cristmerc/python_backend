import sqlite3

conn = sqlite3.connect("practica.db")

conn.row_factory = sqlite3.Row # Esto nos permite acceder a las columnas por su nombre.

cursor = conn.execute("SELECT * FROM clients")

rows = cursor.fetchall() # Obtener todas las filas del conjunto de resultados

clients = []
for row in rows:
    clients.append(dict(row)) #Convierte cada fila en un diccionario y la añáde a la lista de clientes.

conn.close() # Close the connection to the database

print(clients)