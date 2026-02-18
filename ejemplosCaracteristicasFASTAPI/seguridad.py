from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel
import jwt # jwt = JSON Web Token. Esta librería nos permite generar y validar tokens JWT.

app = FastAPI()

SECRET_KEY = "mi_clave_secreta"
ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# Base de datos simulada
usuarios_db = {
    "ana": {"username": "ana", "password": "1234", "rol": "admin"}
}

class Usuario(BaseModel):
    username: str
    rol: str


# 1. Endpoint de login: recibe usuario y contraseña, devuelve un token JWT
@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    usuario = usuarios_db.get(form_data.username)

    if not usuario or usuario["password"] != form_data.password:
        raise HTTPException(status_code=400, detail="Credenciales incorrectas")

    token = jwt.encode({"sub": usuario["username"], "rol": usuario["rol"]}, SECRET_KEY, algorithm=ALGORITHM)
    return {"access_token": token, "token_type": "bearer"}


# 2. Dependencia: obtiene el usuario actual a partir del token
def obtener_usuario_actual(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return Usuario(username=payload["sub"], rol=payload["rol"])
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Token inválido")


# 3. Endpoint protegido: solo accesible con un token válido
@app.get("/perfil")
def ver_perfil(usuario: Usuario = Depends(obtener_usuario_actual)):
    return {"mensaje": f"Hola {usuario.username}", "rol": usuario.rol}

"""

El flujo es el siguiente:

1. El cliente llama a /login con usuario y contraseña y recibe un token JWT.
2. Para acceder a /perfil, debe enviar ese token en el header: Authorization: Bearer <token>.
3. FastAPI extrae el token, lo decodifica con obtener_usuario_actual y, si es válido, inyecta 
   el usuario directamente en la función, sin que tengas que hacer esa lógica manualmente en cada endpoint.

Si el token es inválido o no se envía, FastAPI responde automáticamente con un error 401 Unauthorized.

"""

# RENOMBRAR A main.py Y CAMBIAR DE UBICACIÓN, PARA PODER EJECUTAR.

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)