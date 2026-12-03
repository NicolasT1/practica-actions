# api.py - Bonus: consumir una API REST (tema del PDF de APIs) desde GitHub Actions
# Solo usa la libreria estandar de Python, no hay que instalar nada.
import json
import os
import urllib.request

BASE = "https://jsonplaceholder.typicode.com"   # API REST publica de prueba


def peticion(metodo, ruta, cuerpo=None):
    datos = json.dumps(cuerpo).encode() if cuerpo else None
    req = urllib.request.Request(BASE + ruta, data=datos, method=metodo)
    req.add_header("Content-Type", "application/json")          # encabezado de entidad
    token = os.getenv("API_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")      # autenticacion al portador
    with urllib.request.urlopen(req) as resp:
        print(f"{metodo} {ruta} -> codigo HTTP {resp.status}")
        return json.loads(resp.read())


if __name__ == "__main__":
    post = peticion("GET", "/posts/1")                            # GET  = Read   -> 200
    print("Titulo:", post["title"])

    nuevo = peticion("POST", "/posts", {"title": "Hola", "userId": 1})  # POST = Create -> 201
    print("Creado con id:", nuevo["id"])

    peticion("PATCH", "/posts/1", {"title": "Editado"})          # PATCH = actualizacion parcial
    peticion("DELETE", "/posts/1")                                # DELETE = eliminar
