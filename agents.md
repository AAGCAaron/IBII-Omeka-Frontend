# CONTEXTO DE DESARROLLO FRONTEND · SITIOS IIBI/CISAN EN OMEKA S
**Propósito:** base de conocimiento para que cualquier asistente de IA continúe el frontend de este repositorio sin perder coherencia visual, técnica ni de procedimiento. **Léelo completo antes de tocar nada.**
**Última revisión:** 4 de diciembre de 2026.

---

## 1. Proyecto y sitios
* **Proyecto:** PAPIIT IG300724 «Comunidades digitales emergentes de creación de conocimiento» (UNAM · IIBI · CISAN).
* **CMS:** Omeka S v4.2.0 con el tema **Lively**. El CSS de cada sitio se pega en el módulo **CSS Editor** (`/s/<sitio>/css-editor`), que se carga después del tema; el HTML se pega en bloques HTML de cada página.
* **Dominio:** `https://mediateca.iibi.cisan.unam.mx`. **Usar siempre este dominio** en enlaces absolutos; la IP `132.248.159.9` es solo para SSH.

| Sitio | Ruta | Código | Páginas |
| :--- | :--- | :--- | :--- |
| PAPIIT | `/s/papiit/` | `src/PAPIIT/` | Home `papiit.html`; `coleccionesPAPIIT/`: `publicaciones`, `productosDeDifusionYDivulgacion` (página `ProductosDeDifusionYDivulgacion`), `responsables`, `participantes`; **en prueba:** `coleccionesPAPIIT/test/proyectos-anteriores.html` (página prevista `proyectos-anteriores`) |
| Museo y Archivo de San Juan Tamazola | `/s/museo-Tamazola/` | `src/MuseoTamazola/` | Home `museoTamazola.html` (página **`inicio`**; `museo-tamazola` da 404); `coleccionesTamazola/`: `ArchivoBienesComunales` (página `archivo-bienes-comunales`), `museoDigitalComunitario` |

* **Contenido:** usar solo los textos y enlaces que ya están en las páginas o que da el usuario. **No inventar** textos de relleno, métricas ni secciones. (`docs/papiit/Omeka_colecciones.md`, la antigua fuente de textos, se borró en el commit `c897329`; se puede recuperar del historial de git si hace falta.)

---

## 2. Reglas de trabajo con el usuario
* Responder siempre en **español**.
* **Nunca hacer `git commit`** (ni ramas o push para ello): el usuario hace todos los commits. Dejar los cambios en el árbol de trabajo.
* **No redactar ni ofrecer correos** salvo que se pidan.
* **Decisiones de diseño** (colores, jerarquías, qué mostrar, comportamiento de animaciones): **preguntar antes** con 2–3 opciones y una recomendación. Lo ya decidido no se vuelve a proponer (ver la sección 10).
* **Verificar cada cambio visualmente** (capturas; ver la sección 9) antes de darlo por terminado, y contar los problemas encontrados con honestidad.
* **Documentación por sesión:** cada sesión de trabajo termina con **su propio `.md` nuevo** en `docs/papiit/` o `docs/tamazola/` (nombre tipo `actualizacion_<tema>.md`). No se agregan secciones a documentos de sesiones anteriores, porque cada uno se entrega por separado. Al terminar, **actualizar este `agents.md`**.
* **No mencionar a personas del equipo de diseño** en la documentación: solo se describe el trabajo del usuario y de la IA.
* **Credenciales:** nunca pedir, escribir, mostrar ni guardar contraseñas, ni leer `~/.s3cfg`.

---

## 3. Reglas técnicas de Omeka S (obligatorias)
* **Estructura del HTML:** sin `<html>`, `<head>` ni `<body>` en producción. Cada archivo de `src/` trae un bloque «BORRAR PARA PRODUCCIÓN» (doctype, head, body y el `<script>` de Bootstrap final) que se quita al pegar. Todo el contenido va dentro de `<div class="container-fluid px-0 papiit-theme-wrapper">` (o `tamazola-theme-wrapper`).
* **Todo el CSS va prefijado con el wrapper** del sitio, para no afectar al tema ni a la administración. Lo único sin prefijo son los ajustes al propio tema (`nav.sub-menu`, `#content:has(...)`, `html:has(...)`).
* **HTML Purifier:**
  * Borra `<svg>`: los gráficos van como `background-image` desde `vendor/` o como data URI en el CSS.
  * Borra etiquetas vacías: los iconos llevan `&zwj;` dentro (no `&nbsp;`, que descentra en flex).
  * Borra `<header>`/`<footer>`: usar `<div>`.
  * Mutila los estilos en línea: **prohibido `style="..."`** para cualquier cosa recurrente; en el raro caso de usarlo, solo hex puros (sin `var()` ni `rgba()`), y nunca `object-fit` ni `overflow` (usar `rounded-circle object-fit-cover` de Bootstrap en `<img>`).
  * Desarma bloques dentro de `<a>`: para tarjetas clicables usar `.stretched-link` en el enlace + `.position-relative` en la tarjeta. **No** usar `.stretched-link` en tarjetas con dos acciones (Original / Transcripción del Archivo).
