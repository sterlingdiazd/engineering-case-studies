# AIJobHunt

AIJobHunt reúne en un mismo flujo tareas que suelen repetirse en cada búsqueda de empleo. El sistema encuentra ofertas, ayuda a evaluar su encaje con un perfil, prepara información para la postulación y registra el resultado. La automatización usa Python y Playwright para interactuar con formularios web y modelos de IA para asistir en la preparación del contenido.

## Flujo de trabajo

```mermaid
flowchart LR
    A["Ofertas encontradas"] --> B["Evaluar encaje con el perfil"]
    B --> C["Preparar información"]
    C --> D["Revisar la postulación"]
    D --> E["Intentar el envío"]
    E --> F{"¿Hay evidencia de confirmación?"}
    F -- Sí --> G["Registrar confirmación"]
    F -- Pendiente --> H["Registrar intento pendiente"]
```

## Ejemplo ilustrativo

Una persona busca puestos de ingeniería de datos. El sistema registra una oferta, compara los requisitos con el perfil y prepara los datos que el formulario solicita. La persona revisa las respuestas antes de enviarlas. Si después del intento falta una confirmación, el seguimiento conserva el estado pendiente. Si se verifica un comprobante, el estado cambia a confirmado.

| Estado | Evidencia |
|---|---|
| Detectada | Referencia de una oferta encontrada. |
| Preparada | Datos y respuestas listos para revisar. |
| Pendiente | Se intentó el envío y todavía falta corroborarlo. |
| Confirmada | Existe evidencia atribuible a esa postulación. |

El caso muestra la separación entre preparación, revisión, envío y confirmación. El ejemplo usa información ficticia. El ahorro de tiempo y la tasa de confirmación requerirían una medición con una muestra y una línea base explícitas.
