from fastapi import FastAPI, Depends, HTTPException

app = FastAPI()


# ─────────────────────────────────────────────
# BASE DE DATOS SIMULADA
# ─────────────────────────────────────────────
usuarios_db = {
    1: {"nombre": "Ana", "rol": "admin"},
    2: {"nombre": "Luis", "rol": "usuario"},
}

productos_db = {
    1: {"nombre": "Laptop", "precio": 999.99},
    2: {"nombre": "Ratón", "precio": 19.99},
}


# ─────────────────────────────────────────────
# DEPENDENCIA 1: Simula una conexión a base de datos
# En un caso real aquí abrirías/cerrarías la conexión real.
# FastAPI la inyectará automáticamente en cada endpoint que la necesite.
# ─────────────────────────────────────────────
def obtener_db():
    print("Abriendo conexión a la base de datos...")
    db = {"usuarios": usuarios_db, "productos": productos_db}
    yield db  # yield permite ejecutar código de limpieza después del endpoint
    print("Cerrando conexión a la base de datos...")


# ─────────────────────────────────────────────
# DEPENDENCIA 2: Simula verificación de un token de acceso
# En un caso real se verificaría un JWT o sesión.
# ─────────────────────────────────────────────
def verificar_token(token: str):
    if token != "secreto123":
        raise HTTPException(status_code=401, detail="Token inválido")
    return token


# ─────────────────────────────────────────────
# DEPENDENCIA 3: Verifica que el usuario es admin
# Depende a su vez de verificar_token (dependencia anidada)
# ─────────────────────────────────────────────
def solo_admin(token: str = Depends(verificar_token)):
    # Simulamos que solo el token "secreto123" pertenece a un admin
    return {"rol": "admin", "token": token}


# ─────────────────────────────────────────────
# ENDPOINTS
# Cada uno declara las dependencias que necesita con Depends()
# FastAPI se encarga de ejecutarlas e inyectar el resultado
# ─────────────────────────────────────────────

# Endpoint público: solo necesita la conexión a la base de datos
@app.get("/usuarios/{usuario_id}")
def obtener_usuario(usuario_id: int, db=Depends(obtener_db)):
    usuario = db["usuarios"].get(usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario


# Endpoint protegido: necesita la base de datos Y verificación de token
@app.get("/productos/{producto_id}")
def obtener_producto(producto_id: int, db=Depends(obtener_db), token=Depends(verificar_token)):
    producto = db["productos"].get(producto_id)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto


# Endpoint solo para admins: usa la dependencia anidada solo_admin
# que internamente ya llama a verificar_token
@app.delete("/productos/{producto_id}")
def eliminar_producto(producto_id: int, admin=Depends(solo_admin), db=Depends(obtener_db)):
    if producto_id not in db["productos"]:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    del db["productos"][producto_id]
    return {"mensaje": f"Producto {producto_id} eliminado correctamente"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

"""
    
Puntos clave del ejemplo:
--> Depends() le dice a FastAPI "antes de ejecutar este endpoint, ejecuta esta función e inyecta su resultado". 
    No se llama a la dependencia manualmente, FastAPI lo hace en su lugar.
--> yield en obtener_db permite ejecutar código de limpieza después de que el endpoint termina, ideal para cerrar conexiones.
--> Dependencias anidadas: solo_admin depende de verificar_token. FastAPI resuelve automáticamente toda la cadena de 
    dependencias en el orden correcto.
--> Reutilización: si mañana se cambia cómo funciona la conexión a la base de datos, solo se debe modificar obtener_db y 
    todos los endpoints se actualizan automáticamente.
    
"""