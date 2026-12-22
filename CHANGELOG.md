# Registro de cambios

Cambios visibles o importantes del sitio PAPIIT y del repositorio, del más reciente al más antiguo. El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/), agrupado por **fecha** (el sitio no usa números de versión).

**Cómo añadir una entrada:** al hacer un cambio, añadirlo en «Sin publicar», bajo el tipo que corresponda (Añadido, Cambiado, Corregido, Quitado o Rendimiento). Cuando el cambio se pega en Omeka, se cambia «Sin publicar» por la fecha (`AAAA-MM-DD`).

> Como el contenido se pega a mano, **«publicado» significa pegado en Omeka**, no hecho commit. Lo que aún no está en el sitio se lista en [`docs/pendientes.md`](docs/pendientes.md#1-publicar-lo-que-ya-está-listo-en-el-repositorio).

## [Sin publicar]

### Cambiado
- La documentación se reorganiza **por tema** en `docs/` (arquitectura, reglas de Omeka S, diseño, componentes, rendimiento, despliegue, herramientas, verificación, decisiones y pendientes), con este registro de cambios, `CONTRIBUTING.md` y un índice en `docs/README.md`. Los documentos por sesión de `docs/papiit/` pasan a `docs/historia/` con nombres normalizados y dejan de crearse.
- `agents.md` se reduce a reglas para asistentes de IA; el conocimiento técnico pasa a `docs/`.
- Las fotos originales de los responsables y las capturas de referencia salen de `assets/img/` a `design/fotos-originales/` y `design/referencias/`: `assets/` contiene solo lo que se sirve.
- `tools/generar_iconos_animados_papiit.py` solo genera los iconos del Hero (los de Difusión y Publicaciones ya no se usaban). La salida de los iconos del Hero no cambia.
- Índice de `style.css` actualizado; sin referencias a Tamazola.

### Corregido
- `tools/limpieza_css/cssclean.py` habría borrado todas las reglas de `.is-live`, `.is-visible` y `.papiit-js` (las clases que pone el script de rendimiento). Se añaden a `JS_CLASSES`.

### Quitado
- Archivos de Tamazola, ya migrados a su propio repositorio: `src/MuseoTamazola/`, `assets/vendor/tamazola-ui/`, `assets/vendor/pdfjs/`, `docs/tamazola/`, `tools/generar_iconos_tamazola.py`, `tools/optimizar_pdfs_tamazola.sh` y `guia_git_parte1.md`.
- Recursos sin uso: `assets/vendor/papiit-difusion/`, `assets/vendor/papiit-publicaciones/`, `papiit-anim/dif_*.svg`, `papiit-anim/pub_*.svg` y la foto antigua `papiit-fotos/responsable_graciela_martinez_zalce.jpg`. **En el servidor siguen instalados** (ver [`docs/pendientes.md`](docs/pendientes.md#3-preguntas-abiertas-al-usuario)).
- Scripts de un solo uso de `tools/legacy/`, `tools/limpieza_css/__pycache__/` del índice de git y la referencia a `tamazola-theme-wrapper` en `cssclean.py`.

### Añadido
- `.editorconfig` y plantilla de commits `.gitmessage`.

## [2026-12-11]

### Cambiado
- `README.md` y `agents.md` solo para PAPIIT; preparación de la salida de Tamazola a su propio repositorio.

### Añadido
- `tools/optimizar_pdf_papiit.sh`: copia web de PDF propios, solo en local.

## [2026-12-04] — en el repositorio, sin publicar

### Añadido
- Publicaciones: isla «Publicaciones relacionadas» (proyecto IN303820) con el número especial de *Voices of Mexico* 122 y su PDF.
- PDF propios en `assets/vendor/papiit-pdf/`.

### Cambiado
- *Mapas hacia el conocimiento digital* pasa a publicado, con botón «Leer PDF».

## [2026-12-01] — en el repositorio, sin publicar

### Añadido
- Sección «Proyectos anteriores»: icono (activo, reposo y animado), reglas CSS y página de prueba. Ver [`docs/proyectos-anteriores.md`](docs/proyectos-anteriores.md).

## [2026-11-26] — en el repositorio, sin publicar

### Cambiado
- «Alejandro Mercado-Celis» con guion en Responsables y Participantes.
- Podcast: Apple Podcasts en todos los episodios y botones rediseñados con «Escuchar en».
- Tsanda Nieto Bernal pasa a estudiantes de posgrado.
- Foto nueva de Graciela Martínez-Zalce (`responsable_graciela_martinez_zalce_2026.jpg`).
- Libros: *Estados del arte* en prensa; *Estudios de caso* con título definitivo, en dictamen; *Mapas hacia el conocimiento digital* añadido.

### Quitado
- Bibliografía «Compilación comentada de textos» (es la misma obra que *Mapas*).

## [2026-11-25]

### Cambiado
- Responsables: cargos «Responsable» y «Responsable asociada».
- Podcast: una tarjeta por cada uno de los 5 episodios.

## [2026-11-24]

### Añadido
- Posdoctorantes como grupo propio en Participantes (naranja `#EA5B0C`, icono de diploma).

### Cambiado
- Nombres del directorio de Participantes sin grado académico.

### Rendimiento
- Iconos estáticos por defecto y animados solo al aparecer y al tocarlos; aparición de islas sin `animation-timeline: view()`; `content-visibility` en las islas. Ver [`docs/rendimiento.md`](docs/rendimiento.md).

## [2026-11-23]

### Cambiado
- Rediseño de las islas (prefijo `pp-`): cabecera petróleo con hexágonos, franja de 4 colores, fondo celeste de marca e iconos «triángulo enriquecido» generados (`papiit-ui/`).
- Iconos del Hero animados (`papiit-anim/`) y fuentes WOFF2.

## [2026-11-22]

### Cambiado
- Directorio de Participantes agrupado por cargo, con 19 personas nuevas.
- Responsables con tarjetas de perfil y semblanza.

### Rendimiento
- Fotos de los responsables optimizadas (de 10,5 MB a 54 KB la mayor) en `papiit-fotos/`.

## [2026-11-19]

### Añadido
- Hero vectorial interactivo del Home a partir del diseño 2026, sub-héroes con mini navegación «Estás aquí» y ajuste *full-bleed* para el tema Lively.
- Iconos y colores de Difusión y Publicaciones; Ponencias en rojo YouTube.

### Cambiado
- Todos los enlaces pasan de la IP al dominio `mediateca.iibi.cisan.unam.mx`.

## [2026-06 a 2026-10]

- Primeras versiones del sitio: esqueleto con contenido, Hero con GIF, páginas de colecciones con tarjetas clicables y fotos de los responsables.
