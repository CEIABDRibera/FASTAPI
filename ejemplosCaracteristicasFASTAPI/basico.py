from fastapi import FastAPI
from pydantic import BaseModel

# 1. Crear una instancia de la aplicación FastAPI
app = FastAPI()

# 2. Definir un modelo de datos con Pydantic
# Esto se usará para validar el cuerpo (body) de las peticiones.
class Item(BaseModel):
    name: str
    price: float
    is_offer: bool | None = None

# 3. Definir una operación de ruta (Endpoint) básica
@app.get("/")
def read_root():
    return {"Mensaje": "Hola Mundo, bienvenido a FastAPI"}

# 4. Endpoint con parámetros de ruta y consulta (Query params)
# 'item_id' se extrae de la URL. 'q' es un parámetro opcional de la consulta.
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id,
            "q": q}

# 5. Endpoint para actualizar datos (PUT) usando el modelo Pydantic
# FastAPI lee el JSON del cuerpo, lo valida contra el modelo Item y lo convierte a tipos Python.
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"item_name": item.name, "item_id": item_id, "price": item.price}

"""

Ejecutar el Servidor
Para correr la aplicación en modo desarrollo (con recarga automática si modificas el código), 
se usa el siguiente comando en el terminal:
         fastapi dev basico.py

"""

"""

Que hace este código:
• Validación automática: Si se intenta enviar un texto en lugar de un número para item_id, FastAPI generará un error 
         automáticamente indicando el problema,.
• Documentación interactiva: Una vez que el servidor esté corriendo (usualmente en http://127.0.0.1:8000), se puede visitar:
    ◦ Swagger UI: http://127.0.0.1:8000/docs – Para probar la API directamente desde el navegador.
    ◦ ReDoc: http://127.0.0.1:8000/redoc – Para una documentación alternativa.
• Tipado: Gracias a Pydantic, el editor de código te ofrecerá autocompletado para los atributos de item (como item.name) 
         dentro de la función update_item.

"""