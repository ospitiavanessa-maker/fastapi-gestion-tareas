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