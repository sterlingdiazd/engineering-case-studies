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

## Catálogo por rol y superficie

| Rol | Aplicación móvil | Portal web |
|---|---|---|
| Cliente | Consulta y detalle de solicitudes, perfil y notificaciones. El servicio móvil contempla reportar un pago y consultar su comprobante. | Creación y seguimiento de solicitudes de cuidado, cálculo de precio, cuenta y recuperación de acceso. |
| Personal de cuidado | Perfil, calendario de servicios y consulta de nómina. El servicio móvil ofrece aceptación y rechazo de asignaciones y consulta por intervalo. | La evidencia revisada muestra interfaces públicas, de cliente y administrativas. La operación de personal de cuidado se documenta en la aplicación móvil. |
| Administración | Vista de actividad y acciones pendientes, solicitudes y asignaciones, clientes, usuarios, cuentas, perfiles de cuidado, catálogos, turnos, notificaciones y auditoría. Incluye pantallas para facturas, pagos, recibos, notas de crédito, anulaciones, finanzas, nómina, ajustes y diagnósticos. | Indicadores y cola de acciones, administración de solicitudes, clientes, usuarios y perfiles de cuidado, catálogos de precios, turnos, nómina, notificaciones, reportes, configuración y auditoría. |

## Entradas, resultados y límites

| Flujo | Entrada | Resultado que puede inspeccionarse |
|---|---|---|
| Solicitar cuidado | Datos de la persona solicitante y de la prestación. | Solicitud y estado consultable. Las interfaces de detalle exponen el progreso que devuelve el servicio. |
| Asignar una prestación | Solicitud y perfil de cuidado elegible. | Asignación que se puede aceptar o rechazar en el flujo móvil. |
| Revisar precio y pago | Solicitud, precio calculado y comprobante, según el recorrido. | Verificación de discrepancias, registro de pago y acceso a comprobantes. El reconocimiento de texto en comprobantes es una evaluación integrada en el cliente, con estado de validación separado. |
| Coordinar turnos y nómina | Perfiles, períodos, servicios y ajustes. | Calendario y vistas de gestión para revisar períodos, ajustes y deducciones. |
| Supervisar operaciones | Solicitudes, cuentas y eventos del sistema. | Vistas de actividad, notificaciones, acciones pendientes, auditoría y reportes. |
| Gestionar acceso | Datos de autenticación y sesión. | Acceso a la superficie correspondiente al rol. Hay recorridos de cuenta y recuperación en el portal web. |

El catálogo describe pantallas, servicios y contratos disponibles en el código inspeccionado. La disponibilidad de cada función depende de la sesión, el rol y los servicios configurados.