* **Anclas `#id` no funcionan** con el enrutador de Omeka: no hacer menús internos ni botones a secciones de la misma página.
* **Lively no carga el JavaScript de Bootstrap:** modales, cierres, etc. se hacen con Vanilla JS propio (ver el visor PDF). Los **`<script>` dentro de los bloques HTML sí se ejecutan** (el visor PDF y el script de rendimiento de PAPIIT lo usan). Preferir CSS para hover/foco/transiciones y reservar JS para lo que CSS no puede hacer.
* **Bootstrap 5.3.8 y Bootstrap Icons 1.13** se cargan con `@import` al inicio de cada `style.css` desde `/application/asset/vendor/` (Lively no trae Bootstrap).
* **Ancho completo en Lively** (`#content.container` limita a 1440 px + relleno): técnica *full-bleed* ya aplicada en ambos CSS: `html:has(wrapper), body:has(wrapper) { overflow-x: clip }`, wrapper con `width: 100vw` y `margin-left/right: calc(50% - 50vw)`, y `#content:has(wrapper) { padding-top: 1.5rem; padding-bottom: 0 }`. Usar `clip`, **no** `hidden` (rompe los `sticky` del tema).
* **Rutas de recursos propios (patrón obligatorio):** cada `url()` declara dos capas, servidor y local; el navegador ignora la que no existe:
  ```css
  background-image: url("/application/asset/vendor/papiit-ui/icono_libro_dorado.svg"), url("../../assets/vendor/papiit-ui/icono_libro_dorado.svg");
  ```
  En el CSS Editor una ruta relativa se resolvería contra `/s/<sitio>/css-editor`; por eso la de producción es absoluta.
* **Listas:** Omeka fuerza viñetas; si se usan `<ul>/<li>`, quitarlas con `list-style: none !important` y `::marker { content: none }` desde el CSS.
* **Rejillas:** columnas explícitas (`col-lg-4`, etc.) y `justify-content-center` en `.row`, para centrar la última fila incompleta.
* **Botones personalizados:** declarar `color: #ffffff !important` en `:hover`/`:focus`, porque el tema tiñe los enlaces.

---

## 4. Estructura del repositorio
```text
IBII-Omeka-Frontend/
├── README.md · agents.md · .gitignore
├── src/                              # Lo que se pega en Omeka (HTML de páginas + CSS de cada sitio)
│   ├── PAPIIT/  (papiit.html, style.css, coleccionesPAPIIT/*.html)
│   └── MuseoTamazola/  (museoTamazola.html, style.css, coleccionesTamazola/*.html + Archivo_LinksPDFs.csv)
├── assets/
│   ├── vendor/                       # ESPEJO EXACTO de /application/asset/vendor/ del servidor
│   │   ├── bootstrap-5.3.8-dist/ · bootstrap-icons-1.13.1/ · pdfjs/
│   │   ├── papiit-hero/              # Iconos de diseño del Hero (activo/reposo), logos y fuentes TTF
│   │   ├── papiit-anim/              # Iconos del Hero animados + fuentes WOFF2 de PAPIIT
│   │   ├── papiit-ui/                # Iconos triángulo propios (islas y portadas): normal + _estatico
│   │   ├── papiit-fotos/             # Fotos optimizadas de los 3 responsables
│   │   ├── papiit-pdf/               # PDF propios servidos desde Omeka (libro «Mapas», Voices of Mexico 122)
│   │   ├── papiit-difusion/ · papiit-publicaciones/   # SIN USO desde el rediseño de islas (respaldo)
│   │   └── tamazola-ui/              # Iconos animados, emblema y fuentes de Tamazola
│   └── img/                          # Imágenes de referencia
├── design/                           # Insumos de diseño (no se publican tal cual)
│   ├── papiit-2026/                  # PDF maestro (en .gitignore, >100 MB), SVG de Illustrator, fuentes
│   ├── pdf-originales/               # Originales de los PDF de papiit-pdf/ (fuera de git)
│   └── iconos-extras/                # Iconos de diseño de Difusión (origen de papiit-difusion/)
├── docs/
│   ├── papiit/                       # Entregables por sesión (ver la sección 10)
│   └── tamazola/                     # Visor PDF, optimización de PDF, limpieza de PDF en Omeka, informe CSV
└── tools/                            # Ver la sección 8
```
* **Nombres:** sin espacios ni acentos en carpetas nuevas (`camelCase` para páginas, `kebab-case` para recursos); los acentos se guardan distinto en macOS y Linux.
* **Rutas locales:** desde `src/<Sitio>/x.html` → `../../assets/vendor/...`; desde `src/<Sitio>/colecciones<Sitio>/x.html` → `../../../assets/vendor/...`; desde `src/<Sitio>/style.css` → `../../assets/vendor/...`.

---

## 5. PAPIIT (`src/PAPIIT/`)

