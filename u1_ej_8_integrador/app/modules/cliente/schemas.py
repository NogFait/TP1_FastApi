from pydantic import BaseModel, Field
from typing import Optional

class ClienteBase(BaseModel):
    nombre: str = Field(..., example="Juan Perez", min_length=2)
    email: str = Field(..., pattern=r"^\S+@\S+\.\S+$", example="juan@example.com")
    edad: int = Field(..., ge=18, example=25)
    ingresos: float = Field(..., ge=0, example=1500.50)
    activo: bool = True

class ClienteCreate(ClienteBase):
    pass

class ClienteUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=2)
    email: Optional[str] = Field(None, pattern=r"^\S+@\S+\.\S+$")
    edad: Optional[int] = Field(None, ge=18)
    ingresos: Optional[float] = Field(None, ge=0)
    activo: Optional[bool] = None

class ClienteRead(ClienteBase):
    id: int

class ClienteCreditoResponse(BaseModel):
    aprobado: bool
    limite_credito: float
    mensaje: str