# Decisiones

Decisiones tomadas por el usuario y el equipo de desarrollo. **No se vuelven a proponer** salvo que se pida o haya un motivo nuevo; en ese caso, se presentan 2 o 3 opciones con una recomendación.

Para añadir una decisión: una fila nueva al final de la tabla de su tema, con la fecha (`AAAA-MM-DD`).

## Plataforma y repositorio

| Fecha | Decisión | Motivo |
| :--- | :--- | :--- |
| 2026-11-18 | Enlaces con el dominio `mediateca.iibi.cisan.unam.mx`, nunca con la IP | La IP es solo para SSH |
| 2026-11-18 | Recursos en `vendor/` del servidor de Omeka, con doble ruta en el CSS | Un solo CSS que funciona en Omeka y en local |
| 2026-11-24 | Iconos estáticos por defecto; animados solo «al aparecer y al tocar» | Rendimiento al desplazarse ([`rendimiento.md`](rendimiento.md)) |
| 2026-12-04 | PDF propios en `vendor/papiit-pdf/` del servidor de Omeka | DigitalOcean es solo de Tamazola |
| 2026-12-11 | Tamazola sale a su propio repositorio | Este repositorio queda solo para PAPIIT |
| 2026-12-18 | Se borran de este repositorio los archivos de Tamazola, los iconos sin uso (`papiit-difusion/`, `papiit-publicaciones/`, `papiit-anim/dif_*`, `pub_*`), la foto antigua de Graciela Martínez-Zalce y los scripts de un solo uso | Repositorio solo con lo que se usa; todo queda en el historial de git. En el servidor no se borró nada |
| 2026-12-18 | Documentación **por tema** en `docs/`, con `CHANGELOG.md`; ya no se crea un `.md` por sesión | Facilita encontrar cómo funciona cada parte; los registros de sesión anteriores pasan a `docs/historia/` |

## Diseño

| Fecha | Decisión |
| :--- | :--- |
| 2026-11-18 | El Hero del Home, los sub-héroes y los iconos de diseño del Hero se mantienen como en el diseño entregado |
| 2026-11-18 | El banner de página de Lively (`.main-banner`) se queda visible |
| 2026-11-18 | Texto institucional siempre en petróleo, nunca en gris |
| 2026-11-19 | Ponencias en **rojo YouTube `#D32F2F`** con el icono `bi-youtube` |
| 2026-11-19 | Sub-hero sin anillo punteado alrededor del icono |
| 2026-11-22 | Responsables **sin icono de isla** |
| 2026-11-24 | Sin flotación continua del icono del sub-hero |
| 2026-11-24 | Posdoctorantes en naranja `#EA5B0C` |
| 2026-11-26 | Botones del podcast con rótulo «Escuchar en» y botones compactos con nombre corto |
| 2026-12-01 | Sección «Proyectos anteriores» en verde azulado `#00837B`, icono de globo con iconos culturales (variante A) |
| 2026-12-01 | Hero del Home en 5 columnas iguales y tarjeta del hub a ancho completo para «Proyectos anteriores» (**sin aplicar** hasta aprobar la página) |
| 2026-12-04 | «Publicaciones relacionadas» con el estilo de «Proyectos anteriores» |

## Contenido

| Fecha | Decisión |
| :--- | :--- |
| — | Solo se usan textos y enlaces que ya están en las páginas o que da el equipo. No se inventan textos, métricas ni secciones |
| 2026-11-22 | Solo los 3 responsables llevan foto; el resto, iniciales |
| 2026-11-24 | Nombres del directorio de Participantes sin grado académico (también en el `alt`) |
| 2026-11-25 | Cargos «Responsable» / «Responsable asociada» solo en la página Responsables |
| 2026-11-26 | «Mercado-Celis» con guion solo en Responsables y Participantes |
| 2026-11-26 | Al sustituir una foto se usa un nombre de archivo nuevo, para evitar la caché |
| 2026-11-26 | Alejandro Mercado-Celis primero entre los responsables de Participantes |
| 2026-11-26 | Libros no publicados ordenados por avance |
| 2026-11-26 | La bibliografía «Compilación comentada de textos» se retira de Difusión: es la misma obra que *Mapas hacia el conocimiento digital* |
| 2026-12-04 | La descripción de «Publicaciones relacionadas» se usa tal como la envió el equipo |