### 5.1 Identidad
* **Paleta 2026** (variables en `.papiit-theme-wrapper`): petróleo `#013E4C` (base), celeste `#84C2CC`, título dorado `#DDAA04` / naranja `#D3530F`, código `#EA5B0C`.
* **Color por sección** (`.papiit-sec-*` define `--papiit-theme` y `--papiit-theme-dark`): Publicaciones `#B08900`, Difusión `#00546C`, Responsables `#91230D`, Participantes `#D3530F`, **Proyectos anteriores `#00837B`** (oscuro `#00504B`, claro `#3FBFB3`; en el sub-hero lleva halo claro, como Difusión).
* **Tonos de isla** (`.papiit-tone-*` define `--tone` y `--tone-ink`):
  | Página | Tonos |
  | :--- | :--- |
  | Publicaciones | libros `#B08900` · capítulos `#91230D` · artículos `#00837B` |
  | Difusión | sitios `#00546C` · **ponencias rojo YouTube `#D32F2F`** (decisión del usuario) · presentaciones `#B08900` · podcast `#00837B` · glosarios `#EDDB00` (texto `#7A7100`) · bibliografías `#91230D` |
  | Participantes | responsables `#D3530F` · investigadores `#00546C` · profesores `#B08900` · **posdoctorantes `#EA5B0C`** · técnicos `#00837B` · estudiantes `#91230D` |
  | Responsables | equipo `#91230D` |
* **Texto institucional** siempre en petróleo, nunca en gris. El tono de Difusión casi coincide con el petróleo: sobre fondo oscuro necesita halo o tono claro.
* **Tipografías locales:** `'Antonio PAPIIT'` (títulos y etiquetas en mayúsculas) y `'Roboto PAPIIT'` (400/500). Se cargan en WOFF2 desde `papiit-anim/` (subconjunto latino, 60 KB) con los TTF de `papiit-hero/` como respaldo.
* **Motivos:** patrón de **hexágonos** (data URI, `--pp-hex-celeste` / `--pp-hex-petroleo`), **corte diagonal** de las pestañas y **franja de 4 colores**.

### 5.2 Hero del Home (`papiit.html`) — de diseño: no rediseñar
* `.papiit-hero` > `.papiit-hero-head` (petróleo, logos `.papiit-logo-{unam|iibi|cisan|dgapa}`, `h1.papiit-hero-title`) + `.papiit-hero-body` (sello `.papiit-project-tag`, leyenda, caja `.papiit-desc-box`) + `.papiit-nav-row` con 4 `.papiit-nav-card.papiit-sec-*`.
* **Altura compacta:** la isla cabe en una pantalla de 1080p (~790 px). No agrandar rellenos, logos ni título sin medir.
* **Tarjeta de navegación:** `a.papiit-nav-icon` con dos capas, `.papiit-icon-rest` (reposo, líneas blancas, escala 1.08) y `.papiit-icon-active` (activo, aparece con `:hover`/`:focus-within`); la pestaña `.papiit-nav-tab` lleva `a.papiit-nav-label.stretched-link`.
  * Tamaño `--papiit-nav-icon-size: min(130cqw, 250px)` (contenedor `inline-size`); solape `-0.26 ×` tamaño; `.papiit-nav-row { margin-top: -1.75rem }` en escritorio (más arriba choca con la caja de texto).
  * Compensación del triángulo activo de Responsables (`background-size: 105.7%`, `background-position: 49.6% 49.9%`) y Participantes (`105%`, `48.5% 51.3%`) para que no «salte». Si se cambia un SVG activo, volver a medir.
  * El icono es más ancho que su columna: lleva `pointer-events: none` y solo su `::after` central recibe el clic.
* **Hub inferior:** isla con cabecera centrada (`.pp-head-center`) y 4 `.papiit-hub-card.papiit-sec-*` con `.papiit-hub-icon` y `.btn-papiit-theme`.
* El banner de página de Lively (`.main-banner`) **se queda visible** (decisión del usuario).

### 5.3 Sub-héroes (`coleccionesPAPIIT/*.html`) — de diseño: no rediseñar
* `.papiit-subhero` > logos compactos + `.papiit-subhero-main.papiit-sec-*` (eyebrow, `h1.papiit-subhero-title` con segunda línea en `<span>`, `.papiit-here-badge` «Estás aquí», descripción, `.papiit-subhero-icon.papiit-ico-*`) + `.papiit-subnav` (la página actual es `span.is-current`, no enlace; las demás, en gris hasta el hover).
* Sin anillo punteado alrededor del icono (el usuario lo retiró) y **sin flotación continua** (ver 5.6).
* Usar las clases `.papiit-ico-{sección}` para poner un icono de sección, no selectores anidados `.papiit-sec-X .icono` (con secciones anidadas gana el ancestro equivocado).

