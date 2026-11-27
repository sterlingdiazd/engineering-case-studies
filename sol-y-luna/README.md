# Sol y Luna

Sol y Luna es la aplicación móvil del ecosistema Nursing Care. La configuración pública identifica la aplicación como Sol y Luna, versión 1.0.0. El proyecto móvil usa React Native y Expo. El ecosistema también cuenta con un panel administrativo web desarrollado con React y TypeScript.

## Componentes del producto

```mermaid
flowchart LR
    A["Sol y Luna · aplicación móvil"] --> B["Nursing Care · servicios de backend"]
    C["Panel administrativo web"] --> B
```

El diagrama representa los límites de los componentes. Para valorar la experiencia móvil, el repositorio público permite inspeccionar la configuración de Expo y el código de la aplicación. El repositorio web presenta el panel administrativo y sus funciones de seguimiento.

| Componente | Evidencia pública |
|---|---|
| Aplicación móvil | Código y configuración de Expo con el nombre Sol y Luna. [Repositorio móvil](https://github.com/sterlingdiazd/nursing-care-mobile) |
| Administración web | Código y descripción pública del panel administrativo. [Repositorio web](https://github.com/sterlingdiazd/nursing-care-web) |
| Backend | Componente de servicios representado en el diagrama general. |

El caso documenta la separación entre experiencia móvil, administración y servicios. La disponibilidad de una instalación pública, la operación en producción y el rendimiento quedan fuera de la evidencia revisada para esta ficha.
