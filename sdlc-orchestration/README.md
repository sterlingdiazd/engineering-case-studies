# SDLC Orchestration

## Propósito

Diseñé un plugin para coordinar el desarrollo asistido por agentes y exigir evidencia antes de integrar un cambio. El problema que aborda es práctico: saber qué trabajo se hizo, qué se probó y a qué versión del cambio corresponde la aprobación.

## Capacidades

| Capacidad | Qué permite evaluar |
|---|---|
| Coordinación e integración por proyecto | Organizar una iniciativa en tareas con dependencias y criterios de aceptación. Cada especialista recibe el alcance de su trabajo. |
| Ejecución aislada | Trabajar en cambios separados, seguir sus resultados y recuperar tareas interrumpidas. |
| Evidencia de pruebas | Comprobar si una prueba cubre el cambio puntual o si hace falta probar el recorrido completo. |
| Revisión independiente | Evaluar la propuesta con un revisor distinto del ejecutor y verificar que la aprobación corresponda al cambio que se va a integrar. |
| Mejora del proceso | Registrar causas de fallos repetidos y convertir hallazgos en criterios que puedan aplicarse a trabajos futuros. |

## Flujo ilustrativo

```mermaid
flowchart LR
    A["Solicitud y criterios"] --> B["Coordinación y ejecución"]
    B --> C["Cambio y evidencia"]
    C --> D["Revisión independiente"]
    D --> E["Decisión de integración"]
```

Un equipo corrige un fallo ficticio en la importación de datos. La propuesta corregida obtiene una aprobación. Al modificarse después de la revisión, la nueva propuesta queda detenida hasta que se evalúe con su propia evidencia.

## Evidencia y alcance

La [demostración sintética](../demo/) documenta cinco resultados observados en una simulación local, incluido el rechazo de la aprobación desactualizada. El caso ilustra los controles de revisión. Para evaluar su aplicación en un equipo concreto, hace falta comprobarlos en el entorno y el flujo de ese equipo.
