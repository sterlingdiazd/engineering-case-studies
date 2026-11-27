# AIJobHunt

## Propósito

AIJobHunt reúne las tareas repetitivas de una búsqueda de empleo, desde encontrar ofertas hasta dar seguimiento a una postulación. Ayuda a la persona a priorizar oportunidades y revisar la información antes de enviarla.

## Capacidades

| Capacidad | Qué permite evaluar |
|---|---|
| Descubrimiento y priorización | Encontrar oportunidades y comparar los requisitos de una oferta con el perfil. |
| Preparación asistida | Preparar respuestas y documentos para revisión de la persona. |
| Postulación supervisada | Asistir con formularios y adjuntos en recorridos compatibles, con intervención humana cuando el trámite lo requiere. |
| Verificación y seguimiento | Conservar un registro de la oportunidad y distinguir una postulación preparada, un intento y una confirmación verificable. |

## Flujo ilustrativo

```mermaid
flowchart LR
    A["Oferta encontrada"] --> B["Evaluación y preparación"]
    B --> C["Revisión y postulación"]
    C --> D{"¿Hay confirmación?"}
    D -->|Sí| E["Confirmada"]
    D -->|Pendiente| F["Intento pendiente"]
```

En un ejemplo ficticio, la persona revisa la candidatura y autoriza el intento. Si después falta un comprobante que se pueda atribuir a esa candidatura, el seguimiento la conserva como pendiente. Un comprobante válido permite actualizarla a confirmada.

## Evidencia y alcance

El recorrido está respaldado por la implementación revisada. La cobertura de formularios y confirmaciones varía según la plataforma. El ejemplo explica cómo se evita sobrecontar postulaciones y usa datos ficticios. La tasa de confirmación y el ahorro de tiempo requieren una medición específica.
