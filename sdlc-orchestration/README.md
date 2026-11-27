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

| Necesidad | Mecanismo y evidencia |
|---|---|
| Delegar con claridad | Cada tarea identifica su alcance, criterios y artefactos requeridos. El registro permite rastrear el retorno hasta la asignación. |
| Coordinar trabajo simultáneo | Los espacios de Git separan los cambios. La reclamación temporal de un recurso exclusivo permite observar quién lo utiliza y cuándo se puede recuperar. |
| Comprobar una corrección | Los resultados son comparables entre la base y el cambio propuesto. Una prueba puntual acredita ese comportamiento. La validación de un recorrido completo requiere evidencia del recorrido. |
| Evitar aprobar un cambio distinto | La revisión vincula el dictamen al conjunto de cambios exacto. Si cambia la propuesta, la aprobación previa deja de aplicar. |
| Acotar fallos repetidos | Los límites de reintentos, orientación y carga controlan el trabajo. Según la configuración, algunos límites generan avisos y otros detienen la ejecución. |
| Aprender de defectos | Una retrospectiva puede convertir un fallo observado en un criterio que se revise en cambios futuros. |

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

La demostración usa datos ficticios para reproducir una aprobación aplicable y los rechazos por cambio posterior, evidencia parcial, autorrevisión o dictamen desfavorable. El resultado ilustra esos controles. Su aplicación al flujo completo depende del entorno y de los controles activados en cada proyecto.

[Ver la demostración](../demo/)
