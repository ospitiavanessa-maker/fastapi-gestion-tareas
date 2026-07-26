from fastapi import FastAPI, HTTPException
from app.schemas import (
    UsuarioCreate, UsuarioResponse,
    TareaCreate, TareaResponse,
    ActividadCreate, ActividadResponse,
)

app = FastAPI(title="Gestión de Tareas y Actividades")

#"Base de datos" en memoria
usuarios_db: list[dict] = []
tareas_db: list[dict] = []
actividades_db: list[dict] = []

# Contadores simples para generar IDs
usuario_id_counter = 1
tarea_id_counter = 1
actividad_id_counter = 1


#Endpoints: Usuarios
@app.post("/usuarios/", response_model=UsuarioResponse)
def crear_usuario(usuario: UsuarioCreate):
    global usuario_id_counter

    # Validar que el correo sea único
    for u in usuarios_db:
        if u["correo"] == usuario.correo:
            raise HTTPException(status_code=400, detail="El correo ya está registrado")

    nuevo_usuario = usuario.model_dump()
    nuevo_usuario["id"] = usuario_id_counter
    usuarios_db.append(nuevo_usuario)
    usuario_id_counter += 1

    return nuevo_usuario


@app.get("/usuarios/", response_model=list[UsuarioResponse])
def listar_usuarios():
    return usuarios_db

#Endpoints: Tareas
@app.post("/tareas/", response_model=TareaResponse)
def crear_tarea(tarea: TareaCreate):
    global tarea_id_counter

    # Validar que el usuario_id exista
    usuario_existe = any(u["id"] == tarea.usuario_id for u in usuarios_db)
    if not usuario_existe:
        raise HTTPException(status_code=404, detail="El usuario indicado no existe")

    nueva_tarea = tarea.model_dump()
    nueva_tarea["id"] = tarea_id_counter
    tareas_db.append(nueva_tarea)
    tarea_id_counter += 1

    return nueva_tarea


@app.get("/tareas/", response_model=list[TareaResponse])
def listar_tareas():
    return tareas_db

#Endoints: Actividades
@app.post("/tareas/{tarea_id}/actividades/", response_model=ActividadResponse)
def crear_actividad(tarea_id: int, actividad: ActividadCreate):
    global actividad_id_counter

    # Validar que la tarea exista
    tarea_existe = any(t["id"] == tarea_id for t in tareas_db)
    if not tarea_existe:
        raise HTTPException(status_code=404, detail="La tarea indicada no existe")

    nueva_actividad = actividad.model_dump()
    nueva_actividad["id"] = actividad_id_counter
    nueva_actividad["tarea_id"] = tarea_id
    actividades_db.append(nueva_actividad)
    actividad_id_counter += 1

    return nueva_actividad


@app.put("/actividades/{actividad_id}", response_model=ActividadResponse)
def cambiar_estado_actividad(actividad_id: int):
    for actividad in actividades_db:
        if actividad["id"] == actividad_id:
            actividad["completada"] = not actividad["completada"]
            return actividad

    raise HTTPException(status_code=404, detail="La actividad indicada no existe")