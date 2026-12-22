# Diseño

Sistema visual del sitio PAPIIT («identidad 2026»): paleta, colores por sección, tipografías, motivos e iconos. Los componentes que lo usan están en [`componentes.md`](componentes.md).

> **El Hero del Home, los sub-héroes y los iconos de diseño del Hero no se rediseñan.** Vienen del diseño entregado (`design/papiit-2026/`). Cualquier cambio en ellos se consulta antes con el usuario.

## Paleta base

Variables declaradas en `.papiit-theme-wrapper` (sección 4 de `style.css`) y en las islas `pp-` (secciones 9 y 10).

| Uso | Color | Variable |
| :--- | :--- | :--- |
| Petróleo (base institucional, cabeceras, texto) | `#013E4C` | `--papiit-petroleo`, `--pp-petroleo` |
| Celeste del diseño | `#6199CB` | `--papiit-celeste` |
| Celeste de hexágonos y bordes | `#84C2CC` | dentro de `--pp-hex-celeste` y `--pp-borde` |
| Fondo de página | `#E4F0F2` | `--pp-fondo` |
| Texto secundario | `#3F6670` | `--pp-texto-suave` |
| Título dorado / naranja | `#DDAA04` / `#D3530F` | `--papiit-titulo-dorado`, `--papiit-titulo-naranja` |
| Código del proyecto (IG300724) | `#EA5B0C` | `--papiit-tag-naranja` |

**El texto institucional va siempre en petróleo, nunca en gris.**

## Color por sección

Cada sección define `--papiit-theme` y `--papiit-theme-dark` con la clase `.papiit-sec-<sección>`.

| Sección | Clase | Base | Oscuro | Claro |
| :--- | :--- | :--- | :--- | :--- |
| Publicaciones | `.papiit-sec-publicaciones` | `#B08900` | `#725915` | `#F9BA0D` |
| Difusión | `.papiit-sec-difusion` | `#00546C` | `#00242C` | `#00A6C2` |
| Responsables | `.papiit-sec-responsables` | `#91230D` | `#5B150B` | `#BC2E18` |
| Participantes | `.papiit-sec-participantes` | `#D3530F` | `#9A3915` | `#EF7A4E` |
| Proyectos anteriores | `.papiit-sec-proyectos` | `#00837B` | `#00504B` | `#3FBFB3` |

El color de Difusión casi coincide con el petróleo: sobre fondo oscuro necesita **halo claro** (en el sub-hero lo lleva, igual que Proyectos anteriores).

La **franja de 4 colores** (`--pp-franja`) repite Difusión, Publicaciones, Responsables y Participantes en ese orden.

## Tonos de isla

Cada isla define `--tone` (color) y `--tone-ink` (texto legible) con `.papiit-tone-<tono>` (secciones 6 y 7 de `style.css`).

| Página | Isla → tono |
| :--- | :--- |
| Publicaciones | libros `#B08900` · capítulos `#91230D` · artículos `#00837B` · publicaciones relacionadas: `proyectos` `#00837B` |
| Difusión | sitios `#00546C` · ponencias **rojo YouTube `#D32F2F`** · presentaciones `#B08900` · podcast `#00837B` · glosarios `#EDDB00` (texto `#7A7100`) · bibliografías `#91230D` |
| Participantes | responsables `#D3530F` · investigadores `#00546C` · profesores `#B08900` · posdoctorantes `#EA5B0C` · técnicos `#00837B` · estudiantes `#91230D` |
| Responsables | equipo `#91230D` |
| Proyectos anteriores | proyectos `#00837B` (texto `#006A63`) |

## Tipografías

Locales, sin CDN, declaradas con `@font-face` en la sección 4 de `style.css`.

| Familia | Uso | Archivos |
| :--- | :--- | :--- |
| `'Antonio PAPIIT'` (Bold) | Títulos y etiquetas en mayúsculas | `papiit-anim/antonio-bold.woff2`, respaldo `papiit-hero/antonio-bold.ttf` |
| `'Roboto PAPIIT'` (400 y 500) | Texto | `papiit-anim/roboto-{regular,medium}.woff2`, respaldo `papiit-hero/roboto-*.ttf` |

Los WOFF2 son un subconjunto latino (~60 KB en total). La licencia de Roboto está en `LICENSE-Roboto.txt`.

## Motivos

| Motivo | Implementación |
| :--- | :--- |
| Patrón de **hexágonos** | Data URI en `--pp-hex-celeste` (fondo) y `--pp-hex-petroleo` (cabeceras). Recreación ligera del fondo del diseño (~1 KB) |
| **Corte diagonal** | `clip-path` en pestañas, sello del proyecto y esquinas de portadas |
| **Franja de 4 colores** | `--pp-franja`, bajo las cabeceras de isla y en el sello |
| **Triángulo** | Base de todos los iconos; el mismo trazado que los iconos del Hero |

