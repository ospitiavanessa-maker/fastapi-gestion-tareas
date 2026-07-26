from sqlmodel import SQLModel, Field, Relationship
from datetime import date
from typing import Optional


class Usuario(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    correo: str = Field(unique=True, index=True)

    tareas: list["Tarea"] = Relationship(back_populates="usuario")


class Tarea(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    descripcion: str
    estado: str
    porcentaje_avance: float
    fecha_inicio: date
    fecha_final: date
    usuario_id: int = Field(foreign_key="usuario.id")

    usuario: Optional[Usuario] = Relationship(back_populates="tareas")
    actividades: list["Actividad"] = Relationship(back_populates="tarea")


class Actividad(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    descripcion: str
    estado: str
    fecha: date
    completada: bool = False
    tarea_id: int = Field(foreign_key="tarea.id")

    tarea: Optional[Tarea] = Relationship(back_populates="actividades")