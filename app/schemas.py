from datetime import datetime
from typing import Optional
from pydantic import BaseModel


#User Model
class User(BaseModel):
    id:int
    nombre:str
    apellido:str
    direccion:Optional[str] = None
    telefono:Optional[int] = None
    fecha_creacion:datetime = datetime.now()