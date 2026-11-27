# Sol y Luna

Aplicación móvil para consultar y dar seguimiento a solicitudes de cuidado. Una interfaz administrativa permite revisar solicitudes y consultar registros de auditoría. Ambas interfaces consumen servicios mediante contratos HTTP.

```mermaid
flowchart LR
    M["Aplicación móvil"] --> S["Servicios"]
    W["Panel administrativo"] --> S
```

| Componente | Función |
|---|---|
| Aplicación móvil | Separa el estado de sesión de las consultas de solicitudes, perfiles y notificaciones. |
| Panel administrativo | Organiza las consultas de solicitudes, catálogos y auditoría. |
| Servicios | Exponen contratos HTTP para ambas interfaces. |

```mermaid
sequenceDiagram
    actor U as Persona usuaria
    participant M as Aplicación móvil
    participant S as Servicios
    U->>M: Consultar solicitud
    M->>S: Consultar por HTTP
    S-->>M: Datos de la solicitud
    M-->>U: Mostrar resultado
```

La secuencia ilustra la consulta. La disponibilidad y el rendimiento en producción requieren mediciones propias.
