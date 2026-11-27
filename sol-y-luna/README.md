# Sol y Luna

## Propósito

Sol y Luna coordina solicitudes de cuidado entre clientes, personal de atención y administración. La aplicación móvil y el portal web ofrecen vistas según el rol y se conectan a servicios que mantienen el estado del trámite.

## Capacidades

| Capacidad | Qué permite evaluar |
|---|---|
| Solicitudes de cuidado | Crear o consultar una solicitud, revisar su detalle y seguir el estado de la atención. |
| Asignación y calendario | Coordinar quién prestará el servicio, responder a una asignación y consultar el calendario. |
| Pagos y comprobantes | Reportar un pago, revisar su estado y consultar comprobantes según el rol. |
| Operación administrativa | Gestionar solicitudes, asignaciones, turnos y nómina. Consultar acciones pendientes y registros de auditoría. |

## Flujo ilustrativo

```mermaid
flowchart LR
    A["Cliente presenta una solicitud"] --> B["Administración coordina la asignación"]
    B --> C["Personal de cuidado responde"]
    C --> D["Cada rol consulta el estado que le corresponde"]
```

En una solicitud ficticia, administración propone una asignación. La persona asignada responde desde el móvil y el estado queda disponible para seguimiento. Si la asignación se rechaza, el equipo puede revisar el motivo y coordinar otra.

## Evidencia y alcance

La revisión del código de la aplicación, el portal y los servicios respalda las funciones descritas. El ejemplo ilustra la coordinación por roles con datos ficticios. La disponibilidad y el rendimiento en un despliegue requieren comprobación en ese entorno.
