# Documentación técnica

Documentación para continuar el desarrollo del sitio PAPIIT. Está organizada **por tema**, no por fecha: cada documento describe cómo funciona hoy una parte del sitio. Lo que cambió y cuándo está en [`CHANGELOG.md`](../CHANGELOG.md).

## Por dónde empezar

1. [`README.md`](../README.md): qué es el proyecto y cómo verlo en local.
2. [`arquitectura.md`](arquitectura.md): cómo está construido y dónde está cada cosa.
3. [`omeka-s.md`](omeka-s.md): las reglas que impone Omeka S. **Obligatorio antes de escribir HTML o CSS.**
4. [`CONTRIBUTING.md`](../CONTRIBUTING.md): flujo de trabajo, commits y cómo mantener esta documentación.
5. [`pendientes.md`](pendientes.md): qué falta por hacer.

## Mapa

```mermaid
flowchart TD
  R[README.md] --> A[arquitectura.md]
  A --> O[omeka-s.md]
  A --> D[diseno.md]
  D --> C[componentes.md]
  C --> P[rendimiento.md]
  A --> DE[despliegue.md]
  A --> H[herramientas.md]
  H --> V[verificacion.md]
  C --> PA[proyectos-anteriores.md]
  DE --> PE[pendientes.md]
```

## Documentos

| Documento | Contenido | Léelo si vas a… |
| :--- | :--- | :--- |
| [`arquitectura.md`](arquitectura.md) | Estructura del repositorio, páginas, anatomía de una página, rutas, nombres, cómo añadir una página | Empezar en el proyecto |
| [`omeka-s.md`](omeka-s.md) | HTML Purifier, wrapper y prefijo, tema Lively, anclas, listas, botones | Escribir cualquier HTML o CSS |
| [`diseno.md`](diseno.md) | Paleta, color por sección, tonos de isla, tipografías, motivos e iconos | Cambiar colores, tipografías o iconos |
| [`componentes.md`](componentes.md) | Hero, sub-hero, islas, tarjetas, botones, directorio y organización de `style.css` | Tocar una página |
| [`rendimiento.md`](rendimiento.md) | Reglas obligatorias de rendimiento y el script de cada página | Añadir iconos, animaciones o islas |
| [`despliegue.md`](despliegue.md) | Pegar contenido en Omeka, instalar recursos por SSH, inventario del servidor | Publicar |
| [`herramientas.md`](herramientas.md) | Scripts de `tools/`: generadores de iconos, PDF y limpieza de CSS | Regenerar iconos u optimizar un PDF |
| [`verificacion.md`](verificacion.md) | Servidor local, lista de comprobación, capturas, balance de `<div>` | Dar un cambio por terminado |
| [`proyectos-anteriores.md`](proyectos-anteriores.md) | Estado y fases de la sección nueva | Continuar esa sección |
| [`decisiones.md`](decisiones.md) | Decisiones tomadas y su motivo | Proponer un cambio de diseño o contenido |
| [`pendientes.md`](pendientes.md) | Trabajo pendiente y preguntas abiertas | Planear la siguiente tarea |

### Historia (solo consulta)

Registros de las sesiones de trabajo anteriores a esta organización. **No describen el estado actual** y no se actualizan.

| Documento | Contenido |
| :--- | :--- |
| [`historia/2026-11-17-plan-hero-y-animacion.md`](historia/2026-11-17-plan-hero-y-animacion.md) | Análisis del PDF maestro del Hero y plan de animación |
| [`historia/2026-11-19-hero-e-iconos.md`](historia/2026-11-19-hero-e-iconos.md) | Hero interactivo, sub-héroes, *full-bleed*, iconos de Difusión y Publicaciones, primeras instalaciones en el servidor |
| [`historia/2026-11-22-responsables-y-participantes.md`](historia/2026-11-22-responsables-y-participantes.md) | Directorio de Participantes, optimización de fotos, página de Responsables |
| [`historia/2026-11-25-cambios-solicitados.md`](historia/2026-11-25-cambios-solicitados.md) | Cargos de Responsables y episodios del podcast |
| [`historia/2026-11-26-solicitud-original.md`](historia/2026-11-26-solicitud-original.md) | Texto de la solicitud de cambios del 26 de noviembre |
| [`historia/2026-11-26-cambios-realizados.md`](historia/2026-11-26-cambios-realizados.md) | Atención de esa solicitud y rediseño de los botones del podcast |
| [`historia/2026-12-01-proyectos-anteriores-icono-y-prueba.md`](historia/2026-12-01-proyectos-anteriores-icono-y-prueba.md) | Diseño del icono y página de prueba de «Proyectos anteriores» |
| [`historia/2026-12-04-publicaciones-relacionadas.md`](historia/2026-12-04-publicaciones-relacionadas.md) | Libro *Mapas* publicado, isla «Publicaciones relacionadas» y PDF propios |
| [`historia/2026-12-11-separacion-tamazola.md`](historia/2026-12-11-separacion-tamazola.md) | Preparación de la salida de Tamazola a su propio repositorio |

## Fuera de esta carpeta

* [`agents.md`](../agents.md): reglas para asistentes de IA que trabajan en el repositorio.
* El comentario de cabecera de `src/PAPIIT/style.css`: índice de secciones del CSS.