### 5.4 Iconos
* **Iconos de diseño del Hero** (`papiit-hero/`): `icono_{publicaciones|difusion|responsables|participantes}_{activo|reposo}.svg`. Los `_reposo` de Difusión, Responsables y Participantes se extrajeron del grupo oculto (fuera del `viewBox`) de cada SVG activo; no redibujarlos ni «pintar de blanco» el activo.
* **Icono de «Proyectos anteriores»** (`papiit-hero/icono_proyectos_{activo,reposo}.svg`, 1-dic-2026): **no es de diseño**, lo genera `tools/generar_icono_proyectos_papiit.py` con el mismo triángulo de los demás: globo con América del Norte (contorno geográfico real en proyección ortográfica) + 3 nodos, unidos por una red a claqueta, nota, libro y televisión. Su animado (`papiit-anim/hero_icono_proyectos_*.svg`, «pulsos por la red») se genera con `generar_iconos_animados_papiit.py --solo proyectos`, que no regenera los demás animados. Clases: `.papiit-sec-proyectos`, `.papiit-ico-proyectos`; tono de isla `.papiit-tone-proyectos`.
* **Versiones animadas** (`papiit-anim/hero_icono_*.svg`), generadas con `tools/generar_iconos_animados_papiit.py`: libro que flota; globo que respira con nodos que parpadean; engrane que gira alrededor de la persona; personas en órbita. Los giros usan un círculo invisible (r = 300) centrado en el eje, con `transform-box: fill-box`. Sin animar son idénticos píxel a píxel a los originales.
* **Iconos propios de islas y portadas** (`papiit-ui/`), generados con `tools/generar_iconos_papiit.py`: «triángulo enriquecido» (el **mismo trazado** del triángulo del Hero, en el color del tono, con degradado de volumen, hexágonos, filete interior y destello) y un motivo blanco con varias piezas animadas.
  * Archivos: `icono_<motivo>_<tono>.svg` (animado) e `icono_<motivo>_<tono>_estatico.svg`. Las duraciones son `calc(Ns * var(--k))`.
  * Motivos: `libro`, `capitulo`, `articulo`, `reloj`, `herramientas` (en compilación), `globo`, `blog`, `play`, `pelicula`, `caballete`, `microfono`, `ondas`, `abc`, `lista`, `caja`, `lupa`, `pizarron`, `engrane`, `birrete`, `persona`, `diploma` (posdoctorantes). Tonos: `dorado`, `vino`, `verdeazul`, `difusion`, `naranja`, `rojo`, `amarillo`, `codigo`.
  * Clase: `span.pp-icon.pp-ico-<motivo>_<tono>` (en portadas, además, `.is-static` y `.pp-cover-icon`; en cabeceras, `.pp-head-icon`).
  * Para cambiar o añadir uno: editar `MOTIVOS`/`ICONOS` en el generador, regenerar y añadir sus 5 reglas CSS (base estática, `.is-live`, `.is-static.is-live`, hover y foco de la tarjeta), igual que las existentes.
* **Asignación:** Publicaciones (libro, cuaderno, artículo; portadas: libro, reloj «en dictamen», herramientas «en compilación»); Difusión (globo, play rojo, caballete, micrófono, abc, lista; portadas: globo, pluma «Medium», caballete, ondas «Spotify», play, abc, caja «Zotero», reloj «en prensa»); Participantes (persona, lupa, pizarrón, diploma, engrane, birrete). **Responsables no lleva icono de isla** (decisión del usuario).

### 5.5 Islas (prefijo `pp-`)
* **Fondo de página:** celeste `#E4F0F2` con hexágonos tenues (sobrescribe el `style` blanco del wrapper).
* **Isla:** `.floating-section.pp-island.papiit-reveal.papiit-tone-*`, blanca, bordes redondeados. Abre con la **cabecera petróleo** `.pp-head` (banda con hexágonos y brillo del tono en `::before`, que se extiende ±100vw y la isla recorta; cenefa **repetida** de 4 colores en `::after`) > `.pp-head-icon` + `.pp-head-text` (`h2.pp-title` blanco con filete del tono, `p.pp-subtitle`, `.papiit-count-chip`).
  * Variantes: `.pp-head-center` (sin icono, centrada: hub del Home y Responsables) y `.pp-page-intro` (titular sobre el fondo, fuera de isla: «Directorio de Colaboradores» en Participantes).
