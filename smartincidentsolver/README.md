# SmartIncidentSolver

Exploración histórica de IA para reutilizar procedimientos documentados al diagnosticar incidentes recurrentes. El material disponible describe esa experiencia. La arquitectura y las pruebas de abajo son una propuesta con datos ficticios.

## Arquitectura de referencia para una reproducción

Cada componente conserva la referencia al procedimiento para que una persona pueda revisar de dónde sale la sugerencia.

| Componente | Entrada y salida | Responsabilidad |
|---|---|---|
| Ingesta | Procedimiento aprobado → fragmentos con identificador, revisión y sección | Mantener la referencia a la fuente y excluir documentos fuera del corpus. |
| Recuperador | Consulta normalizada → fragmentos y referencias ordenados por relevancia | Buscar evidencia en el corpus. Puede usar búsqueda léxica o un índice vectorial según la evaluación. |
| Generador | Consulta y fragmentos → borrador con referencias | Formular pasos de diagnóstico con la evidencia disponible. |
| Validador de referencias | Borrador y fragmentos recuperados → respuesta revisable o abstención | Rechazar referencias que estén fuera del conjunto recuperado. La validez de una referencia y el respaldo de una afirmación se comprueban por separado. |
| Revisión humana | Respuesta o abstención → siguiente acción de diagnóstico | Revisar la sugerencia antes de actuar sobre el incidente. |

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
| El borrador cita una fuente desconocida | El validador rechaza la referencia. | Tasa de rechazo en casos con referencias no recuperadas. |

Las notas históricas sustentan el relato de la exploración. Para atribuir estos componentes a la implementación original harían falta artefactos de ingesta, consulta al índice y conexión entre la recuperación y la generación.
