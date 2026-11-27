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

## Catálogo funcional

| Etapa | Entradas | Resultado y manejo de casos incompletos |
|---|---|---|
| Descubrir ofertas | Criterios de búsqueda, perfil y fuentes de empleo. | Candidatas con referencia de origen. La búsqueda puede derivar términos del perfil. |
| Admitir y consolidar | Referencia, identidad y publicación de la oferta. | La selección asistida unifica criterios de admisión y orden. Una fecha ausente, inválida o que solo indica actualización no acredita que la publicación sea reciente. |
| Evaluar encaje | Título, tecnologías, ubicación, nivel y perfil. | Puntaje reproducible y desglose de coincidencias y faltantes. Un título fuera del umbral queda fuera de la selección aunque el texto mencione tecnologías relevantes. |
| Preparar candidatura | Datos del perfil, descripción y requisitos del formulario. | Respuestas, currículo y carta preparados para revisión. La ayuda generativa complementa la evaluación basada en reglas. |
| Ejecutar el formulario | Datos aprobados, campos de la oferta y archivos de respaldo. | La automatización web contempla formularios de varios pasos y archivos adjuntos. Si hace falta intervención humana, el flujo asistido registra la entrega de la tarea a la persona. |
| Verificar envío | Identidad de la oferta y contexto del intento. | La verificación consulta comprobantes y busca una correspondencia con la postulación. La ausencia de evidencia conserva la distinción entre intento y confirmación. |
| Registrar resultados | Oferta, puntaje, método, estado y notas. | Registro persistente para consulta y seguimiento. El servicio de registro se separa del mecanismo de almacenamiento. |
| Coordinar campañas asistidas | Conjunto de candidatas y estado de ejecución. | Los expedientes de campaña organizan el trabajo previsto. La evidencia de ejecución determina qué acciones quedaron completadas. |

La arquitectura separa búsqueda y selección, preparación de documentos, automatización del navegador, comprobación externa y registro de estado. La cobertura efectiva depende de la plataforma y del acceso a sus formularios y confirmaciones.