* **Tarjetas:** `.card` y `.horizontal-card` con borde celeste; se elevan al pasar el cursor. Las portadas `.papiit-cover` (y `.papiit-cover-h` en horizontales) llevan hexágonos, borde del tono y triángulo diagonal en la esquina. Obras no publicadas: `.is-pending` + `<span class="papiit-cover-ribbon">En proceso</span>`.
* **Botones de acción:** colores semánticos de Bootstrap (YouTube `btn-outline-danger` + `bi-youtube`; Spotify `btn-outline-success`; Repositorio UNAM `btn-outline-primary` + `bi-bank`; EPUB `btn-outline-success` + `bi-download` con `download`; Apple Podcasts morado `#872EC4`) con esquinas de 0.35 rem. Si una tarjeta tiene dos enlaces, el principal lleva `.stretched-link` y el segundo `position-relative z-2` para poder pulsarse aparte.
* **Podcast (Difusión):** una tarjeta por episodio de «Culturas Contemporáneas · CISAN-eando América del Norte» (5 episodios a nov-2026), con resumen breve como el resto de tarjetas (el texto completo queda en Spotify). Sus plataformas van en el componente **`.pp-listen`** (rótulo «Escuchar en» + rejilla de 3 columnas con `a.btn.btn-sm.pp-listen-btn.pp-brand-{spotify|apple|youtube}`, nombre corto y nombre completo en `title`/`aria-label`): botones sobrios (borde celeste, texto petróleo, logo en color de marca) que se rellenan con `--brand` al pasar el cursor. Spotify lleva `.stretched-link`; los demás, `position-relative z-2`. Detalle en `docs/papiit/cambiosSolicitado.md` y `actualizacion_cambios_26nov.md`.
* **Libros (Publicaciones):** tras los publicados, los no publicados por avance: *Cartografías… Estados del arte* (en prensa) → *Mapas hacia el conocimiento digital…* (en prensa; es la antigua bibliografía «Compilación comentada de textos», ya retirada de Difusión) → *Cartografías… Estudios de caso* (en dictamen). Todos con reloj dorado y cinta «En proceso».

* **PDF propios (dic-2026):** cuando no hay enlace al Repositorio UNAM, el PDF se sirve desde `vendor/papiit-pdf/` (servidor de Omeka; **nunca en DigitalOcean, que es solo de Tamazola**). Si pesa mucho, se hace una copia web con los parámetros de `optimizar_pdfs_tamazola.sh` (150 ppi, JPEG 75, linealizada) y el original va a `design/pdf-originales/`. Botón `Leer PDF` (`btn-outline-danger` + `bi-file-earmark-pdf`) con URL absoluta del dominio.
* **Publicaciones relacionadas** (sección 1.4 de `publicaciones.html`, 4-dic-2026): isla final con obras del proyecto antecedente IN303820, con el estilo de «Proyectos anteriores» (tono `.papiit-tone-proyectos` y el icono del globo en la cabecera, agrandado y con halo por `.pp-head .papiit-ico-proyectos`). La descripción del rubro es texto del equipo: no se cambia.

### 5.6 Rendimiento — REGLAS OBLIGATORIAS
Las páginas se trababan al desplazarse en PC modestas y en celular. Las causas y las reglas:
* **Nunca dejar muchos SVG animados corriendo a la vez.** Un SVG animado usado como imagen se regenera en cada fotograma. Todo icono se pinta **estático por defecto** (`_estatico` de `papiit-ui/` y los originales de `papiit-hero/`). La versión animada solo se usa con **`.is-live`**, que pone el **script de cada página**: ~4 s la primera vez que el icono aparece (umbral 0.6) y otros 4 s al pasar el cursor o tocar su tarjeta o cabecera (decisión del usuario: «al aparecer y al tocar»). La capa activa del Hero solo se anima con hover/foco, y la mini navegación con hover.
* **Sin animaciones infinitas sobre dibujos complejos** (se quitó la flotación del icono del sub-hero) y **sin `filter: drop-shadow` en iconos que se animan**.
* **Aparición de islas:** **no usar `animation-timeline: view()`** (se recalcula con cada movimiento del scroll). Es una transición única: el script pone `.papiit-js` en el wrapper y `.is-visible` en cada `.papiit-reveal`, con un respaldo de scroll (`requestAnimationFrame`, se desconecta solo) para las islas que cruzan la pantalla de golpe. Sin script no se oculta nada.
* **`content-visibility: auto`** + `contain-intrinsic-size: auto 900px` en `.pp-island`.
* **Fotos:** `decoding="async"`; **sin `loading="lazy"`** en las de Responsables y Participantes (están visibles al cargar).
* **El script** (unas 60 líneas, Vanilla JS) va al final del wrapper en las 5 páginas, dentro de lo que se pega en Omeka. Respeta `prefers-reduced-motion` y no usa `:is()` en `querySelectorAll` (compatibilidad). La entrada del Hero (`.papiit-enter`, `-2..4`) es una animación CSS única al cargar.

