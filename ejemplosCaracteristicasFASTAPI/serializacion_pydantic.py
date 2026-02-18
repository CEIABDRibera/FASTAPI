from pydantic import BaseModel

class Usuario(BaseModel):
    nombre: str
    edad: int
    email: str

usuario = Usuario(nombre="Ana", edad=30, email="ana@email.com")

# Esto lanza un error porque "treinta" no es un int
# usuario = Usuario(nombre="Ana", edad="treinta", email="ana@email.com")


# Serializar a diccionario
# print(usuario.dict()) # v.1
print(usuario.model_dump()) # v.2
# {'nombre': 'Ana', 'edad': 30, 'email': 'ana@email.com'}

# Serializar a JSON
print(usuario.model_dump_json())
# '{"nombre":"Ana","edad":30,"email":"ana@email.com"}'

# Deserializar desde un diccionario
datos = {"nombre": "Luis", "edad": "25", "email": "luis@email.com"}
usuario2 = Usuario.model_validate(datos)
print(usuario2)
# nombre='Luis' edad=25 email='luis@email.com'  ← "25" se convirtió a 25