from fastapi import FastAPI
import uvicorn
from app.routers import user
# from app.db.database import engine, Base
#
# def create_db_and_tables():
#     Base.metadata.create_all(bind=engine)
#
# create_db_and_tables()


app = FastAPI()
app.include_router(user.router)

# @app.get("/ruta1")
# def ruta1():
#     return {"mensaje":"Bienvenido a la ruta 1"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)