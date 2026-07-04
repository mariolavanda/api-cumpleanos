from pydantic import BaseModel, Field

class CumpleañosResponse(BaseModel):
    mensaje: str
    deseo: str

# Esta clase validará los datos que recibimos
class NombreValido(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=20)