### 5.7 Directorio de Participantes y Responsables
* **Participantes:** grupos de mayor a menor nivel, cada uno en una isla con su contador: **Responsables del proyecto** (`.papiit-lead-card` con foto), **Investigadores**, **Profesores**, **Posdoctorantes**, **Técnicos académicos** y **Estudiantes** (subgrupos `.papiit-group-subtitle` «Posgrado» y luego «Licenciatura»). Orden alfabético por primer apellido dentro de cada grupo.
* **Tarjeta:** `.papiit-person-card` > `.papiit-person-avatar` (iniciales, esquina diagonal) + `h3.papiit-person-name` + `.papiit-person-role` + `.papiit-person-inst` y, si aplica, la nota `.papiit-person-note` («Graduada»).
* **Nombres sin grado académico** (sin Dr., Dra., Mtra., Lic.), también en el `alt` de las fotos (decisión del usuario, 24-nov-2026).
* **Fotos:** solo de los 3 responsables, optimizadas en `papiit-fotos/` (JPG ≤ 480 px, 23–54 KB, recorte cuadrado centrado en el rostro). Nunca enlazar fotos originales de cámara. Al **sustituir** una foto se usa un **nombre nuevo** (p. ej. `_2026`) para evitar la caché; Graciela Martínez-Zalce usa `responsable_graciela_martinez_zalce_2026.jpg` desde el 26-nov-2026 (la anterior queda sin uso).
* **Nombre:** «Alejandro Mercado-Celis» (con guion) en Responsables y Participantes; en Publicaciones y Difusión sigue «Mercado Celis» (decisión del usuario, 26-nov-2026).
* **Orden de Responsables en Participantes:** Alejandro Mercado-Celis primero (petición del usuario), luego Georgina Torres y Graciela Martínez-Zalce.
* **Responsables (`responsables.html`):** las mismas `.papiit-lead-card` con semblanza `.papiit-lead-bio`; tono `equipo`; **sin icono de isla**. Insignias (25-nov-2026): Mercado **«Responsable»**; Graciela Martínez-Zalce y Georgina Araceli Torres **«Responsable asociada»**. Este cambio de cargos es **solo** de esta página: en Participantes los tres siguen como «Responsable» (decisión del usuario). Esta página conserva los grados (Dr., Dra.) en los nombres. No modificar las tarjetas sin petición expresa.

### 5.8 Organización de `style.css`
Índice numerado al inicio: 1 Base · 2 Islas y tarjetas · 3 Tema · 4 Hero · 5 Sub-héroes · 6 Tonos (6a Difusión, 6b Publicaciones) · 7 Directorio · 8 Iconos animados y movimiento · 9 Islas `pp-` · 10 Fondo y cabecera. **Añadir estilos en la sección que corresponde**, no al final.

---

## 6. Tamazola (`src/MuseoTamazola/`)

### 6.1 Rediseño «Tierra y grana» (prefijo `tz-`)
* **Paleta:** barro `#3B2416` (base), grana `#9B1B30`, maíz `#D9A21B` (texto `#8A6410`), agave `#4F6F52`, papel `#F5EDE0`, tinta `#2B1B10`. Tonos `.tz-tone-{grana|maiz|agave}`: Archivo y Fundacionales grana, Consolidación Territorial maíz, Época Contemporánea agave; Museo agave, Memoria Oral grana, Música maíz, Tradiciones agave.
* **Tipografías:** `'Cinzel TZ'` (títulos) y `'Source Sans TZ'` (texto), WOFF2 locales con licencia OFL. **Patrón:** greca escalonada en data URI.
* **Iconos** (`tamazola-ui/`, `tools/generar_iconos_tamazola.py`): marco escalonado + motivo blanco animado: `archivo`, `museo`, `fundacionales`, `territorio`, `contemporanea`, `memoria-oral`, `musica`, `tradiciones` y `emblema_tamazola.svg`; cada uno con versión `_estatico`. Clase `span.tz-icon.tz-ico-<nombre>`; en portadas `.is-static` dentro de `.tz-anim-host` (se anima al pasar el cursor).
* **Componentes:** Home `.tz-hero` (cabezal barro con emblema, cuerpo papel, `.tz-nav-card` con iconos grandes; **sin el GIF** antiguo, decisión del usuario) + hub `.tz-hub-card`; subpáginas `.tz-subhero` + `.tz-subnav` («Inicio» → `/page/inicio`); islas `.tz-section` con `.tz-section-head` y `.tz-count-chip`; tarjetas del Archivo `card-doc-*` con portada `.tz-doc-cover`; tarjetas del Museo `.tz-cover-h`; «Pendiente» es `span.tz-status-pending`.
* **`style.css`:** índice A Base · B Archivo y visor · C Tema · D Rediseño `tz-` (1 Hero, 2 Hub, 3 Sub-hero, 4 Encabezado, 5 Tarjetas del Archivo, 6 Tarjetas del Museo, 7 Visor, 8 Movimiento, 9 Responsive).
* **Rendimiento:** Tamazola **aún no tiene** las optimizaciones de PAPIIT (sección 5.6): su sub-hero flota sin parar (`tz-float`), los iconos de cabecera se animan siempre y `.tz-reveal` usa `animation-timeline: view()`. Si el usuario nota tirones, aplicar las mismas reglas.