## Iconos

Hay tres familias. **Ningún SVG generado se edita a mano**: se cambia el generador de `tools/` y se regenera ([`herramientas.md`](herramientas.md)).

### 1. Iconos de diseño del Hero (`papiit-hero/`)

`icono_<sección>_{activo|reposo}.svg` para publicaciones, difusión, responsables y participantes. Son del diseño entregado. Los `_reposo` de Difusión, Responsables y Participantes se extrajeron del grupo oculto (fuera del `viewBox`) de cada SVG activo: no se redibujan ni se «pintan de blanco».

**Excepción:** `icono_proyectos_{activo,reposo}.svg` **no es de diseño**: lo genera `tools/generar_icono_proyectos_papiit.py` con el mismo triángulo. Motivo: globo con América del Norte (contorno geográfico real, proyección ortográfica) y 3 nodos, unidos por una red a claqueta, nota musical, libro y televisión. Ver [`proyectos-anteriores.md`](proyectos-anteriores.md).

### 2. Iconos del Hero animados (`papiit-anim/`)

`hero_icono_<sección>_{activo|reposo}.svg`, generados con `tools/generar_iconos_animados_papiit.py` a partir de los anteriores **sin redibujarlos**: la animación va dentro del SVG (`<style>` con `@keyframes`) y respeta `prefers-reduced-motion`. Sin animar son idénticos píxel a píxel a los originales.

| Sección | Movimiento |
| :--- | :--- |
| Publicaciones | El libro flota |
| Difusión | El globo respira y los nodos parpadean |
| Responsables | El engrane gira alrededor de la persona |
| Participantes | Personas en órbita |
| Proyectos anteriores | «Pulsos por la red»: destellos de los iconos culturales a los nodos |

Los giros usan un círculo invisible (r = 300) centrado en el eje, con `transform-box: fill-box`.

### 3. Iconos de islas y portadas (`papiit-ui/`)

Generados con `tools/generar_iconos_papiit.py`: «triángulo enriquecido» (el trazado del Hero en el color del tono, con degradado de volumen, hexágonos, filete interior y destello) y un motivo blanco con piezas animadas.

* **Archivos:** `icono_<motivo>_<tono>.svg` (animado) e `icono_<motivo>_<tono>_estatico.svg` (el que se pinta por defecto). Las duraciones son `calc(Ns * var(--k))`.
* **Clase:** `span.pp-icon.pp-ico-<motivo>_<tono>`; en portadas, además `.is-static .pp-cover-icon`; en cabeceras, `.pp-head-icon`.
* **Motivos:** `libro`, `capitulo`, `articulo`, `reloj`, `herramientas`, `globo`, `blog`, `play`, `pelicula`, `caballete`, `microfono`, `ondas`, `abc`, `lista`, `caja`, `lupa`, `pizarron`, `engrane`, `birrete`, `persona`, `diploma`.
* **Tonos:** `dorado`, `vino`, `verdeazul`, `difusion`, `naranja`, `rojo`, `amarillo`, `codigo`.

**Asignación actual:**

| Página | Cabeceras de isla | Portadas |
| :--- | :--- | :--- |
| Publicaciones | libro, capítulo (cuaderno), artículo | libro, reloj («en prensa» / «en dictamen»), herramientas («en compilación») |
| Difusión | globo, play rojo, caballete, micrófono, abc, lista | globo, blog («Medium»), caballete, ondas («Spotify»), play, abc, caja («Zotero»), reloj |
| Participantes | persona, lupa, pizarrón, diploma (posdoctorantes), engrane, birrete | — |
| Responsables | **sin icono de isla** (decisión del usuario) | — |

Sin uso en el HTML, pero con reglas en el CSS: `pp-ico-herramientas_verdeazul` y `pp-ico-reloj_vino`.

**Añadir o cambiar un icono de isla:** editar `MOTIVOS`/`ICONOS` en el generador, regenerar y añadir sus **5 reglas CSS** en la sección 9 de `style.css` (base estática, `.is-live`, `.is-static.is-live`, hover y foco de la tarjeta), copiando las de un icono existente. Después, instalar los dos SVG en el servidor.

## Accesibilidad

* Contraste AA en texto sobre color: por eso Glosarios usa texto oliva `#7A7100` y el botón de Spotify `#168D40` en lugar del verde de marca.
* Todo lo interactivo funciona con teclado (`:focus-within` replica el `:hover`).
* Las animaciones se desactivan con `prefers-reduced-motion`.
* Los logos llevan `title` con el nombre completo de la institución; los botones de marca, `aria-label`.
