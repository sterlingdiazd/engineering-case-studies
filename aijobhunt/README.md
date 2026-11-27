# AIJobHunt

Automatiza tareas repetitivas de la búsqueda de empleo. Reúne ofertas, prioriza según el encaje con el perfil y prepara información para revisar antes de postularse. El seguimiento distingue el intento de envío de la confirmación.

```mermaid
flowchart LR
    A["Oferta"] --> B["Evaluar encaje"]
    B --> C["Preparar respuestas"]
    C --> D["Revisar y autorizar"]
    D --> E["Intentar envío"]
    E --> F["Buscar comprobante"]
```

| Componente | Función |
|---|---|
| Evaluación de perfil | Normaliza términos y compara señales de la oferta con el perfil. |
| Automatización web | Prepara el formulario y registra el resultado del intento. |
| Verificación | Busca un comprobante atribuible a la postulación. |
| Seguimiento | Conserva el estado pendiente mientras falte evidencia. |

```mermaid
stateDiagram-v2
    [*] --> Preparada
    Preparada --> Pendiente: Intento registrado
    Pendiente --> Confirmada: Comprobante correlacionado
```

Los diagramas ilustran el flujo. La tasa de confirmación y el ahorro de tiempo requieren mediciones propias.
