# SDLC Orchestration

Diseñé un plugin para coordinar el desarrollo asistido por agentes y comprobar la evidencia de cada cambio antes de integrarlo. Un coordinador divide la solicitud en tareas con dependencias y criterios de aceptación. Cada especialista trabaja en un espacio separado y registra sus resultados. Un revisor independiente evalúa el cambio y la compuerta verifica que el dictamen siga siendo aplicable.

## Arquitectura

```mermaid
flowchart LR
    A["Configuración y políticas"] --> B["Coordinación y asignación"]
    B --> C["Ejecución aislada"]
    C --> D["Registro de cambios y pruebas"]
    D --> E["Revisión independiente"]
    E --> F["Compuerta de integración"]
```

## Catálogo funcional

Las capacidades descritas proceden de la revisión técnica del plugin. Los resultados de ejecución públicos corresponden a la demostración sintética. La instalación, la configuración y la integración con el host determinan qué controles se aplican en cada proyecto.

| Área | Qué hace el plugin | Qué se puede inspeccionar y dónde termina la evidencia |
|---|---|---|
| Instalación | Propone la configuración a partir del stack detectado. Tras confirmarla, instala políticas, plantillas, validadores y controles de Git, e inicializa el estado. La instalación se puede repetir. | Configuración propuesta, archivos suministrados y comprobaciones del entorno. La habilitación efectiva se verifica en cada consumidor. |
| Actualización e integridad | Actualiza la capa gestionada conservando el estado del proyecto. Las versiones y huellas de archivos ayudan a identificar divergencias. Las mejoras locales se revisan y concilian explícitamente antes de reaplicar la distribución. | Comparación entre la distribución y la instalación, más diagnóstico del entorno. La cobertura de los controles depende de la ruta que los invoque. |
| Contexto por proyecto | La configuración declara repositorios, rama de integración, stack y rutas. El coordinador transmite los datos pertinentes a cada especialista. Los mecanismos de inicio y reanudación pueden recuperar contexto acotado. | Un brief vinculado a su configuración y a los resultados previos de la iniciativa. |
| Ciclo de la iniciativa | Ordena arquitectura, implementación, revisión, preparación operativa y documentación según el alcance. Registra tareas, dependencias, ramas y responsables. | Estado del flujo y transiciones respaldadas por resultados. Un validador comprueba preparación y consistencia de los paquetes. |
| Contratos de trabajo | El paquete especifica criterios, artefactos y archivos asignados. El retorno declara resultados, fallos, reintentos y comprobaciones pendientes. | Un retorno completo y uno devuelto por falta de evidencia. La revisión de contenido complementa la validación de estructura. |
| Aislamiento y recursos | El trabajo se separa mediante espacios de Git y asignaciones de sesión. Los recursos exclusivos pueden reclamarse temporalmente y recuperarse al expirar la reclamación. Hay comprobaciones para detectar recursos pendientes de liberar. | Pruebas de conflicto, expiración y recuperación. El aislamiento del sistema operativo depende del entorno. |
| Evidencia de pruebas | Relaciona casos y resultados con el cambio revisado. Puede comprobar que una regresión falla en la base y pasa tras la corrección, y evaluar mutaciones acotadas al cambio. | Plan de pruebas, comparación antes y después y registro de ejecución. Una prueba puntual acredita el comportamiento probado. La evidencia del recorrido completo requiere comprobar dicho recorrido. |
| Revisión independiente | Un revisor separado del ejecutor examina el cambio con la rúbrica y los criterios aplicables. El dictamen se vincula a la base, la revisión propuesta y el conjunto de cambios. | El registro conserva la ronda y la decisión. La compuerta exige un dictamen aplicable y favorable en la ruta donde esté habilitada. |
| Reparación acotada | Registra rondas y limita reintentos. Si un fallo se repite, el flujo puede exigir un enfoque revisado o detenerse para escalar. | Historial de rondas, decisiones y justificación de la siguiente corrección. |
| Protección operativa | Los controles pueden limitar exploración repetitiva, aplicar políticas sobre operaciones de Git y restringir rutas sensibles. La admisión de trabajo concurrente puede considerar carga y recursos. | Resultados de admisión o denegación y configuración aplicada. El alcance se limita a las operaciones cubiertas por los controles instalados. |
| Telemetría | Registra eventos de sesión, ejecución y revisión para asociar trabajo y resultados. La contabilidad de consumo puede alimentar presupuestos configurados para avisar o detener. | Registros de tiempo, uso y decisiones disponibles según el host y la configuración. La captura depende de los eventos que se instrumenten. |
| Coordinación durable | Conserva asignaciones en una cola, reclama cada elemento durante un plazo y recibe un acuse idempotente. El adaptador del host invoca al agente. | El estado permite revisar expiraciones y reintentos. La repetición del acuse conserva el resultado registrado. |
| Aprendizaje | Las retrospectivas y la revisión pueden convertir un defecto observado en un criterio provisional. La curación permite activarlo, exigirlo o retirarlo de revisiones futuras. | Una trayectoria desde el hallazgo hasta el criterio. El aprendizaje automático de recetas de trabajo es un diseño adicional pendiente de validación. |

## Revisión de un cambio

```mermaid
sequenceDiagram
    participant E as Especialista
    participant R as Revisor independiente
    participant G as Compuerta
    E->>R: Entrega el cambio y los resultados
    R->>G: Registra el dictamen para ese cambio
    alt Aprobación aplicable
        G-->>E: Permite integrar
    else Cambio distinto o evidencia insuficiente
        G-->>E: Detiene la integración
    end
```

## Recuperación de una tarea

```mermaid
stateDiagram-v2
    [*] --> Pendiente
    Pendiente --> EnCurso: Reclamación temporal
    EnCurso --> Pendiente: Reclamación expirada
    EnCurso --> Completa: Resultado aceptado
    Completa --> Completa: Acuse repetido
```

La cola conserva las asignaciones cuando se interrumpe un proceso. Una reclamación vencida puede dar lugar a otro intento. Un acuse repetido conserva el resultado ya registrado.

La demostración usa datos ficticios para reproducir una aprobación aplicable y los rechazos por cambio posterior, evidencia parcial, autorrevisión o dictamen desfavorable. El resultado acredita el ejemplo sintético. La validación integral de un consumidor requiere ejecutar su flujo con los controles y el host que utiliza.

[Ver la demostración](../demo/)
