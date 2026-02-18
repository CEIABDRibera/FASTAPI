from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# 1. Definimos el modelo de datos
class Producto(BaseModel):
    nombre: str
    precio: float
    stock: int

# 2. Lo usamos como parámetro en el endpoint
@app.post("/productos")
def crear_producto(producto: Producto):
    return {
        "mensaje": f"Producto '{producto.nombre}' creado correctamente",
        "precio": producto.precio,
        "stock": producto.stock
    }

"""

Cuando se hace una petición POST a /productos con este JSON:

{
    "nombre": "Monitor 27 pulgadas",
    "precio": 500.00,
    "stock": 10
}

FastAPI automáticamente:

1. Lee el cuerpo de la solicitud (el JSON)
2. Valida que los datos coincidan con el modelo (tipos correctos, campos requeridos, etc.)
3. Convierte los datos al modelo Pydantic, dándote acceso a producto.nombre, producto.precio, etc.
4. Documenta el endpoint automáticamente en /docs

Si se envían datos incorrectos, como "precio": "caro", 
FastAPI responde automáticamente con un error 422 Unprocessable Entity 
sin que tengas que escribir ninguna validación manual.

"""