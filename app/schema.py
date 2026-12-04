from pydantic import BaseModel

class ProductoEntrada(BaseModel):
    nombre: str
    precio: float
    cantidad: int
