from fastapi import FastAPI, HTTPException, Depends
from sqlmodel import Session, select

from app.database import crear_tablas, get_session
from app.models import Usuario, Tarea, Actividad
from app.schemas import (
    UsuarioCreate, UsuarioResponse, UsuarioConTareas,
    TareaCreate, TareaResponse,
    ActividadCreate, ActividadResponse,
)

app = FastAPI(title="Gestión de Tareas y Actividades")


@app.on_event("startup")
def on_startup():
    crear_tablas()


#Endpoints: Usuarios
@app.post("/usuarios/", response_model=UsuarioResponse)
def crear_usuario(usuario: UsuarioCreate, session: Session = Depends(get_session)):
    existente = session.exec(
        select(Usuario).where(Usuario.correo == usuario.correo)
    ).first()
    if existente:
        raise HTTPException(status_code=400, detail="El correo ya está registrado")

    nuevo_usuario = Usuario(**usuario.model_dump())
    session.add(nuevo_usuario)
    session.commit()
    session.refresh(nuevo_usuario)
    return nuevo_usuario


@app.get("/usuarios/", response_model=list[UsuarioResponse])
def listar_usuarios(session: Session = Depends(get_session)):
    return session.exec(select(Usuario)).all()


@app.get("/usuarios/{usuario_id}", response_model=UsuarioConTareas)
def obtener_usuario(usuario_id: int, session: Session = Depends(get_session)):
    usuario = session.get(Usuario, usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="El usuario indicado no existe")
    return usuario


#Endpoints: Tareas
@app.post("/tareas/", response_model=TareaResponse)
def crear_tarea(tarea: TareaCreate, session: Session = Depends(get_session)):
    usuario = session.get(Usuario, tarea.usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="El usuario indicado no existe")

    nueva_tarea = Tarea(**tarea.model_dump())
    session.add(nueva_tarea)
    session.commit()
    session.refresh(nueva_tarea)
    return nueva_tarea


@app.get("/tareas/", response_model=list[TareaResponse])
def listar_tareas(session: Session = Depends(get_session)):
    return session.exec(select(Tarea)).all()


#Endpoints: Actividades
@app.post("/tareas/{tarea_id}/actividades/", response_model=ActividadResponse)
def crear_actividad(tarea_id: int, actividad: ActividadCreate, session: Session = Depends(get_session)):
    tarea = session.get(Tarea, tarea_id)
    if not tarea:
        raise HTTPException(status_code=404, detail="La tarea indicada no existe")

    nueva_actividad = Actividad(**actividad.model_dump(), tarea_id=tarea_id)
    session.add(nueva_actividad)
    session.commit()
    session.refresh(nueva_actividad)
    return nueva_actividad


@app.put("/actividades/{actividad_id}", response_model=ActividadResponse)
def cambiar_estado_actividad(actividad_id: int, session: Session = Depends(get_session)):
    actividad = session.get(Actividad, actividad_id)
    if not actividad:
        raise HTTPException(status_code=404, detail="La actividad indicada no existe")

    actividad.completada = not actividad.completada
    session.add(actividad)
    session.commit()
    session.refresh(actividad)
    return actividad