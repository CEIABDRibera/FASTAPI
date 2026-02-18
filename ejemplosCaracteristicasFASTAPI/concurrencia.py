import asyncio
import time
from fastapi import FastAPI

app = FastAPI()


# ─────────────────────────────────────────────
# ENDPOINT ASÍNCRONO (async def)
# Ideal para operaciones I/O: llamadas a APIs externas,
# consultas a bases de datos asíncronas, lectura de archivos, etc.
# FastAPI lo ejecuta directamente en el event loop.
# ─────────────────────────────────────────────
@app.get("/asincrono")
async def endpoint_asincrono():
    print("Inicio tarea asíncrona")

    # Simula una espera I/O (ej: consulta a base de datos, llamada a API)
    # asyncio.sleep NO bloquea el servidor: mientras espera,
    # el event loop puede atender otras peticiones
    await asyncio.sleep(2)

    print("Fin tarea asíncrona")
    return {"mensaje": "Respuesta asíncrona tras 2 segundos"}


# ─────────────────────────────────────────────
# ENDPOINT SÍNCRONO (def normal)
# Útil cuando usas librerías que no soportan async,
# como algunas librerías de base de datos o de terceros.
# FastAPI lo ejecuta en un thread pool para no bloquear el servidor.
# ─────────────────────────────────────────────
@app.get("/sincrono")
def endpoint_sincrono():
    print("Inicio tarea síncrona")

    # Simula una operación bloqueante (ej: librería síncrona de terceros)
    # time.sleep SÍ bloquea el hilo, pero como FastAPI lo corre
    # en un thread pool, el servidor principal no se ve afectado
    time.sleep(2)

    print("Fin tarea síncrona")
    return {"mensaje": "Respuesta síncrona tras 2 segundos"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

"""

La diferencia clave es la siguiente:
-->async def con await asyncio.sleep → el hilo principal queda libre durante la espera. 
Si llegan 100 peticiones simultáneas, el servidor las gestiona todas sin problema porque no se bloquea.
--> def con time.sleep → bloquea el hilo en el que se ejecuta, pero FastAPI lo lanza en un thread pool (hilos separados), 
así que el servidor principal tampoco se bloquea y puede seguir atendiendo otras peticiones.
En resumen: es aconsejable usar async def siempre que se pueda, y reservar def normal para cuando sea necesario integrar 
librerías que no soporten programación asíncrona.(conectores de bbdd (MySQLdb, sqlite3, etc.), requests (peticiones HTTP), 
pandas, numpy, scikit-learn, tensorflow, pytorch, openpyxl, xlrd(Excel), Selenium, etc.),En todos estos casos, si se usan 
dentro de un endpoint FastAPI, lo correcto es definirlo con def normal en lugar de async def, y dejar que FastAPI los ejecute 
en su thread pool para no bloquear el servidor.

"""