# fastapi-gestion-tareas

Proyecto SENA (ADSO) para el desarrollo de una API RESTful con FastAPI que permite administrar **Usuarios**, **Tareas** y **Actividades**, evolucionando en tres versiones:

1. **Rama `main`** – Conceptualización y documentación del proyecto.
2. **Rama `v-memoria`** – Primera versión funcional de la API usando estructuras en memoria (listas/diccionarios) con FastAPI y Pydantic.
3. **Rama `v-postgres`** – Migración de la persistencia a una base de datos PostgreSQL real, usando SQLModel/SQLAlchemy e inyección de dependencias.

## Proceso de desarrollo

### Actividad 1 — Conceptualización y Documentación (`main`)
- Se definió el modelo de datos a partir del anexo técnico: tres entidades relacionadas (`Usuario` → `Tarea` → `Actividad`).
- Se diseñó el Diagrama de Entidad-Relación (ver `docs/MER.md`).
- Se configuró `.gitignore` para excluir entornos virtuales y archivos de configuración local.
- Se definieron las dependencias iniciales en `requirements.txt`.

## Cómo ejecutar el proyecto

\`\`\`bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
\`\`\`

La documentación interactiva estará disponible en `http://127.0.0.1:8000/docs`.

### Actividad 2 — Versión 1: Persistencia en Memoria (`v-memoria`)
- Se implementó la API con FastAPI, simulando las tablas `usuarios`, `tareas` y `actividades` mediante listas globales en Python.
- Se crearon esquemas de Pydantic (`app/schemas.py`) para validar la creación y respuesta de cada entidad.
- Se valida que el `correo` de cada usuario sea único.
- Endpoints implementados:
  - `POST /usuarios/` y `GET /usuarios/`
  - `POST /tareas/` y `GET /tareas/` (valida que el `usuario_id` exista)
  - `POST /tareas/{tarea_id}/actividades/` (valida que la tarea exista)
  - `PUT /actividades/{actividad_id}` (alterna el estado `completada`)

### Actividad 3 — Versión 2: Migración a PostgreSQL (`v-postgres`)
- Se reemplazó la simulación en memoria por modelos persistentes en PostgreSQL, usando SQLModel (`app/models.py`).
- Las relaciones `Usuario → Tarea` y `Tarea → Actividad` se implementaron con `Field(foreign_key=...)` y `Relationship`, dejando la integridad referencial a cargo de la base de datos (llaves foráneas nativas).
- El correo del usuario es único a nivel de base de datos (`Field(unique=True)`).
- La conexión se configura mediante una variable de entorno `DATABASE_URL` en un archivo `.env` (no versionado).
- Se implementó `get_session` en `app/database.py`, inyectado con `Depends` en cada endpoint para abrir y cerrar la sesión automáticamente.
- Se agregó el endpoint `GET /usuarios/{usuario_id}`, que muestra el usuario junto con su lista de tareas.

## Configuración de la base de datos

1. Crear una base de datos en PostgreSQL:
```sql
   CREATE DATABASE gestion_tareas;
```
2. Crear un archivo `.env` en la raíz del proyecto con:
DATABASE_URL=postgresql://postgres:1947@localhost:5432/gestion_tareas

3. Al ejecutar `uvicorn app.main:app --reload`, las tablas se crean automáticamente si no existen.