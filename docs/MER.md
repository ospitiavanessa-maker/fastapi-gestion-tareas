# Diagrama de Entidad-Relación (MER)

```mermaid
erDiagram
    USUARIO ||--o{ TAREA : "crea"
    TAREA ||--o{ ACTIVIDAD : "contiene"

    USUARIO {
        int id PK
        string nombre
        string correo UK
    }

    TAREA {
        int id PK
        string nombre
        string descripcion
        string estado
        float porcentaje_avance
        date fecha_inicio
        date fecha_final
        int usuario_id FK
    }

    ACTIVIDAD {
        int id PK
        string nombre
        string descripcion
        string estado
        date fecha
        boolean completada
        int tarea_id FK
    }
```

## Descripción de relaciones

- **Usuario → Tarea**: relación 1 a N. Un usuario puede crear varias tareas; cada tarea pertenece a un solo usuario (`usuario_id`).
- **Tarea → Actividad**: relación 1 a N. Una tarea puede tener varias actividades; cada actividad pertenece a una sola tarea (`tarea_id`).
- `correo` en `Usuario` debe ser único.
- El endpoint de detalle de usuario debe mostrar el usuario junto con la lista de sus tareas.