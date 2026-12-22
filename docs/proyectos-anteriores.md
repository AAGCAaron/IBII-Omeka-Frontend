# Sección «Proyectos anteriores»

Quinta sección del sitio, dedicada al proyecto antecedente **PAPIIT IN303820 «Redes transnacionales de transmisión de conocimiento en las industrias culturales de América del Norte» (2021-2022)**, adscrito al Centro de Investigaciones sobre América del Norte (CISAN) de la UNAM.

**Estado:** en prueba. El icono, sus animaciones y el CSS están hechos; la página existe solo en `src/PAPIIT/coleccionesPAPIIT/test/proyectos-anteriores.html` y **no está publicada**. Las demás páginas no se modifican hasta que el usuario apruebe la de prueba.

## Lo que ya está hecho

| Pieza | Detalle |
| :--- | :--- |
| Icono | `papiit-hero/icono_proyectos_{activo,reposo}.svg`, generado por `tools/generar_icono_proyectos_papiit.py`. Variante A («alrededor»): claqueta arriba a la izquierda, nota a la izquierda, libro abajo y televisión a la derecha; red claqueta → Canadá, nota → EUA, libro → México, televisión → EUA |
| Animación | `papiit-anim/hero_icono_proyectos_{activo,reposo}.svg`, «pulsos por la red» (`--solo proyectos`) |
| Colores | Base `#00837B`, oscuro `#00504B`, claro `#3FBFB3`; en el sub-hero lleva halo claro, como Difusión |
| CSS | `.papiit-sec-proyectos` (secciones 4 y 5), reglas del icono (sección 8), `.papiit-tone-proyectos` (sección 7). Solo reglas nuevas: no cambian las demás páginas |
| Página de prueba | Sub-hero, mini navegación de 5 ítems (`col-6 col-lg` + `justify-content-center`), isla con el título del proyecto y **cuerpo vacío** (comentario «CONTENIDO PENDIENTE») |
| Uso adelantado | La isla «Publicaciones relacionadas» de `publicaciones.html` ya usa el tono y el icono de esta sección |

La página de prueba está un nivel más abajo: usa `../../../../assets/` y `../../style.css`.

## Lo que falta (en orden)

| Fase | Trabajo | Requiere |
| :---: | :--- | :--- |
| 0 | Aprobar la página de prueba y entregar el contenido del IN303820 (productos, integrantes, enlaces) y el texto de la tarjeta del hub | Usuario |
| 4 | **Hero del Home:** 5.ª `.papiit-nav-card.papiit-sec-proyectos`; columnas de `col-6 col-lg-3` a `col-6 col-lg` y `justify-content-center`. Volver a medir tamaño del icono, solape, que «PROYECTOS ANTERIORES» quepa en la pestaña, compensación del triángulo activo y que el Hero siga cabiendo en 1080p. **Hub:** 5.ª `.papiit-hub-card` en `col-12` al final | Fase 0 |
| 5 | 5.º ítem `.papiit-subnav-item.papiit-sec-proyectos` en la mini navegación de las 4 subpáginas, con `col-6 col-lg` | Fase 0 |
| 6 | Mover la página de `test/` a `coleccionesPAPIIT/` (ajustar rutas locales a `../../../`), rellenar la isla y crear en Omeka la página `proyectos-anteriores` | Fase 0 |
| 7 | Instalar en el servidor los 4 SVG de proyectos; pegar `style.css`, `papiit.html`, las 4 subpáginas y la nueva ([`despliegue.md`](despliegue.md)) | SSH y `sudo` |

**Excepción a una regla vigente:** el Hero es «de diseño: no rediseñar», pero el cambio a 5 columnas lo pidió expresamente el usuario. Solo se toca la fila de navegación.

**Nota:** el nombre «Proyectos anteriores» es genérico, pero el icono habla de un proyecto concreto. Si se añaden proyectos de otro tema, el icono podría quedarse corto.

## Datos confirmados

Solo se usan estos textos hasta que llegue el contenido: título «Proyectos anteriores», clave **IN303820**, título del proyecto, **2021-2022** y adscripción al **CISAN, UNAM**. URL prevista: `https://mediateca.iibi.cisan.unam.mx/s/papiit/page/proyectos-anteriores`.

El registro detallado del diseño del icono está en [`historia/2026-12-01-proyectos-anteriores-icono-y-prueba.md`](historia/2026-12-01-proyectos-anteriores-icono-y-prueba.md).