### 6.2 Archivo de Bienes Comunales y visor PDF
* Tarjetas con **soporte dual** (Manuscrito original / Transcripción paleográfica): `.btn-doc-orig`, `.btn-doc-trans`, `.btn-doc-disabled`, insignias `.badge-doc-both` / `.badge-doc-single`. Sin `.stretched-link`.
* **Visor:** modal propio en Vanilla JS que pinta el PDF en `<canvas>` con **PDF.js** (`/application/asset/vendor/pdfjs/`, respaldo local), sin botones de descarga ni impresión y con el menú contextual bloqueado. Configuración: `disableStream: true`, `disableAutoFetch: true`, `rangeChunkSize: 262144`, precarga de la página siguiente y lienzo limitado a densidad 2×.
* **PDF en DigitalOcean Spaces** (bucket `omeka-tamazola-media`, `sfo3`, CORS GET/HEAD `*`, rangos HTTP):
  * `original/` = escaneos maestros a 300 ppi que usa Omeka. **No se modifican ni se borran.**
  * `web/` = copias con el **mismo nombre** a 150 ppi, JPEG 75, imágenes deduplicadas y **linealizadas** (`tools/optimizar_pdfs_tamazola.sh`): 82 PDF, 1 525 → 255 MB.
  * El visor usa siempre `web/` (`normalizePdfUrl()`) con **respaldo automático a `original/`** si la copia falla (Spaces responde **403** cuando un archivo no existe). El CSV `Archivo_LinksPDFs.csv` sigue apuntando a `original/`. Un PDF nuevo se sube a `original/` y se pasa por el script antes de enlazarlo.
  * Documentación: `docs/tamazola/Rediseño_y_optimizacion_pdfs_tamazola.md`, `optimizaciones_visor_pdf.md`, `documentacion_limpieza_y_borrado_de_archivos_pdf_en_omeka.md` e `informe_optimizacion_pdfs.csv`.

---

## 7. Despliegue
* **Servidor:** `132.248.159.9` (Ubuntu, Apache), Omeka en `/var/www/omeka/`. SSH con el usuario `omekaadmin` **por llave**.
* **`vendor/` pertenece a `www-data`** y `sudo` pide contraseña. Flujo:
  1. **La IA** sube con `rsync -a --chmod=D755,F644 assets/vendor/<carpeta>/ omekaadmin@132.248.159.9:<carpeta>/` (usar `--delete` al reemplazar una carpeta) y compara los SHA-256 local y remoto.
  2. **El usuario** ejecuta el paso con `sudo`: `ssh -t omekaadmin@132.248.159.9 'V=/var/www/omeka/application/asset/vendor; sudo cp -r ~/<carpeta> $V/ && sudo chown -R www-data:www-data $V/<carpeta>'` (para reemplazar, antes `sudo rm -rf $V/<carpeta>`).
  3. **La IA** comprueba con `curl` que respondan HTTP 200 en `https://mediateca.iibi.cisan.unam.mx/application/asset/vendor/<carpeta>/...` y borra la carpeta temporal.
* **Regla:** no modificar ni borrar archivos existentes de Omeka sin confirmación del usuario.
* **Instalado (24-nov-2026):** `papiit-hero` (16), `papiit-anim` (32), `papiit-ui` (42, sin los 2 del diploma), `papiit-fotos` (3), `tamazola-ui` (23), `pdfjs`, y los ya sin uso `papiit-difusion` (15) y `papiit-publicaciones` (5).
* **Spaces:** la IA puede escribir con `s3cmd`, **solo en `web/`**.
* **HTML y CSS** no se suben por SSH: el usuario los pega en Omeka (CSS Editor y bloques HTML), quitando el bloque «BORRAR PARA PRODUCCIÓN». El `<script>` de rendimiento de PAPIIT va **dentro** del contenido y sí se pega.

---

## 8. Herramientas (`tools/`)
| Herramienta | Uso |
| :--- | :--- |
| `generar_iconos_papiit.py` | Iconos triángulo de islas y portadas → `assets/vendor/papiit-ui/` |
| `generar_iconos_animados_papiit.py` | Versiones animadas de los iconos de diseño del Hero → `papiit-anim/` (`--solo proyectos`: solo el icono de «Proyectos anteriores») |
| `generar_icono_proyectos_papiit.py` | Icono de «Proyectos anteriores» (activo y reposo) → `papiit-hero/`; `--bocetos DIR` escribe las variantes A y B |
| `generar_iconos_tamazola.py` | Iconos y emblema de Tamazola → `tamazola-ui/` |
| `optimizar_pdfs_tamazola.sh` | Copias web de los PDF (`original/` → `web/`), reanudable, con informe CSV |
| `limpieza_css/cssclean.py`, `dedupe.py`, `fmt.py` | Quitar reglas sin uso, declaraciones sobrescritas y formatear los `style.css`. Solo evalúan lo que va dentro del wrapper. Si el JS crea clases nuevas, añadirlas a `JS_CLASSES`. Verificar siempre con capturas antes/después |
| `legacy/` | Scripts de un solo uso ya aplicados |

Los SVG generados **no se editan a mano**: se cambia el generador y se regenera.

---

## 9. Verificación y pruebas locales
* **Capturas:** Firefox headless con perfil temporal (`firefox --headless --no-remote --profile <dir> --window-size=1600,2400 --screenshot salida.png file://...`). Con `file://`, reescribir las rutas relativas a absolutas en una copia de la página (en el scratchpad). También sirve `python3 -m http.server` desde la raíz.
* **Animaciones en capturas:** la captura se toma al cargar, cuando las entradas (`.papiit-enter`, `.tz-enter`) todavía están en opacidad 0: añadir en la copia `<style>*{animation:none!important;transition:none!important}</style>`.
* **Interacción real:** Firefox con `--marionette` y un cliente Python mínimo. El puntero simulado **no genera `:hover`**: probar con `:focus-within` (enfocar el enlace de la tarjeta). `html` tiene `scroll-behavior: smooth`: desplazarse con `behavior: 'instant'` o los saltos se interrumpen.
* **Comparación:** `magick compare -metric AE` (los iconos animados dan unos pocos cientos de píxeles de ruido entre capturas idénticas).
* **Cuidado con scripts que reescriben archivos:** proteger con `if __name__ == "__main__"` y comprobar el balance de `<div>` (contando también los `<div` partidos en dos líneas) después de cualquier transformación del HTML.

