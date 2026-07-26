from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional


#Usuario
class UsuarioCreate(BaseModel):
    nombre: str
    correo: EmailStr


class UsuarioResponse(BaseModel):
    id: int
    nombre: str
    correo: EmailStr


#Tarea
class TareaCreate(BaseModel):
    nombre: str
    descripcion: str
    estado: str
    porcentaje_avance: float
    fecha_inicio: date
    fecha_final: date
    usuario_id: int


class TareaResponse(BaseModel):
    id: int
    nombre: str
    descripcion: str
    estado: str
    porcentaje_avance: float
    fecha_inicio: date
    fecha_final: date
    usuario_id: int


#Actividad
class ActividadCreate(BaseModel):
    nombre: str
    descripcion: str
    estado: str
    fecha: date
    completada: bool = False


class ActividadResponse(BaseModel):
    id: int
    nombre: str
    descripcion: str
    estado: str
    fecha: date
    completada: bool
    tarea_id: int