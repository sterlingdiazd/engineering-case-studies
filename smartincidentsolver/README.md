# SmartIncidentSolver

Exploración histórica de IA para reutilizar procedimientos documentados al diagnosticar incidentes recurrentes. El material disponible describe esa experiencia. La arquitectura y las pruebas de abajo son una propuesta con datos ficticios.

## Capacidades descritas en el material histórico

| Capacidad descrita | Qué se puede sostener | Qué falta para validarla |
|---|---|---|
| Asistencia a incidentes recurrentes | Las notas del autor describen un trabajo orientado a agilizar el diagnóstico de problemas técnicos comunes. | Un recorrido ejecutado que muestre desde la entrada del incidente hasta la sugerencia presentada. |
| Uso de información de referencia | Las notas describen el uso de información almacenada junto con un modelo para aportar contexto al diagnóstico. | Evidencia del índice, la consulta, los fragmentos recuperados y su inclusión en la entrada del modelo. |
| Reutilización de procedimientos por tipo de incidente | El material histórico plantea reglas o instrucciones reutilizables para problemas conocidos. | Los contratos de entrada, ejemplos de clasificación y evidencia de cómo se seleccionaba la instrucción. |
| Supervisión de acciones sugeridas | Hay referencias históricas a revisión humana de instrucciones generadas. | Evidencia de que la autorización se comprobaba antes de ejecutar una acción. |
| Efecto en tiempo y calidad de resolución | Los relatos atribuyen beneficios a la herramienta. | Línea base, muestra, definición de éxito y medición repetible. |

Las fuentes disponibles son notas del autor y descripciones posteriores. La revisión disponible no localizó una implementación ejecutable. La interfaz original, el proveedor de IA, el modelo, la integración con datos y el alcance de un despliegue quedan por confirmar.

## Arquitectura de referencia para una reproducción

Cada componente conserva la referencia al procedimiento para que una persona pueda revisar de dónde sale la sugerencia.

| Componente | Entrada y salida | Responsabilidad |
|---|---|---|
| Ingesta | Procedimiento aprobado → fragmentos con identificador, revisión y sección | Mantener la referencia a la fuente y excluir documentos fuera del corpus. |
| Recuperador | Consulta normalizada → fragmentos y referencias ordenados por relevancia | Buscar evidencia en el corpus. Puede usar búsqueda léxica o un índice vectorial según la evaluación. |
| Generador | Consulta y fragmentos → borrador con referencias | Formular pasos de diagnóstico con la evidencia disponible. |
| Validador de referencias | Borrador y fragmentos recuperados → respuesta revisable o abstención | Rechazar referencias que estén fuera del conjunto recuperado. La validez de una referencia y el respaldo de una afirmación se comprueban por separado. |
| Revisión humana | Respuesta o abstención → siguiente acción de diagnóstico | Revisar la sugerencia antes de actuar sobre el incidente. |

### Ciclo del conocimiento

```mermaid
flowchart LR
    A["Procedimiento aprobado"] --> B["Dividir en secciones con referencias"]
    B --> C["Indexar revisión vigente"]
    C --> D["Recuperar por síntoma"]
    E["Nueva revisión del procedimiento"] --> C
    C --> F["Excluir versiones retiradas"]
```

Un caso ficticio de sincronización se describiría por síntoma, componente afectado y observaciones. Si dos procedimientos vigentes apuntan a causas distintas, la salida explicaría qué comprobación permite distinguirlas. Solo los procedimientos con una revisión aprobada pueden aparecer como evidencia en esta propuesta.

### Secuencia de consulta y revisión

```mermaid
sequenceDiagram
    actor O as Operador
    participant R as Recuperador
    participant I as Índice del corpus
    participant G as Generador
    participant V as Validador de referencias
    O->>R: Consultar por el síntoma
    R->>I: Buscar fragmentos autorizados
    I-->>R: Fragmentos con identificador y revisión
    alt Evidencia suficiente
        R->>G: Consulta y fragmentos
        R->>V: Fragmentos recuperados y referencias permitidas
        G->>V: Borrador con referencias
        alt Referencias presentes en los fragmentos
            V-->>O: Borrador para revisión humana
        else Referencia ausente o desconocida
            V-->>O: Abstención con motivo
        end
    else Evidencia insuficiente
        R-->>O: Solicitud de contexto adicional
    end
```

### Evaluación prevista

| Escenario sintético | Resultado esperado | Medición |
|---|---|---|
| El corpus contiene el procedimiento aplicable | El recuperador encuentra la revisión esperada y el borrador enlaza la sección correcta. | Recuperación del fragmento esperado entre los primeros resultados y proporción de afirmaciones respaldadas. |
| La pregunta está fuera del corpus | El sistema pide contexto o se abstiene. | Tasa de abstención en consultas fuera de alcance. |
| Dos procedimientos vigentes sugieren causas distintas | El borrador explica la incertidumbre y pide la comprobación que distingue ambas hipótesis. | Proporción de casos ambiguos que solicitan evidencia adicional. |
| Se actualizó un procedimiento | La respuesta usa la revisión vigente y el sistema excluye la retirada. | Proporción de consultas con referencias vigentes. |
| El borrador cita una fuente desconocida | El validador rechaza la referencia. | Tasa de rechazo en casos con referencias no recuperadas. |

Las notas históricas sustentan el relato de la exploración. Para atribuir estos componentes a la implementación original harían falta artefactos de ingesta, consulta al índice y conexión entre la recuperación y la generación.