---

## 10. Estado y decisiones vigentes (1-dic-2026)
**Decisiones del usuario que no se vuelven a proponer:** banner de Lively visible; Hero e iconos de diseño de PAPIIT intactos; Ponencias en rojo YouTube; Responsables sin icono de isla; sin GIF en el Home de Tamazola; iconos «al aparecer y al tocar»; nombres del directorio sin grado; Posdoctorantes en naranja `#EA5B0C`; «Mercado-Celis» solo en Responsables y Participantes; foto sustituida con nombre nuevo; botones del podcast «Escuchar en»; sección «Proyectos anteriores» en verde azulado con icono de globo + iconos culturales (variante A), 5.ª tarjeta del Hero en 5 columnas iguales y tarjeta del hub a ancho completo (estas dos aún sin aplicar).

**Documentos de sesión** (todos cerrados): `docs/papiit/actualizacion Iconos.md`, `docs/papiit/actualizacion_responsables_participantes.md`, `docs/tamazola/Rediseño_y_optimizacion_pdfs_tamazola.md`, `docs/papiit/cambiosSolicitado.md` (solicitud de cambios del equipo con lo pedido y lo hecho, 25-nov-2026), `docs/papiit/actualizacion_cambios_26nov.md` (solicitud `cambiosSolicitados_26Nov.md`: Mercado-Celis, Apple Podcasts, Tsanda Nieto a posgrado, foto nueva, libros y bibliografía), `docs/papiit/plan_seccion_proyectos_anteriores.md` (plan por fases de la sección nueva) y `docs/papiit/actualizacion_proyectos_anteriores.md` (icono y página de prueba, 1-dic-2026), `docs/papiit/actualizacion_publicaciones_relacionadas.md` (libro «Mapas» publicado, rubro «Publicaciones relacionadas» y PDF propios, 4-dic-2026).

**Pendiente:**
* **Proyectos anteriores:** aprobar la página de prueba; recibir el contenido del IN303820; después aplicar las fases 4 a 7 del plan (Hero en 5 columnas, hub, mini navegación de las 4 subpáginas, mover la página fuera de `test/`, crear la página en Omeka y subir los 4 SVG nuevos al servidor). **No tocar las demás páginas hasta que el usuario lo pida.**
* Instalar en el servidor `papiit-fotos/responsable_graciela_martinez_zalce_2026.jpg` (la IA no pudo subirla en la sesión del 26-nov: permiso de SSH denegado) y luego pegar en Omeka `responsables.html`, `participantes.html`, `publicaciones.html` y `productosDeDifusionYDivulgacion.html`.
* Instalar en el servidor los 2 iconos nuevos del diploma (`icono_diploma_codigo*.svg`): ya están en `~/papiit-ui/` (44 archivos, SHA-256 verificado); reemplazar `vendor/papiit-ui` con el comando de la sección 7.
* Borrar las carpetas temporales del servidor `~/papiit-anim`, `~/papiit-hero-reposo`, `~/papiit-ui` y `~/tamazola-ui` (tras comprobar con `curl`).
* Pegar en Omeka el `style.css` de PAPIIT (incluye Posdoctorantes y el botón de Apple Podcasts), `participantes.html` (grados, Posdoctorantes, Salvador, Oscar, Mercado primero), `responsables.html` (cargos) y `productosDeDifusionYDivulgacion.html` (5 episodios de podcast).
* **Subir al servidor** (no se pudo el 4-dic: el servidor no respondía): `papiit-pdf/` y los 4 SVG de `proyectos` (`papiit-hero/icono_proyectos_*`, `papiit-anim/hero_icono_proyectos_*`); luego pegar `style.css` y `publicaciones.html` (libro «Mapas» publicado, isla «Publicaciones relacionadas»). Detalle en `docs/papiit/actualizacion_publicaciones_relacionadas.md`.
* Pregunta abierta al usuario: en `responsables.html` la isla se titula «Investigadores» aunque las insignias ya dicen «Responsable / Responsable asociada»; decidir si se cambia a «Responsables del proyecto».
* Escribir el `.md` de sesión del rediseño de islas, iconos y rendimiento de PAPIIT (23-24 nov) si el usuario lo quiere como entregable.
* Opcional: aplicar a Tamazola las reglas de rendimiento de la sección 5.6.
* Opcional: decidir si se borran del repositorio y del servidor `papiit-difusion/` y `papiit-publicaciones/`, que ya no se usan.
