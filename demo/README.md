# Demostración sintética de revisión de cambios

## Propósito

Ilustrar cómo un control de integración verifica que la aprobación y la evidencia sigan siendo aplicables al cambio que se intenta integrar.

## Flujo ilustrativo

Un equipo ficticio corrige un fallo al importar datos. Después de recibir una aprobación, modifica el cambio propuesto. La simulación muestra que la aprobación anterior queda desactualizada y debe revisarse la propuesta actual.

## Evidencia y alcance

| Escenario simulado | Resultado observado |
|---|---|
| La propuesta revisada conserva su aprobación y tiene evidencia suficiente. | Aceptada. |
| La propuesta se modifica después de aprobarse. | Detenida por revisión desactualizada. |
| La evidencia cubre solo una parte del recorrido necesario. | Detenida por cobertura insuficiente. |
| La misma persona ejecuta y revisa el cambio. | Detenida por falta de independencia. |
| La revisión resulta desfavorable. | Detenida por el resultado de la revisión. |

Los cinco resultados proceden de una simulación local con datos ficticios. La validación del plugin en un proyecto requiere probar los controles que ese entorno tiene habilitados.
