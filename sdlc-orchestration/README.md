# SDLC Orchestration

Diseñé un plugin para organizar el desarrollo asistido por agentes y poder comprobar qué se hizo antes de integrar un cambio. El tech-lead descompone una solicitud en paquetes con dependencias, archivos asignados y criterios de aceptación. Cada especialista recibe la configuración pertinente del proyecto. El ejecutor aporta resultados y un juez independiente examina el cambio. La compuerta comprueba que el dictamen corresponda a la revisión exacta que se intenta integrar.

El caso describe la versión **1.17.0** del código de integración, revisión **87061ab8**. La versión instalada y los controles activados dependen de cada proyecto.

## Del encargo al cambio integrado

```mermaid
flowchart LR
    A["Solicitud y criterios de aceptación"] --> B["Tech-lead y paquetes de trabajo"]
    B --> C["Ejecución en un espacio aislado"]
    C --> D["Diff y registro de pruebas"]
    D --> E["Juez independiente"]
    E --> F{"Compuerta de integración"}
    F -->|Dictamen vigente para el diff| G["Integración"]
    F -->|Evidencia insuficiente o diff distinto| H["Reparación acotada"]
    H --> C
```

La configuración aporta los datos del repositorio. El plugin distribuye roles, políticas y validadores versionados. Los paquetes, dictámenes y registros de ejecución pertenecen al proyecto que realiza el trabajo. Así, una actualización del framework y el historial de una iniciativa tienen responsabilidades diferenciadas.

## Matriz de capacidades y evidencia

El entorno de revisión para las ocho filas es el árbol de integración 1.17.0 (87061ab8). «Verificado en código o pruebas» identifica el artefacto inspeccionado, y la comprobación ilustrativa describe el resultado esperado. La validación integral depende del host, la configuración y el proyecto consumidor.

| Requisito | Mecanismo | Base de evidencia y comprobación | Límite |
|---|---|---|---|
| Delegar con alcance verificable | Tech-lead, contratos de entrada y retorno y validación de preparación de paquetes. | Verificado en código o pruebas · definición del tech-lead y validador de preparación. Comprobación ilustrativa: verificar que un paquete sin artefactos requeridos no avanza. | Un retorno con estructura válida todavía requiere revisión de su contenido. |
| Conservar contexto y trazabilidad del proyecto | Configuración versionada, estado por proyecto y bitácora JSONL de coordinación entre sesiones. | Verificado en código o pruebas · `sdlc-coord` y ADR 0014. Comprobación ilustrativa: seguir una decisión desde el paquete hasta el registro de coordinación. | La cobertura depende de qué eventos registre el host. |
| Aislar cambios y coordinar recursos | Worktrees, identidad por slot y leases para recursos exclusivos. | Verificado en código o pruebas · `sdlc-lease` y ADR 0008–0013. Comprobación ilustrativa: dos sesiones reclaman el mismo recurso. Una mantiene el control hasta que lo libera o expira su lease. | El worktree separa espacios de Git. El aislamiento del sistema operativo depende del entorno. |
| Probar que se corrigió una regresión | Doctrina de pruebas, chequeo del plan, comparación antes y después, mutación acotada al diff y ledger de ejecución. | Verificado en código o pruebas · ADR 0015, `test-plan-check.py`, `test-fail-before-pass-after.py` y `test-diff-mutation.py`. Comprobación ilustrativa: la regresión falla en la base, pasa con el cambio y tiene un resultado vinculado a la ejecución. | El alcance de la conclusión corresponde a los casos ejecutados. |
| Evitar reutilizar una aprobación | Juez separado del autor y veredicto asociado a base, head y diff. | Verificado en código o pruebas · `kpi-veredicto.py` y `kpi-gate.sh`. Comprobación ilustrativa: alterar el diff tras una aprobación y comprobar que la aprobación anterior queda invalidada. | La protección depende de que la ruta de integración tenga la compuerta habilitada. |
| Acotar consumo y reprocesos | Presupuesto de orientación, admisión de agentes según carga y convergencia con rondas persistidas. | Verificado en código o pruebas · guardia de orientación, `agent-concurrency-gate.py` y guardia de convergencia. Comprobación ilustrativa: comprobar el efecto del límite y si el proyecto registra aviso o bloqueo. | La admisión de agentes de desarrollo mide un problema distinto de la capacidad de inferencia multiusuario. |
| Recuperar delegaciones interrumpidas | Cola persistente, reclamación con lease y acuse idempotente. | Verificado en código o pruebas · `tech-lead-callback-runner.py`. Comprobación ilustrativa: expirar una reclamación y repetir un acuse para comprobar la recuperación y el registro único. | El adaptador del host es quien ejecuta la invocación al agente. |
| Convertir defectos en criterios reutilizables | Captura de sesiones, retrospectivas y mantenimiento de criterios aprendidos. | Verificado en código o pruebas · `retro-distill-run.py` y ciclo de criterios. Comprobación ilustrativa: seguir un defecto, su corrección y la propuesta de un criterio. | El aprendizaje automático de recetas de prompts se documentó como plan y requiere validación propia. |

## Evolución desde octubre

- **5–8 de octubre.** Los documentos sobre la versión 1.15.17 identificaban la orquestación por fases, la revisión del diff, la captura de sesiones y la retrospectiva. El plan de recetas distinguía los componentes existentes del aprendizaje adicional aún propuesto.
- **13–19 de octubre.** El código de integración incorporó una cola durable y recuperación explícita de callbacks. Las rondas del juez se asociaron a veredictos persistidos. El documento del 14 de octubre dejaba pendiente la validación integral del flujo en ejecución.
- **Noviembre.** La fuente de integración añadió leases, diagnóstico del entorno y registro de coordinación entre sesiones. También incorporó la doctrina de pruebas y el ledger congelado de ejecución. Los ADR y las pruebas registran el alcance de esos cambios.

Fuentes históricas consultadas: *Plan de implementación integrado: aprendizaje de recetas de prompts en SDLC* (5 de octubre de 2026), *AI and Agentic Software — Forensic Inventory* (7 de octubre), la matriz de preparación de Empirical (8 de octubre) y *Claude Code agent flow: Knowledge summary and deterministic SDLC implementation plan* (14 de octubre).

## Ejemplo de lectura de una decisión

Una solicitud ficticia pide que un importador acepte una fecha antes rechazada. El paquete especifica la entrada, archivos asignados y salida esperada. El ejecutor registra la prueba fallida en la base y el resultado correcto con la reparación. El juez revisa ese diff y su evidencia. Si se edita el cambio después del dictamen, la compuerta exige otro dictamen para la nueva revisión. Si solo se ejecutó la prueba de esa entrada, el resultado puede respaldar la regresión concreta. Para afirmar que funciona todo el proceso de importación se necesita evidencia adicional del recorrido completo.

[Ejecutar la demostración sintética](../demo/)

**Verificado en ejecución, entorno sintético local.** `python3 demo/verificar.py` aceptó el cambio revisado y rechazó el dictamen antiguo, la evidencia parcial, la autorrevisión y un dictamen desfavorable. El ejemplo comprueba solo su contrato ilustrativo.
