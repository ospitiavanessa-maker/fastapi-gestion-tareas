from pydantic import BaseModel
from datetime import date
from typing import Optional


#Usuario
class UsuarioCreate(BaseModel):
    nombre: str
    correo: str


class UsuarioResponse(BaseModel):
    id: int
    nombre: str
    correo: str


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


# Usuario junto con su lista de tareas (para el endpoint de detalle)
class UsuarioConTareas(UsuarioResponse):
    tareas: list[TareaResponse] = []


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