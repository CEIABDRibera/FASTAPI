# GESTIÓN USUARIOS

from fastapi import APIRouter, Depends
from app.schemas import User
from app.db.database import get_db
from sqlalchemy.orm import Session
from app.db import models

usuarios = []

router = APIRouter(
    prefix="/usuario",
    tags=["usuarios"],
    responses={404: {"description": "Not found"}},
)

# PRIMERO RUTAS ESPECIFICAS, LUEGO RUTAS CON PARAMETROS
@router.get("/lista") # consulta todos los usuarios
def obtener_usuarios():
    return usuarios
# def obtener_usuarios(db: Session = Depends(get_db)):
#      return db.query(models.User).all()

@router.post('/crear_usuario')
def crear_usuario(usuario:User):
    usuario = usuario.dict()
    usuarios.append(usuario)
    # print(usuario)
    # print(usuario.dict()) # transforma el objeto en diccionario
    # return True
    return{"respuesta":"Usuario creado correctamente"}


@router.post("/{id}") # consultar usuario por id
def obtener_usuario(id:int):
    for usuario in usuarios:
        if usuario["id"] == id:
            return {"usuario":usuario}
    return {"respuesta":"Usuario no encontrado"}



@router.delete('/borrar_usuario/{id}')
def borrar_usuario(id:int):
    for usuario in usuarios:
        if usuario["id"] == id:
            usuarios.remove(usuario)  # ojo. La lista se modifica y elimina el usuario. Usamos el "valor" de la lista.
            return {"respuesta":"Usuario borrado correctamente"}
    return {"respuesta":"Usuario no encontrado"}


@router.put('/actualizar_usuario/{id}')
def actualizar_usuario(id:int, usuarioUpdate:User):
    for usuario in usuarios:
        if usuario["id"] == id:
            usuario["nombre"]= usuarioUpdate.nombre
            usuario["apellido"]= usuarioUpdate.apellido
            usuario["direccion"]= usuarioUpdate.direccion
            usuario["telefono"]= usuarioUpdate.telefono
            return {"respuesta":"Usuario actualizado correctamente"}
        return {"respuesta":"Usuario no encontrado"}
