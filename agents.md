# CONTEXTO DE DESARROLLO FRONTEND: PROYECTO PAPIIT PARA OMEKA S
**Propósito de este archivo:** Este documento es una base de conocimiento diseñada para que cualquier asistente de Inteligencia Artificial (IA) pueda continuar el desarrollo del frontend de este proyecto en otra computadora, manteniendo la coherencia visual, técnica y estructural sin perder contexto.

---

## 1. Información General del Proyecto
* **Proyecto:** PAPIIT IG300724 "Comunidades digitales emergentes de creación de conocimiento".
* **Institución:** UNAM (Universidad Nacional Autónoma de México) / IIBI / CISAN.
* **Objetivo:** Maquetar la interfaz pública (Frontend) que se inyectará en el CMS **Omeka S v4.2.0**.
* **Sitio público:** `https://mediateca.iibi.cisan.unam.mx` (sitio PAPIIT: `/s/papiit/`, sitio Tamazola: `/s/museo-Tamazola/`). **Usar siempre este dominio en enlaces absolutos**; la IP `132.248.159.9` está obsoleta para enlaces y no debe volver a aparecer en `src/PAPIIT/`.
* **Tema de Omeka S en uso:** **Lively** (`/themes/lively/`). El CSS personalizado de cada sitio se carga mediante el módulo **CSS Editor** (`/s/<sitio>/css-editor`), después del CSS del tema.
* **Contenido de Autoridad:** Todos los recursos, textos y enlaces oficiales provienen del archivo `docs/papiit/Omeka_colecciones.md`. **Regla estricta:** No inventar contenido de relleno, métricas ni secciones que no existan en el documento base.

---

## 2. Pila Tecnológica y Estructura
* **HTML:** HTML5 puro. El código HTML se inyecta directamente en Omeka, por lo que NO debe llevar las etiquetas `<html>`, `<head>` o `<body>`. Todo se envuelve en un contenedor principal `<div class="container-fluid px-0 papiit-theme-wrapper">` (o `.tamazola-theme-wrapper`).
* **CSS:** CSS Vanilla.
* **Frameworks Externos (vía CSS):** 
  * Bootstrap v5.3.8
  * Bootstrap Icons v1.11.3
  * *Nota para la IA:* Estos frameworks se cargan localmente usando `@import` al inicio del archivo `style.css` (`/application/asset/vendor/...`). El tema Lively **no** carga Bootstrap por sí mismo: depende de esos `@import`.
* **Recursos propios instalados en el servidor** (carpeta `vendor/`, ver sección 7):
  * `/application/asset/vendor/papiit-hero/`: iconos de sección, logos institucionales y fuentes (Antonio Bold, Roboto) del rediseño PAPIIT 2026. Copia local: `assets/vendor/papiit-hero/`.
  * `/application/asset/vendor/pdfjs/`: Mozilla PDF.js (`pdf.min.js`, `pdf.worker.min.js`, `cmaps/`) para los visores PDF. Copia local: `assets/vendor/pdfjs/`.
* **Rutas duales producción/local en CSS (patrón obligatorio para recursos propios):** cada `url()` declara dos capas; el navegador ignora la que no exista, así que el mismo `style.css` funciona en local y en Omeka sin editar rutas:
  ```css
  background-image: url("/application/asset/vendor/papiit-hero/logo_unam.svg"), url("../../assets/vendor/papiit-hero/logo_unam.svg");
  /* En @font-face se usa la lista de src, que también hace fallback: */
  src: url('/application/asset/vendor/papiit-hero/antonio-bold.ttf') format('truetype'), url('../../assets/vendor/papiit-hero/antonio-bold.ttf') format('truetype');
  ```
* **Probar en local:** servir el repositorio con `python3 -m http.server 8000` desde la raíz y abrir `http://localhost:8000/src/PAPIIT/papiit.html`. Con `file://` Firefox bloquea las fuentes de carpetas superiores.
* **Regla Estricta de Buenas Prácticas (Separación de Estilos vs HTML):**
  * **Prohibido saturar el HTML con atributos `style="..."` repetitivos.** Toda regla visual recurrente (dimensiones de cajas, recuadros de iconos, bordes coloreados, gradientes temáticos, tamaños de fuente, transformaciones, sellos y botones) **debe definirse obligatoriamente como clase CSS semántica en su respectivo archivo `style.css`**, encapsulada bajo el wrapper correspondiente (`.tamazola-theme-wrapper` o `.papiit-theme-wrapper`).
  * **Motivos de arquitectura y compatibilidad:**
    1. Mantiene el HTML ligero, limpio y legible.
    2. Previene que el filtro de seguridad de Omeka S (*HTML Purifier*) mutile o borre estilos en línea complejos (como variables `var()`, funciones `rgba()`, o transiciones).
    3. Permite declarar de forma estricta los estados `:hover` y `:focus` con `color: #ffffff !important;` (imposibles de declarar en atributos `style`).
    4. Garantiza que cualquier ajuste visual global futuro se realice en una sola línea de CSS y no editando decenas de tarjetas en el HTML.

---

## 3. Identidad Visual y UI/UX
* **Enfoque de Diseño:** Rigurosamente académico, formal, simétrico, limpio y de alto perfil institucional.
* **Paleta de Colores Oficial (Obligatoria):**
  * **Azul Primario (Institucional):** `#0a3663` (Para encabezados, banners, tipografía fuerte).
  * **Azul Secundario (Interactivos):** `#0d47a1` (Para botones y elementos hover).
  * **Azul Acento:** `#1565c0` (Para detalles y pre-títulos).
  * **Fondo Principal:** `#f8f9fa` (Gris/Azul muy suave para contraste con tarjetas blancas).
  * *Regla:* **Prohibido** usar colores naranjas (`#ee8219`) o amarillos arbitrarios, así como diseños tipo *Glassmorphism*. **Excepción oficial:** la paleta del rediseño PAPIIT 2026 (abajo), que sí incluye dorado y terracota por diseño institucional. Esos colores **no** deben "corregirse".
* **Paleta Oficial PAPIIT 2026** (fuente: `design/papiit-2026/Final_el completo.pdf`; variables en `.papiit-theme-wrapper`):
  * **Azul petróleo (base institucional):** `#013E4C` (`--papiit-petroleo`). **Celeste:** `#84C2CC` (`--papiit-celeste`).
  * **Título:** dorado `#DDAA04` (línea 1) y naranja `#D3530F` (línea 2). **Código del proyecto:** `#EA5B0C`.
  * **Color por sección** (cada sección tiene su color; clases `.papiit-sec-*` definen `--papiit-theme`, `--papiit-theme-dark`, `--papiit-theme-light` y `--papiit-theme-glow`):
    | Sección | Clase | Principal | Oscuro | Claro (sobre fondo oscuro) |
    | :--- | :--- | :--- | :--- | :--- |
    | Publicaciones | `.papiit-sec-publicaciones` | `#B08900` | `#725915` | `#F9BA0D` |
    | Difusión y divulgación | `.papiit-sec-difusion` | `#00546C` | `#00242C` | `#00A6C2` |
    | Responsables | `.papiit-sec-responsables` | `#91230D` | `#5B150B` | `#E2553A` |
    | Participantes | `.papiit-sec-participantes` | `#D3530F` | `#9A3915` | `#EF7A4E` |
  * **Regla del texto institucional:** el texto descriptivo del proyecto va **siempre en azul petróleo `#013E4C`, nunca en gris** (`#706F6F`, `#6c757d`…), ni animado.
  * El cian de Difusión casi coincide con el fondo petróleo: sobre fondos oscuros usar su tono claro o un halo celeste para dar contraste.
* **Tipografías PAPIIT 2026 (locales, sin CDN):** `'Antonio PAPIIT'` (Antonio Bold) para títulos, etiquetas y pestañas en mayúsculas; `'Roboto PAPIIT'` (400 y 500) para el texto descriptivo.

---

## 4. Patrones de Diseño (Componentes)
Para mantener la coherencia visual con el resto del sitio, se deben seguir estos patrones:

### A. Tarjetas Grid Verticales (Formal Cards)
Se utiliza un diseño de tarjeta sólida blanca (`bg-white`) para mostrar elementos en grillas de varias columnas.
* **Clases Bootstrap usadas:** `card border-0 shadow-sm rounded-4 h-100 p-4`.
* **Estructura de la tarjeta:**
  1. Pre-título pequeño (`.text-uppercase`, color Acento).
  2. Título principal (`h5.fw-bold.text-primary`).
  3. Texto descriptivo (`p.small.text-muted.flex-grow-1`).
  4. Botón interactivo anclado al fondo (`.mt-auto`).

### B. Tarjetas Horizontales de Recursos (Horizontal Cards)
Utilizadas en las subcolecciones para mostrar ítems de forma apaisada, ideales para detallar publicaciones o videos de difusión.
* **Estructura HTML:**
  - Contenedor principal: `.horizontal-card` con la clase de Bootstrap `.position-relative`.
  - Columna izquierda (`col-md-4 col-lg-3 col-xl-2 cover-column`): Contiene un gradiente temático (`.cover-book`, `.cover-chapter`, `.cover-article`, `.cover-web`, `.cover-ponencia`, etc.), un lomo de libro decorativo (`.cover-spine`) y un icono centrado. **Nota:** Si el icono está sobre un fondo oscuro, usar `text-white` para evitar pérdida de contraste.
  - Columna derecha (`col-md-8 col-lg-9 col-xl-10`): Contiene el `.card-body` con título, autores, lorem ipsum (si no hay texto oficial), y el botón de acción.
* **Comportamiento Clickable (Importante):** Por defecto, no usar `.stretched-link` en los botones dentro de estas tarjetas si se requiere que el botón de acción sólo se ilumine/anime cuando el cursor pasa exactamente sobre él. Usar `.stretched-link` hará que toda la tarjeta actúe como botón y la animación del botón se disparará prematuramente.
* **Hover Micro-Animations:** Al pasar el cursor por cualquier parte de la tarjeta, esta realiza una traslación hacia arriba (`translateY(-4px)`) y gana sombra.

### C. Footer Institucional (Floating Island)
* **Diseño:** No es un footer anclado al fondo clásico. Es una sección flotante (`floating-section shadow-sm rounded-4 bg-white p-4 mx-3 mx-lg-5 mb-4`) sin bordes (`border: none;`), diseñada como una "isla" flotante final.
* **Contenido:** Contiene el nombre del proyecto (PAPIIT IG300724), dependencia (IIBI / CISAN UNAM) y dirección física. **Prohibido** incluir datos de contacto (teléfono, email) en el footer según requerimiento.

### D. Botones de Redirección y Acciones
Los recursos multimedia (como Spotify o YouTube) o enlaces académicos se manejan con botones con iconos explícitos y colores semánticos:
* **YouTube:** `btn-outline-danger` + `bi-youtube` (para ponencias o videos).
* **Spotify:** `btn-outline-success` + `bi-spotify` (para podcasts de audio).
* **Repositorio UNAM:** `btn-outline-primary` + `bi-bank` (para visualización/lectura de PDFs).
* **Descargas directas (EPUB):** `btn-outline-success` + `bi-download` con atributo `download`.
* **Botones Principales (Hub):** Clases customizadas (`btn-hero-primary`, `btn-hero-accent`, `btn-hero-warning`, `btn-hero-indigo`) creadas en `style.css` que aseguran colores sólidos e íconos.

### E. Tarjetas de Archivo Histórico con Soporte Dual (Bienes Comunales)
Diseñadas para acervos documentales con manuscritos históricos y transcripciones paleográficas.
* **Clases en `style.css`:**
  - Contenido: `.card-doc-title`, `.card-doc-meta`, `.card-doc-desc`.
  - Portadas y Años: `.card-doc-cover`, `.card-doc-cover-verde`, `.card-doc-cover-cafe`, `.card-doc-cover-pastel`, `.card-doc-cover-accent`, `.card-doc-year`.
  - Barra de versiones: `.doc-version-bar`, `.doc-version-label`.
  - Badges de estado: `.badge-doc-both` (ambas versiones disponibles), `.badge-doc-single` (solo transcripción).
  - Botones de acción: `.btn-doc-orig` (manuscrito original), `.btn-doc-trans` (transcripción paleográfica), `.btn-doc-disabled` (versión no digitalizada aún).
* **Regla de Clic (Sin `.stretched-link`):** Dado que cada tarjeta ofrece dos acciones distintas (*Original* vs *Transcripción*), **está prohibido usar `.stretched-link` en estas tarjetas** para evitar solapamiento de enlaces en el contenedor.

### F. Hero Banners y Sellos Institucionales (Tamazola y PAPIIT)
* **Contenedor Principal:** `.hero-banner-container` con padding vertical y aislamiento de capas z-index.
* **Tipografía Formal:** Títulos de impacto formal con `.hero-serif-title` y `.hero-title-main`.
* **Separadores y Bajadas:** Líneas decorativas con `.accent-divider`, y textos introductorios con `.hero-lead-description` y `.hero-text-secondary`.
* **Sellos Circulares Decorativos:** Construidos con doble anillo concéntrico (`.hero-seal-outer` con borde punteado suave, y `.hero-seal-inner-museo` o `.hero-seal-inner-archivo` con degradado translúcido). Sus dimensiones e iconos están estrictamente tipados en `style.css`.
* **Badges Temáticos:** `.badge-hero-museo`, `.badge-hero-archivo`, `.badge-hero-tamazola`.
* **Cajas de Icono para Títulos de Sección:** Bloques rectangulares `.section-badge-box` con variantes cromáticas (`-primary`, `-secondary`, `-verde`, `-cafe`, `-pastel`) y subtítulos con `.section-subtitle`.

### G. Hubs de Navegación Principal (Cards de Acceso Directo)
* **Diseño:** Tarjetas de acceso a colecciones principales (`.hub-card-archivo`, `.hub-card-museo`) con borde lateral distintivo de color (ej. `#8b4513` para archivo comunal, `#2e7d32` para museo).
* **Iconos en Círculo:** `.hub-icon-circle-archivo` y `.hub-icon-circle-museo` con centrado flexbox estricto y sin espacios en blanco (usando `&zwj;`).
* **Botones de Redirección:** `.btn-hub-archivo` y `.btn-hub-museo` con estados `:hover` forzados a `color: #ffffff !important;` y leve elevación (`translateY(-2px)`).

### H. Hero Interactivo del Home PAPIIT (rediseño 2026, `papiit.html`)
Replica el storyboard de 5 estados del PDF maestro. **100% CSS, sin JavaScript.**
* **Contenedor:** `.papiit-hero` (isla redondeada, con `mt-4 mb-5`).
* **Altura compacta (22 de noviembre de 2026):** la isla completa debe caber en una pantalla de 1080p (unos 790 px de alto en 1920 px y 820 px en 1366 px; antes medía unos 1 200 px). Para lograrlo se redujeron los rellenos del cabezal (1.1 rem) y del cuerpo (1.75 rem), los logos, el título (máx. 2.4 rem), la caja de texto y las pestañas. **No volver a agrandarlos** sin comprobar la altura. En escritorio, las pastillas IIBI · CISAN · UNAM van a la derecha del texto de colaboración.
* **Cabezal:** `.papiit-hero-head`, con fondo petróleo y el patrón isométrico en data URI. Dentro van la cinta gris `.papiit-hero-ribbon`, los logos `.papiit-logos` > `.papiit-logo.papiit-logo-{unam|iibi|cisan|dgapa}` (spans con `background-image`) y el título `h1.papiit-hero-title` con `.papiit-title-line-1` y `.papiit-title-line-2`.
* **Cuerpo:** `.papiit-hero-body`, con el patrón celeste. Contiene:
  * El sello `.papiit-project-tag` (eyebrow, `PAPIIT` e `IG300724`, con corte diagonal mediante `clip-path`).
  * La franja `.papiit-color-stripe` y la leyenda enlazada `.papiit-project-legend` > `a.papiit-legend-item.papiit-sec-*`.
  * La caja institucional `.papiit-desc-box`, formada por `.papiit-desc-header`, `.papiit-desc-lead`, `.papiit-desc-text` y `.papiit-desc-collab` con las pastillas `.papiit-desc-chip`.
* **Navegación de 4 tarjetas:** `.papiit-nav-card.papiit-sec-*` (`col-6 col-lg-3`, 2×2 en móvil). Cada tarjeta tiene:
  * `a.papiit-nav-icon`, con dos capas: `.papiit-icon-rest` (reposo, SVG `_reposo` de cada sección a escala 1.08) y `.papiit-icon-active` (activo, SVG `_activo`, que parte de escala 0.65).
  * **Tamaño del icono:** `--papiit-nav-icon-size: min(130cqw, 250px)` (la tarjeta tiene `container-type: inline-size`). El solape con la pestaña es `calc(var(--papiit-nav-icon-size) * -0.26)`, proporcional al propio icono. En escritorio, `.papiit-nav-row` lleva `margin-top: -1.75rem` para aprovechar el aire que el cuadro reserva a la animación. Ese valor está comprobado con el hover forzado: si se sube más, el icono activo choca con la caja de texto.
  * `.papiit-nav-tab`, la pestaña con apuntador diagonal en `::before` y `clip-path`, que contiene `a.papiit-nav-label.stretched-link`.
* **Estados:** `:hover` y `:focus-within` sobre la tarjeta hacen que el icono crezca, la tarjeta suba 6 px y la pestaña tome `--papiit-theme`. Se respeta `prefers-reduced-motion`.
* **Animación igual en las 4 secciones:** el reposo (líneas blancas) se funde con el activo (líneas oscuras) mientras crece. En Responsables y Participantes el triángulo del SVG activo viene ~5 % más pequeño y desplazado, lo que producía un «salto» (triángulo doble) al inicio del hover. Se compensa solo con CSS en `.papiit-icon-active`: `background-size: 105.7%` / `background-position: 49.6% 49.9%` (Responsables) y `105%` / `48.5% 51.3%` (Participantes). Difusión ya coincide con Publicaciones. **Si se reemplaza un SVG activo, volver a medir su triángulo** y ajustar o quitar esa compensación.
* **Verificar animaciones:** para revisar el hover sin ratón, se puede forzar el estado activo con una copia del HTML en el scratchpad, o simular la transición cuadro a cuadro (0–450 ms) aplicando las curvas `ease` y `cubic-bezier(0.25, 1, 0.5, 1)` con estilos fijos.
* **Área clicable del icono:** el cuadro del icono es más ancho que su columna (130 %), por lo que lleva `pointer-events: none` y solo su `::after` central recibe el clic. Así no se activa la tarjeta vecina.
* **Hub inferior:** `.papiit-hub-card.papiit-sec-*` con `.papiit-hub-icon` y el botón `.btn-papiit-theme`.

### I. Hero de Subpáginas PAPIIT (`coleccionesPAPIIT/*.html`)
Misma identidad que el Home, con el **icono de la sección como protagonista** y un indicador de página actual.
* **Contenedor:** `.papiit-subhero` (sin clase de sección en el contenedor; ver sección J).
* **Franja de logos compacta:** `.papiit-subhero-logos` (reutiliza `.papiit-logos`) junto a `.papiit-subhero-project`, que se oculta en móvil.
* **Bloque principal:** `.papiit-subhero-main.papiit-sec-*` (petróleo, patrón, halo del color de la sección y barra lateral de color). Contiene:
  * `.papiit-subhero-eyebrow`.
  * `h1.papiit-subhero-title`, cuya segunda línea va en un `<span>` con el tono claro de la sección.
  * `.papiit-subhero-marker`, formado por `.papiit-subhero-stripe` y la insignia `.papiit-here-badge` («Estás aquí»).
  * `.papiit-subhero-desc`, con la variante `-long` para textos largos.
  * `.papiit-subhero-figure` > `.papiit-subhero-icon.papiit-ico-*`, con flotación suave. El anillo punteado se retiró por petición del usuario: **no reintroducirlo**.
* **Mini navegación:** `.papiit-subnav` > `.papiit-subnav-item.papiit-sec-*`.
  * La sección actual es un `<span>` con `.is-current` y **no es enlace**.
  * Las demás son `<a>` en gris (`grayscale`) que recuperan su color con `:hover`.
* Los textos de cada Hero son los oficiales que ya existían; no inventar nuevos.

### J. Iconos de Sección (SVG en `papiit-hero/`)
* **Archivos:** `icono_{publicaciones|difusion|responsables|participantes}_activo.svg` e `icono_{publicaciones|difusion|responsables|participantes}_reposo.svg`.
  * **Reposo:** triángulo con el dibujo **en líneas blancas y contenido dentro del triángulo** (página 1 del PDF). Los cuatro comparten `viewBox` de 605.25 u, así que se alinean igual.
  * Los SVG activos de Difusión, Responsables y Participantes traían escondido un **primer grupo `<g>` fuera del `viewBox`**: es la versión de reposo del diseño. Los `_reposo.svg` de esas tres secciones se extrajeron de ese grupo (sin redibujar), con el mismo encuadre que el de Publicaciones. No sirve pintar de blanco el dibujo del activo: sus flechas y engranes salen del triángulo y desaparecen sobre el fondo claro.
* **Marco común:** los SVG tienen el `viewBox` normalizado a un marco cuadrado de 520 u centrado en el triángulo, así que todos se alinean igual con `background-size: contain`.
* **Clases independientes `.papiit-ico-{seccion}`** (usar en componentes nuevos): ponen el `background-image` directamente sobre el elemento. **Evitar** selectores del tipo `.papiit-sec-X .icono` cuando haya secciones anidadas (por ejemplo, la mini navegación dentro de un Hero de sección), porque el ancestro más externo puede imponer el icono equivocado.
* **Logos:** `logo_{unam|iibi|cisan|dgapa}.svg`, separados de `logos_institucionales.svg`.
* Los SVG originales de Illustrator de 2 a 6 MB (cinta, cabezal y fondos) **no se usan**: se reconstruyeron con CSS, texto real y un patrón de ~1 KB en data URI.

### K. Iconos y Tonos de Difusión y Divulgación (`productosDeDifusionYDivulgacion.html`)
Fuente: `design/iconos-extras/` (diseñadora, 2026). **Los colores son definitivos; los iconos aún pueden cambiar.** Para cambiar un icono, reemplazar el SVG en `assets/vendor/papiit-difusion/` conservando el nombre; no hay que tocar el HTML ni el CSS.
* **Paleta por subsección** (clases `.papiit-tone-*`, que definen `--tone` y `--tone-ink`):
  | Subsección | Clase | Pantone | `--tone` | `--tone-ink` (texto) |
  | :--- | :--- | :--- | :--- | :--- |
  | Blogs, Wikis y Sitios Web | `.papiit-tone-sitios` | P120-16U | `#00546C` | `#00546C` |
  | Ponencias | `.papiit-tone-ponencias` | Rojo YouTube (la diseñadora proponía P34-16U `#D3530F`) | `#D32F2F` | `#B71C1C` |
  | Presentaciones de Libro | `.papiit-tone-presentaciones` | P11-16U | `#B08900` | `#866900` |
  | Podcast | `.papiit-tone-podcast` | P3282C | `#00837B` | `#006A63` |
  | Glosarios | `.papiit-tone-glosarios` | P3965C | `#EDDB00` | `#7A7100` (el amarillo no se lee como texto) |
  | Bibliografías | `.papiit-tone-bibliografias` | P47-8U | `#91230D` | `#91230D` |
* **Caja de la subsección:** `.papiit-section-badge.papiit-tone-*` > `span.papiit-section-badge-icon.papiit-dicon-seccion-*`. Sustituye a las antiguas cajas `250×120` con `style=""` y un `bi-*` semitransparente.
  * Los `seccion_*.svg` son **solo el icono en blanco, sin recuadro**: el color lo pone la caja. Se retiró el cuadrado de color que traían de origen porque, sobre la caja, se veía como un doble fondo. Si la diseñadora entrega versiones nuevas, también hay que quitarles ese cuadrado (el `<rect>` de 387×387).
  * En Glosarios (blanco sobre amarillo) el icono lleva una sombra más marcada para dar contraste.
* **Título de la subsección:** el `h2` lleva `.papiit-section-title.papiit-tone-*`, que le pone un filete lateral del color del tono.
* **Portada de tarjeta:** `.papiit-cover.papiit-tone-*` (gris `#EDEDED`, el gris de la diseñadora, con borde inferior del tono) > `span.papiit-cover-icon.papiit-dicon-tarjeta-*` y `span.papiit-cover-label`. Sustituye a `.cover-web`, `.cover-ponencia`, `.cover-podcast`, etc. en esta página.
* **Iconos disponibles (`.papiit-dicon-*`):**
  * Secciones: `seccion-sitios-web`, `seccion-ponencias`, `seccion-presentaciones`, `seccion-podcast`, `seccion-glosarios`, `seccion-bibliografias`.
  * Tarjetas: `tarjeta-sitio-web`, `tarjeta-medium`, `tarjeta-video`, `tarjeta-presentacion`, `tarjeta-spotify`, `tarjeta-youtube`, `tarjeta-glosario`, `tarjeta-zotero`, `tarjeta-en-prensa`.
* **Cómo se optimizaron:** los SVG de la diseñadora traían un PNG incrustado solo para la sombra (150 KB–1 MB por archivo). Se quitaron ese PNG y el fondo gris, y la sombra se recreó con `filter: drop-shadow(...)`, de modo que cada icono pesa entre 0.5 y 4 KB. El archivo `iconosextras_Mesa de trabajo 1.svg` es solo la muestra de la paleta.
* Los botones de acción siguen la convención semántica de la sección D (YouTube en rojo, Spotify en verde, etc.); no se recolorearon.
* **Ponencias (decisión del usuario):** sus tarjetas usan el estilo nuevo (`.papiit-cover`), pero con el icono de Bootstrap **`bi-youtube`** (`i.bi.bi-youtube.papiit-cover-bi`) en lugar de un SVG, y todo el tono de la isla (caja, filete del título, icono, borde y esquina) en **rojo YouTube `#D32F2F`**. `.papiit-cover-bi` permite usar cualquier icono `bi-*` dentro de una portada nueva y lo colorea con `--tone`. El SVG `tarjeta_video.svg` queda disponible, pero no se usa.


### L. Iconos y Tonos de Publicaciones (`publicaciones.html`)
Mismo sistema que el componente K (`.papiit-tone-*`, `.papiit-section-badge`, `.papiit-section-title`, `.papiit-cover`), aplicado a las **tarjetas horizontales**.
* **Tonos:**
  | Isla | Clase | Color |
  | :--- | :--- | :--- |
  | Libros | `.papiit-tone-libros` | dorado `#B08900` (texto `#866900`) |
  | Capítulos de Libro | `.papiit-tone-capitulos` | vino `#91230D` |
  | Artículos Académicos | `.papiit-tone-articulos` | verde azulado `#00837B` (texto `#006A63`) |
* **Iconos en `assets/vendor/papiit-publicaciones/`**, derivados de `design/iconos-extras/` y recoloreados:
  * `seccion_libros.svg` (libro abierto, blanco).
  * `seccion_capitulos.svg` (cuaderno, blanco).
  * `tarjeta_libro.svg` (dorado).
  * `tarjeta_libro_dictamen.svg` (reloj de arena, dorado).
  * `tarjeta_capitulo.svg` (vino).
  * Clases: `.papiit-dicon-seccion-libros`, `-seccion-capitulos`, `-tarjeta-libro`, `-tarjeta-libro-dictamen`, `-tarjeta-capitulo`.
* **Iconos de Bootstrap** donde el diseño no tiene equivalente:
  * Caja de Artículos: `i.bi.bi-file-earmark-text.papiit-section-badge-bi` (blanco).
  * Portadas: `i.bi.papiit-cover-bi` (Artículo con `bi-file-earmark-text`; «En compilación» con `bi-tools`).
* **Portada horizontal:** `div.cover-column.papiit-cover.papiit-cover-h.papiit-tone-*`. Contiene:
  * `.cover-spine`, el lomo del libro en el color de la isla, con `&zwj;` dentro.
  * `.cover-content` > icono + `.papiit-cover-label`.
  * Borde derecho del tono en escritorio e inferior en móvil.
  * Reemplaza a `.cover-book`, `.cover-chapter` y `.cover-article` en esta página.
* **Obras no publicadas:** se agrega `.is-pending` a la portada (icono y etiqueta tenues, sin esquina triangular) y el sello diagonal `<span class="papiit-cover-ribbon">En proceso</span>`. Sustituye al antiguo `.cover-pending` (escala de grises).

### M. Directorio de Participantes (`participantes.html`)
Agrupado por **cargo o situación, de mayor a menor nivel**. Cada grupo es una isla con `.papiit-section-title`, un contador `.papiit-count-chip` y una caja `.papiit-section-badge` con un icono `bi-*` en blanco:
1. **Responsables del proyecto** (`.papiit-tone-responsables`, terracota `#D3530F`): `.papiit-lead-card`, con foto `img.papiit-lead-photo.rounded-circle.object-fit-cover` desde `/files/asset/` y la insignia `.papiit-lead-badge`. La responsable del grupo lleva además `.is-head` (sombra más intensa e insignia petróleo).
2. **Investigadores** (`.papiit-tone-investigadores`, `#00546C`).
3. **Profesores** (`.papiit-tone-profesores`, `#B08900`).
4. **Técnicos académicos** (`.papiit-tone-tecnicos`, `#00837B`).
5. **Estudiantes** (`.papiit-tone-estudiantes`, `#91230D`), con subgrupos `.papiit-group-subtitle`: primero «Posgrado» y luego «Licenciatura».
* **Tarjeta de integrante:** `.papiit-person-card` > `.papiit-person-avatar` (iniciales) + `h3.papiit-person-name` + `.papiit-person-role` + `.papiit-person-inst` y, si aplica, la nota `.papiit-person-note` («Graduada», «Actualmente posdoctorante en el IIBI»).
* **Orden** dentro de cada grupo: alfabético por primer apellido.
* **Fotos:** solo de los 3 responsables, por decisión del usuario; los demás llevan iniciales. Las fotos están optimizadas en `vendor/papiit-fotos/` (JPG cuadrado de 480 px o menos, de 23 a 54 KB) y las usan tanto Participantes como Responsables. **Nunca** enlazar fotos originales de cámara: un PNG de 10 MB hacía que la página cargara muy lento.
* **Títulos (Dr., Dra., Mtra.):** se conservan solo los que ya estaban en la página. No se inventan títulos para las personas nuevas.

### N. Perfiles de Responsables (`responsables.html`)
* **Tarjetas:** las mismas `.papiit-lead-card` de Participantes (foto de `vendor/papiit-fotos/`, insignia e institución), más una semblanza `.papiit-lead-bio` separada por una línea.
* **Tono:** `.papiit-tone-equipo` (vino `#91230D`, el color de Responsables).
* **Encabezado:** introducción centrada `.papiit-directory-intro` con el filete `.papiit-intro-stripe`.
* **Sin caja de icono:** esta página **no lleva** `.papiit-section-badge` junto al título, por decisión del usuario («no queda bien con la página»). No volver a agregarla.
* Las insignias (Coordinador / Investigadora) y los textos son los que ya existían.

### P. Iconos animados y movimiento en PAPIIT (replicado de Tamazola, 22-nov-2026)
Decisiones del usuario: **animar los iconos de diseño existentes** (no redibujarlos) y llevar a PAPIIT 4 tecnologías de Tamazola:
1. iconos animados en el Hero y los sub-héroes;
2. portadas que se animan al pasar el cursor;
3. aparición al hacer scroll y entrada del Hero;
4. fuentes WOFF2.

* **Carpeta nueva `vendor/papiit-anim/`** (32 archivos, 328 KB). Los SVG originales de `papiit-hero/`, `papiit-difusion/` y `papiit-publicaciones/` **no se tocan**: siguen siendo la versión estática.
  * `hero_icono_<sección>_{activo|reposo}.svg` (8).
  * `dif_<nombre>.svg` (15) y `pub_<nombre>.svg` (5).
  * `antonio-bold.woff2`, `roboto-regular.woff2` y `roboto-medium.woff2`: subconjunto latino de los TTF originales, generado con `pyftsubset`. Pasan de 385 KB a 60 KB.
  * `LICENSE-Roboto.txt`.
* **Generador:** `tools/generar_iconos_animados_papiit.py`. Inserta `<style>` con `@keyframes` dentro de cada SVG y envuelve los grupos de Illustrator.
  * **Iconos del Hero:**
    * Publicaciones: el libro flota.
    * Difusión: la esfera late, el globo respira y los 3 nodos parpadean.
    * Responsables: la persona se mece y el engrane (grupos 3–7) gira; el grupo 9 es el contorno de la cabeza y va con la persona.
    * Participantes: las personas y el anillo orbitan en sentidos opuestos y el centro late.
  * **Órbitas y giros:** se envuelven las piezas en `<g class="pa …">` con un **círculo invisible de r=300 centrado** en el punto de giro, para que `transform-box: fill-box` gire alrededor de ese centro. El centro se mide renderizando con **fondo transparente** (`-background none`); con fondo blanco falla si la pieza de referencia es blanca.
  * **Iconos simples:** se envuelve todo el dibujo con un movimiento propio: `pa-flip` (reloj de arena), `pa-globe`, `pa-beat` (botones de play), `pa-swing` (caballete), `pa-tilt` (libros), `pa-bounce` (Zotero) o `pa-bob` (micrófono).
  * **Verificación:** renderizados sin animación, los SVG animados son idénticos píxel a píxel a los originales (`magick compare`).
* **CSS:** bloque «ICONOS ANIMADOS Y MOVIMIENTO PAPIIT» al final de `src/PAPIIT/style.css`, generado a partir de las reglas existentes.
  * **Mismos selectores con URL de `papiit-anim/`:** Hero (capas de reposo y activo), hub, `.papiit-ico-*` (sub-héroes y mini navegación) y `.papiit-dicon-seccion-*` (cajas de isla).
  * **Portadas `.papiit-dicon-tarjeta-*`:** solo con `:is(.card, .horizontal-card):hover` o `:focus-within`.
  * **Fuentes:** los `@font-face` cargan primero los WOFF2 y conservan los TTF como respaldo.
  * **Movimiento:** `.papiit-enter` / `.papiit-enter-2..4` (Hero y sub-héroes) y `.papiit-reveal` (todas las `.floating-section`), con `animation-timeline: view()` dentro de `@supports` y respetando `prefers-reduced-motion`.
* **Pruebas en headless:** el puntero simulado por Marionette **no genera `:hover`**. Para probar las portadas, enfocar el enlace de la tarjeta (`:focus-within`). Para las capturas, desactivar `.papiit-enter,.papiit-reveal` con un `<style>` en una copia.

### Q. Rediseño de islas PAPIIT 2026 (prefijo `pp-`, 22-nov-2026)
Pedido del usuario: llevar a PAPIIT el nivel del rediseño de Tamazola, pero con **identidad PAPIIT**. **Se conservan intactos los Hero** (Home y los 4 sub-héroes) **y sus iconos de diseño** (componentes H, I y J, animados con el componente P). Todo lo demás se rediseñó. Decisiones del usuario: iconos nuevos con **marco triángulo** y motivo de **hexágonos + corte diagonal**.
* **Iconos `vendor/papiit-ui/`** (42 archivos, 176 KB; 21 iconos, cada uno en versión normal y `_suave`), generados con **`tools/generar_iconos_papiit.py`**. Segunda versión, al nivel de Tamazola y pedida por el usuario («que se vea que tienen vida»).
  * **Marco «triángulo enriquecido»:** el **mismo trazado del triángulo** de `icono_publicaciones_reposo.svg`, en el color de la sección, con varias capas recortadas al triángulo (`clipPath`):
    * degradado de volumen;
    * hexágonos blancos tenues (`<pattern>`);
    * destello que lo recorre cada 7 s;
    * filete interior blanco (el triángulo al 82 %).
  * **Motivo:** en el círculo inscrito (centro 143,125; escala 1.2), con rellenos blancos semitransparentes (`.sf`) y **varias piezas animadas por dentro**, por ejemplo:
    * libro: renglones que se escriben y página que pasa;
    * reloj: la arena cae y luego gira;
    * globo: satélite en órbita;
    * caja: la tapa se abre y asoman fichas;
    * ecualizador, engranes que engranan y birrete con borla.
  * **Velocidad:** todas las duraciones son `calc(Ns * var(--k))`. La versión normal usa `--k: 1` y la `_suave`, `--k: 1.8`.
  * **Uso (decisión del usuario: siempre en movimiento, suave):** las cabeceras de isla usan la versión normal. Las portadas (`.is-static`) usan la `_suave` y, con `:hover` o `:focus-within` en la tarjeta, cambian a la normal (más rápida). La antigua versión `_estatico` ya no existe.
  * **Nombre:** `icono_<motivo>_<tono>.svg`. Motivos: `libro`, `capitulo`, `articulo`, `reloj`, `herramientas` (en compilación: documento con engrane), `globo`, `blog`, `play`, `pelicula`, `caballete`, `microfono`, `ondas`, `abc`, `lista`, `caja`, `lupa`, `pizarron`, `engrane`, `birrete` y `persona`.
  * **Clase:** `span.pp-icon.pp-ico-<motivo>_<tono>`.
* **Cajas de sección** (`.pp-head-icon`):
  * **Publicaciones:** libros → libro dorado, capítulos → cuaderno vino, artículos → documento verde azulado.
  * **Difusión:** sitios → globo, ponencias → play **rojo YouTube** (se respeta la decisión del componente K), presentaciones → caballete, podcast → micrófono, glosarios → abc, bibliografías → lista.
  * **Participantes:** responsables → persona con estrella, investigadores → lupa, profesores → pizarrón, técnicos → engrane, estudiantes → birrete.
  * **Responsables:** **sin caja** (componente N).
* **Portadas:**
  * Publicaciones: libro, en dictamen → reloj, capítulo, artículo, en compilación → herramientas.
  * Difusión: sitio → globo, Medium → pluma, presentación → caballete, Spotify → ondas, YouTube y ponencias → play, glosario → abc, Zotero → caja, en prensa → reloj.
  * Los iconos `bi-*` de portada y los SVG de `papiit-difusion/` y `papiit-publicaciones/` **ya no se usan en las páginas**, pero siguen instalados como respaldo.
* **Estructura HTML de isla:** `.floating-section.pp-island.papiit-reveal`.
  * El encabezado es `.pp-head.papiit-tone-*` > `.pp-head-icon` + `.pp-head-text` (`h2.pp-title`, `p.pp-subtitle` y, si aplica, `.papiit-count-chip`). Sustituye a la fila `row` con `papiit-section-title` y a la caja `papiit-section-badge`.
  * Se quitaron las figuras `bg-shape-ocean-*`.
* **CSS:** bloque «REDISEÑO DE ISLAS PAPIIT 2026» al final de `src/PAPIIT/style.css`.
  * **Fondo de página:** celeste `#F1F7F8`, que sobrescribe el `style` blanco del wrapper del Home.
  * **Isla:** blanca, con borde celeste, **franja de 4 colores** arriba (`::before`) y esquina de hexágonos con corte diagonal (`::after`).
  * **Títulos:** Antonio en mayúsculas con filete del tono.
  * **Portadas:** patrón de hexágonos celestes (`--pp-hex-celeste`, el mismo del Hero), borde del tono y triángulo diagonal en la esquina.
  * **Tarjetas:** borde celeste, se elevan al pasar el cursor; los títulos van en Roboto 500 petróleo.
  * **Botones:** conservan sus colores semánticos (sección 4.D) con esquinas de 0.35 rem.
  * **Directorio:** `.papiit-lead-card` y `.papiit-person-card` con filete superior del tono; los avatares tienen la esquina cortada en diagonal.
  * **Hub del Home:** `.papiit-hub-card` con filete superior en `--papiit-theme`.
* **Fondo y cabecera de isla (segunda iteración, pedida por el usuario):**
  * **Fondo de página:** celeste de marca `#E4F0F2` con el patrón de hexágonos tenue (velo del 78–90 %).
  * **Cabecera de isla:** cada isla abre con una **banda petróleo con hexágonos** (`.pp-head::before`, que se extiende ±100vw y la isla recorta con `overflow: hidden`). Lleva un halo del color de la sección detrás del icono (`color-mix`), título blanco y, debajo, una **cenefa repetida de 4 colores** (`.pp-head::after`, bloques de 60 px).
    * La cenefa usa un gradiente *repetido*: un gradiente normal se estiraría a todo el ancho de la banda y solo se verían 2 colores.
  * **Iconos de cabecera:** llevan halo celeste para que el tono de Difusión contraste sobre el petróleo.
  * **Cabeceras especiales:** `.pp-head-center` (sin icono, con franja bajo el título) en el hub del Home y en Responsables. En Participantes, «Directorio de Colaboradores» salió de la primera isla y quedó como titular de página `.pp-page-intro`.
* **Script de transformación:** encabezados, portadas e islas se migraron con un script que balancea los `div`, igual que en el Archivo de Tamazola. Los textos y enlaces no cambiaron.

### O. Rediseño Tamazola 2026 «Tierra y grana» (`src/MuseoTamazola/`, 22-nov-2026)
Sistema propio con prefijo **`tz-`**, hermano del de PAPIIT (misma arquitectura: Hero, sub-hero con «Estás aquí», mini navegación, tonos por sección, iconos como protagonistas) pero con **identidad distinta**. Decisiones del usuario: paleta Tierra y grana, iconos SVG propios animados y movimiento solo con CSS. **Sin GIF** en el Home: el usuario pidió los iconos «como en PAPIIT» en lugar de la ilustración animada (que además pesaba 30 MB).
* **Paleta** (variables en `.tamazola-theme-wrapper`): barro `#3B2416` (base), grana cochinilla `#9B1B30`, maíz `#D9A21B` (texto sobre claro `#8A6410`), agave `#4F6F52`, papel `#F5EDE0`, tinta `#2B1B10`. **No usar** el azul `#0a3663` ni el verde y el café antiguos en los bloques nuevos.
* **Tonos** `.tz-tone-{grana|maiz|agave}` (definen `--tone`, `--tone-dark`, `--tone-ink` y `--tone-light`):
  * Archivo y Fundacionales: grana. Consolidación Territorial: maíz. Época Contemporánea: agave.
  * Museo: agave. Memoria Oral: grana. Música: maíz. Tradiciones: agave.
* **Tipografías locales:** `'Cinzel TZ'` (600 y 700, títulos) y `'Source Sans TZ'` (400 y 600, texto), en WOFF2, con licencia OFL.
* **Patrón:** greca escalonada en data URI (`--tz-greca-dark`, `--tz-greca-light` y `--tz-greca-tag`). La franja `.tz-greca-rule` tiene los 3 colores; los cortes son escalonados con `clip-path`.
* **Recursos:** `vendor/tamazola-ui/` (23 archivos, 152 KB): fuentes, licencias, `emblema_tamazola.svg` y 8 iconos en dos versiones, `icono_<nombre>.svg` (animado) e `icono_<nombre>_estatico.svg`. Nombres: `archivo`, `museo`, `fundacionales`, `territorio`, `contemporanea`, `memoria-oral`, `musica` y `tradiciones`.
  * Se generan con **`tools/generar_iconos_tamazola.py`**: marco escalonado del color del tono más un motivo en línea blanca. La animación va **dentro del SVG** (`<style>` con `@keyframes` y `prefers-reduced-motion`), así que funciona como `background-image` sin JavaScript.
  * Para cambiar un icono, editar el script y regenerar; no editar los SVG a mano.
* **Clases de icono:** `span.tz-icon.tz-ico-<nombre>` (con `&zwj;`). En las portadas de tarjetas se añade `.is-static`, y el contenedor lleva `.tz-anim-host`: al pasar el cursor, el CSS cambia a la versión animada. Así 42 tarjetas no se animan a la vez.
* **Componentes:**
  * **Home:** `.tz-hero`, que contiene:
    * `.tz-hero-head` (barro con greca y cenefa tricolor; emblema giratorio `.tz-emblem` y `h1.tz-hero-title` con un `<span>` en maíz).
    * `.tz-hero-body` (papel), con el sello `.tz-project-tag` («Ñuu ya’va»), la leyenda `.tz-legend` y la caja `.tz-desc-box`.
    * La fila `.tz-nav-row` > `.tz-nav-card.tz-tone-*` (icono grande `.tz-nav-icon` sobre la pestaña `.tz-nav-tab` con `a.tz-nav-label.stretched-link`).
  * **Hub:** `.tz-section` > `.tz-hub-card.tz-tone-*` con el botón `.btn-tz`.
  * **Subpáginas:** `.tz-subhero` > `.tz-subhero-main.tz-tone-*` (título, `.tz-here-badge`, `.tz-subhero-icon` con flotación) + `.tz-subnav`, cuya página actual es `span.is-current` (no enlace). El enlace «Inicio» apunta a `/s/museo-Tamazola/page/inicio`; la URL antigua `page/museo-tamazola` da 404.
  * **Secciones:** `.tz-section.tz-tone-*` > `.tz-section-head` (`.tz-section-badge`, `h2.tz-section-title` con filete y `.tz-count-chip`).
  * **Archivo:** se conservan las tarjetas `card-doc-*` y los botones del soporte dual, re-pintados con CSS. La portada es `.card-doc-cover.tz-doc-cover.tz-tone-*`.
  * **Museo:** `.horizontal-card.tz-anim-host` con la portada `.tz-cover-h.tz-tone-*`, `h3.tz-card-title`, `.tz-card-meta` y `.tz-card-text`. «Pendiente» es `span.tz-status-pending`: ya no es un `<a href="#">`.
  * **Visor PDF:** el modal se re-pinta con la paleta nueva solo con CSS; no se tocó su HTML ni su JavaScript.
* **Movimiento:** la aparición al hacer scroll usa `.tz-reveal` (`animation-timeline: view()` dentro de `@supports`), y la entrada del Hero `.tz-enter` / `.tz-enter-2..4`. Todo respeta `prefers-reduced-motion`.
  * **Capturas:** Firefox headless toma la captura al terminar de cargar, cuando `.tz-enter` todavía está en opacidad 0. Para verificar, usar una copia con `.tz-enter,.tz-reveal{animation:none!important}`.
* **CSS:** bloque «REDISEÑO TAMAZOLA 2026» al final de `src/MuseoTamazola/style.css`, incluido el ajuste *full-bleed* para Lively con `.tamazola-theme-wrapper`. Las clases antiguas (hero-archivo, section-badge-box, hub-card-*, etc.) se conservan, pero las 3 páginas ya no las usan.


### S. Rendimiento de las páginas PAPIIT (23-nov-2026) — REGLAS OBLIGATORIAS
El usuario reportó que las páginas se trababan al desplazarse, en PC modestas y también en un celular bueno. Causas encontradas y reglas que hay que mantener:
* **Nunca dejar muchos SVG animados corriendo a la vez.** Un SVG animado usado como imagen de fondo obliga al navegador a regenerarlo en cada fotograma; con unos 25 iconos animados a la vez el desplazamiento se trababa.
  * **Regla:** todo icono se pinta **estático por defecto**: `icono_*_estatico.svg` en `papiit-ui/` y los originales de `papiit-hero/`.
  * La versión animada solo se usa con la clase **`.is-live`**, que pone el **script de cada página**:
    * unos **4 s la primera vez que el icono aparece en pantalla** (`IntersectionObserver`, umbral 0.6);
    * otros 4 s al pasar el cursor o tocar su tarjeta o cabecera.
  * La capa activa del Hero solo se anima con `:hover`/`:focus-within`, y la mini navegación con `:hover`.
  * Decisión del usuario: «al aparecer y al tocar».
  * **La versión `_suave` ya no existe.**
* **Sin animaciones continuas sobre elementos con dibujos complejos.** La flotación infinita del icono del sub-hero (`papiitFloat`) se eliminó.
* **Sin `filter: drop-shadow` en iconos que se animan.** La sombra se recalculaba en cada fotograma. El halo de las cabeceras lo da el brillo de color de la banda petróleo (`.pp-head::before`).
* **Aparición de islas:** **no usar `animation-timeline: view()`**, que se recalcula con cada movimiento del scroll.
  * Ahora es una **transición única**: el script pone `.papiit-js` en el contenedor y `.is-visible` en cada `.papiit-reveal`. Sin script no se oculta nada.
  * Incluye un **respaldo de scroll** (revisión con `requestAnimationFrame`, que se desconecta solo) para las islas que cruzan la pantalla de golpe sin que el observador las detecte.
* **`content-visibility: auto`** (con `contain-intrinsic-size: auto 900px`) en `.pp-island`: el navegador no dibuja las islas que están fuera de pantalla.
* **Fotos:** `decoding="async"`. **No poner `loading="lazy"`** a las fotos de Responsables y Participantes: están visibles al abrir la página y diferirlas retrasaría lo primero que se ve.
* **El script** (unas 60 líneas, sin librerías) va al final de `.papiit-theme-wrapper` en las 5 páginas, dentro del bloque que se pega en Omeka. Respeta `prefers-reduced-motion` y no usa `:is()` en `querySelectorAll`, para ser compatible con navegadores antiguos.
* **Para probar en headless:** `html` tiene `scroll-behavior: smooth`, así que hay que desplazarse con `behavior: 'instant'`; si no, los saltos se interrumpen y parece que las islas no aparecen.

### R. Organización y limpieza de los CSS (23-nov-2026)
* **Índice:** los dos `style.css` empiezan con un índice de secciones numeradas.
  * PAPIIT: 1. Base, 2. Islas y tarjetas, 3. Tema, 4. Hero, 5. Sub-héroes, 6. Tonos, 7. Directorio, 8. Animación, 9. Islas `pp-`, 10. Fondo y cabecera.
  * Tamazola: A. Base, B. Archivo y visor, C. Tema, D. Rediseño `tz-` con sus partes 1 a 9.
  * **Al añadir estilos, hacerlo en la sección que corresponde**, no al final del archivo.
* **Limpieza aplicada:**
  * **Clases sin uso:** se eliminaron las reglas cuyas clases ya no usa ningún HTML del sitio ni añade el JavaScript del visor. Desaparecieron el diseño anterior (`btn-hero-*`, `cover-*`, `formal-*`, `nav-island-*`, `hero-*`, `hub-card-*`, `card-doc-cover-*`, `papiit-dicon-*`…), 139 reglas en PAPIIT y 95 en Tamazola.
  * **Declaraciones sobrescritas:** se quitaron 43, las que una regla posterior con el mismo selector anulaba.
  * **Variables y comentarios:** fuera las variables `--x` sin uso y los comentarios huérfanos.
  * **Formato uniforme:** un selector y una declaración por línea, sangría de 2 espacios.
  * **Resultado:** PAPIIT pasó de 3 661 a unas 2 600 líneas y Tamazola de 2 192 a unas 1 660. Las 8 páginas quedaron idénticas píxel a píxel (capturas en escritorio y móvil) y el visor PDF se comprobó abierto.
  * `.text-primary` de Tamazola era **global**; ahora va acotado a `.tamazola-theme-wrapper`.
* **Herramientas** (`tools/limpieza_css/`):
  * `cssclean.py <css> <salida> <html…>`: quita selectores con clases que no usa ningún HTML. Solo evalúa lo que va dentro del wrapper; lo que apunta al tema (`nav.sub-menu`, `#content`, `html:has(...)`) siempre se conserva.
  * `dedupe.py <css>`: quita declaraciones sobrescritas.
  * `fmt.py <css> <html…>`: formatea y quita comentarios huérfanos y variables sin uso.
  * **Si se usan:** verificar después con capturas antes/después y, si se crean clases dinámicas nuevas en JavaScript, añadirlas a `JS_CLASSES`.
  * El HTML entregado por Omeka puede llevar clases que no están en el repositorio: revisar antes de eliminar algo «sin uso» si la página real tiene bloques añadidos desde el panel.

---

## 5. Solución de Problemas Críticos en Omeka S (Quirks)
Al inyectar código en Omeka S, los estilos globales del tema de Omeka suelen "romper" o "aplastar" el CSS personalizado. La IA debe recordar lo siguiente al escribir CSS y HTML:

* **Protección de Listas (Bullets):** Omeka fuerza puntos negros (`•`) en las listas. Si usas listas (`<ul>`, `<li>`), debes forzarlas agresivamente desde `style.css`:
  ```css
  .papiit-theme-wrapper .formal-list-group {
    margin: 0 !important; padding: 0 !important; list-style-type: none !important;
  }
  .papiit-theme-wrapper .formal-list-item {
    list-style-type: none !important;
  }
  .papiit-theme-wrapper .formal-list-item::marker,
  .papiit-theme-wrapper .formal-list-item:before {
    content: none !important; display: none !important;
  }
  ```
* **Contenedor Aislado:** Todo el CSS personalizado debe tener como prefijo la clase `.papiit-theme-wrapper` para evitar afectar la interfaz de administración de Omeka S.
* **Filtro de Seguridad de Omeka (HTML Purifier - Etiquetas Vacías):** Al copiar el HTML en Omeka S, el sistema eliminará automáticamente cualquier etiqueta que esté vacía por considerarla inválida.
  * Para usar iconos o figuras vacías, es **estrictamente obligatorio** colocar un carácter de contenido dentro de la etiqueta.
  * **Alineación Perfecta en Círculos y Flexbox:** Si se usa un espacio común (`&nbsp;`) dentro de un icono `<i>` dentro de un círculo con flexbox centrado, el icono se verá **desplazado a la izquierda**. Para resolverlo y que se mantenga centrado, **se debe utilizar un Zero-Width Joiner (`&zwj;`) en lugar de un espacio**.
    * ❌ Incorrecto (desplazado): `<i class="bi bi-broadcast">&nbsp;</i>`
    * ✅ Correcto (centrado): `<i class="bi bi-broadcast">&zwj;</i>`
* **Botones Pierden el Texto (Letras apagadas) en Hover:** Al usar botones personalizados con colores fuertes y Bootstrap, el evento `:hover` puede forzar que el texto herede el color azul oscuro o gris de los enlaces. **Solución:** En `style.css`, declarar SIEMPRE `color: #ffffff !important;` dentro de la pseudo-clase `:hover` de cualquier botón personalizado.
* **Compatibilidad de Tarjetas Clickables (Evitar Enlaces en Bloque):** En HTML5 es válido colocar divs dentro de un enlace `<a>`, pero HTML Purifier en Omeka S suele desarmar esta estructura por regirse bajo estándares antiguos.
  * **Solución Obligatoria:** Mantener el enlace `<a>` anidado normalmente dentro del texto y utilizar la técnica de CSS `.stretched-link` de Bootstrap junto con `.position-relative` en la tarjeta. Esto simula el clic en toda la tarjeta sin envolver bloques visuales en un tag `<a>`.
* **Navegación Interna Inhabilitada (Anchor Links rotos):** El enrutador de Omeka S rompe la navegación nativa mediante anclas (hashes `#id`). **Regla estricta:** NO incluir menús internos ni botones flotantes o tipo "Hero" que apunten a secciones dentro de la misma página.
* **Gráficos SVG Borrados:** El filtro HTML Purifier elimina etiquetas `<svg>`. **Está prohibido usar etiquetas `<svg>` en el layout HTML**. Se debe inyectar la imagen vectorizada usando una clase en `style.css` con el atributo `background-image: url("data:image/svg+xml;base64,...")`.
* **Variables CSS en atributos `style` (Colores Eliminados):** HTML Purifier NO reconoce la sintaxis de variables `var(--...)` ni colores complejos como `rgba(...)` cuando se usan como estilos en línea (`style="..."`). Esto provoca que fondos, textos y bordes pierdan su color y se vuelvan transparentes o negros por defecto. **Solución estricta:** Siempre usar códigos hexadecimales puros (ej. `#0a3663`, `#f8f9fa`) en los atributos `style` del HTML.
* **Imágenes Deformadas (object-fit y overflow ignorados):** Omeka S puede purgar propiedades como `overflow: hidden` y `object-fit: cover` de los estilos en línea, provocando que los avatares se desborden de sus círculos o se aplasten. **Solución:** NUNCA usar estilos en línea para esto. Usar siempre las clases nativas de Bootstrap 5 directamente sobre la etiqueta `<img>`: añadir `rounded-circle` (para el corte circular) y `object-fit-cover` (para mantener proporciones).
* **Colapso de Secciones Inferiores (Barras que no tocan el fondo):** Si se diseña una barra de color o contenedor que deba ir pegado al ras del fondo de una sección, los márgenes inyectados por Omeka S pueden despegarla si usa `position-relative`. **Solución:** Anclar estrictamente el elemento al fondo usando las clases `position-absolute bottom-0 start-0 w-100`.
* **Etiquetas Estructurales Eliminadas (`<footer>`, `<header>`):** HTML Purifier en Omeka S puede considerar inválido insertar etiquetas semánticas de nivel superior como `<footer>` o `<header>` dentro del contenido de una página, y las borrará por completo (llevándose consigo todas sus clases y estilos). **Solución:** Siempre usar `<div>` estándar para construir pies de página o encabezados de sección personalizados dentro de las páginas.
* **Control de Cuadrículas (Grid) y Espacios en Blanco:** Para mantener la simetría y evitar huecos asimétricos al usar el sistema Grid de Bootstrap, NO se debe usar el ancho automático (`col-lg` libre) si se desea un máximo de columnas (ej. 3 por fila). El layout automático encogerá infinitamente los elementos en lugar de forzar un salto de línea. **Solución:** Usar restricciones explícitas como `col-lg-4` (para máximo 3 elementos por fila), y añadir SIEMPRE la clase `justify-content-center` al contenedor `.row`. De esta manera, si en la última fila sobran 1 o 2 tarjetas, se centrarán de forma simétrica sin estirarse ni dejar huecos feos del lado derecho.
* **Ausencia de JavaScript de Bootstrap en Temas de Omeka S (ej. Tema Lively):** Varios temas de Omeka S (como *Lively*) cargan las hojas de estilo CSS de Bootstrap pero **NO cargan `bootstrap.bundle.min.js`**. Esto provoca que los atributos nativos de Bootstrap (`data-bs-toggle="modal"`, `data-bs-dismiss="modal"`, tooltips, collabsibles) queden completamente inertes.
  * **Solución Obligatoria:** Implementar la apertura, cierre, animación fade, inyección de fondo oscuro (`modal-backdrop`) y bloqueo de desplazamiento (`overflow: hidden` en `body`) mediante **JavaScript puro (Vanilla JS) 100% autónomo**, sin depender de que el CMS provea la librería JS de Bootstrap.
* **Visores de Documentos PDF y Bloqueo de Descarga Fácil:**
  * **Problema:** Enlaces directos o etiquetas `<iframe src="...pdf#toolbar=0">` (incluso con módulos como *PdfEmbed*) NO ocultan la barra de herramientas del navegador en clientes modernos (Firefox, Chrome y Edge ignoran `#toolbar=0`). Esto expone de forma destacada los botones de descarga e impresión directa del archivo en el servidor.
  * **Solución Definitiva:** Reemplazar el `<iframe>` por un renderizador basado en **HTML5 Canvas con Mozilla PDF.js**. Al pintar el documento sobre un `<canvas>`, el navegador no puede inyectar su interfaz nativa y se crea una barra de control propia e institucional (paginación, contador `Pág. X / Y`, zoom y ajuste de ancho) **sin ningún botón de descarga ni de impresión**, complementado con bloqueo de menú contextual (`contextmenu`).
* **Conflictos de CORS y Trabajadores (Web Workers) en PDF.js dentro de Omeka S:**
  * **Problema:** Si PDF.js se conecta a un Web Worker alojado en un CDN externo (`https://cdnjs...`) y el worker intenta hacer `fetch` a la URL absoluta del PDF (`http://132.248.159.9/files/original/...pdf`), los navegadores modernos bloquean la solicitud debido a restricciones de origen cruzado (CORS), ya que el servidor Apache de Omeka por defecto no emite cabeceras `Access-Control-Allow-Origin`.
  * **Solución Técnica Obligatoria:**
    1. **Descarga en el Hilo Principal:** Realizar la petición HTTP desde la ventana principal mediante `fetch()` convirtiendo la URL a una **ruta relativa local** (`/files/original/...`). Al ser una solicitud *Same-Origin* (mismo dominio y puerto), no se disparan validaciones de CORS.
    2. **Paso de Bytes en Memoria (`Uint8Array`):** Extraer el `arrayBuffer()` de la respuesta e inyectarlo en memoria directamente a `pdfjsLib.getDocument({ data: new Uint8Array(arrayBuffer) })`. De esta forma, el visor no realiza ninguna petición de red adicional.
    3. **Worker Local en Memoria (`Blob Worker`):** Instanciar el worker creando un `Blob` local en tiempo de ejecución (`URL.createObjectURL(blob)` envolviendo `importScripts`), lo que garantiza que el worker herede un origen local y no falle por políticas de seguridad cruzada.
    4. **Limpieza de Recursos:** Utilizar `AbortController` para abortar descargas en curso si el usuario cierra el modal antes de que finalice la transferencia, y destruir la instancia `pdfDoc.destroy()` para evitar fugas de memoria en documentos históricos voluminosos (10MB - 50MB).
  * **Ruta de PDF.js:** desde noviembre de 2026 PDF.js está instalado en el servidor en `/application/asset/vendor/pdfjs/`. El visor de `ArchivoBienesComunales.html` lo carga desde ahí y conserva `../../../assets/vendor/pdfjs/` como respaldo local.
* **PDF pesados del Archivo de Bienes Comunales (optimización, 22 de noviembre de 2026):** ver `docs/tamazola/Rediseño_y_optimizacion_pdfs_tamazola.md`.
  * **Almacenamiento:** los PDF están en DigitalOcean Spaces, bucket `omeka-tamazola-media` (región `sfo3`), con CORS `GET/HEAD` para `*` y `Accept-Ranges: bytes`. En esta máquina hay `s3cmd` configurado con acceso de escritura; **nunca** leer, mostrar ni copiar `~/.s3cfg`.
  * **`original/`** = escaneos maestros a 300 ppi que usa Omeka S (1.5 GB, 82 PDF, hasta 196 MB). **No se modifican ni se borran.**
  * **`web/`** = copias optimizadas con el **mismo nombre**: imágenes a **150 ppi** (decisión del usuario), JPEG calidad 75, imágenes repetidas deduplicadas y PDF **linealizado** (la página 1 va al inicio del archivo). Son públicas y llevan `Cache-Control: public, max-age=31536000`. Se generan con `tools/optimizar_pdfs_tamazola.sh` (Ghostscript), que es reanudable y conserva el original si la copia no pesa menos.
  * **El visor usa siempre `web/`:** los `data-pdf-url/orig/trans` apuntan a `/web/`, y `normalizePdfUrl()` convierte cualquier enlace a `/original/` en `/web/`. El CSV `Archivo_LinksPDFs.csv` **sigue apuntando a `original/`**, porque es el registro de los maestros. Un PDF nuevo debe subirse a `original/` **y** pasar por el script antes de enlazarse.
  * **Respaldo obligatorio a `original/`:** Spaces responde **403** (no 404) cuando un archivo no existe. Si la copia de `web/` falla, el visor reintenta con el maestro de `original/` (`openWithRanges` → `masterUrl`) y, si eso también falla, usa la descarga progresiva. Así la página nunca queda rota mientras falte alguna copia web. Incidente real: se pegó en producción el HTML con enlaces a `web/` cuando solo había 19 de 82 copias, y el visor mostraba «El servidor respondió con código 403».
  * **Medición** (mismo documento de 6 páginas, Firefox controlado por Marionette): 4.6 s desde `web/` frente a 30.8 s desde `original/`.
  * **Configuración de PDF.js:** `disableStream: true` y `disableAutoFetch: true` con `rangeChunkSize: 262144`. Con `disableStream: false`, PDF.js abre además una descarga completa en paralelo que le quita ancho de banda a la página 1. El visor precarga la página siguiente (`prefetchPage`) y limita el lienzo a densidad 2× (`Math.min(devicePixelRatio, 2)`).
* **Ancho limitado por el tema Lively (diseño "deformado" o con grandes márgenes):**
  * **Problema:** Lively envuelve todo el contenido de la página en `#content.container`, con `max-width: 1440px`, `padding: 0 30px` y `padding-top: 4rem`. Sumado a los márgenes propios de las islas (`mx-3 mx-lg-5`), en pantallas anchas el diseño queda angosto y con franjas vacías.
  * **Solución obligatoria (ya aplicada en `src/PAPIIT/style.css`, bloque «AJUSTE PARA OMEKA S»):** técnica *full-bleed*, limitada con `:has()` a las páginas que contienen el wrapper:
    ```css
    html:has(.papiit-theme-wrapper), body:has(.papiit-theme-wrapper) { overflow-x: clip; }
    .papiit-theme-wrapper { width: 100vw !important; max-width: 100vw !important;
      margin-left: calc(50% - 50vw) !important; margin-right: calc(50% - 50vw) !important; }
    #content:has(.papiit-theme-wrapper) { padding-top: 1.5rem; padding-bottom: 0; }
    ```
    Usar `overflow-x: clip` y **no** `hidden`: `hidden` crea un contenedor de desplazamiento y rompe los elementos `sticky` del tema. El contenido interior sigue centrado por los `.container` de Bootstrap. Si se necesita lo mismo en Tamazola, replicarlo con `.tamazola-theme-wrapper`.
  * **Verificación:** no basta con abrir los HTML locales, porque ahí no existe el contenedor de Lively. Para validar, se puede descargar el HTML de una página real, sustituir el bloque por el nuevo y enlazar el `style.css` local, con un `?v=N` para evitar la caché.
* **El banner de página de Lively** (`.main-banner`, con logos y título del sitio) aparece encima del contenido. El Hero PAPIIT repite esa información; si se decide ocultarlo, hacerlo solo con `body:has(.papiit-theme-wrapper) .main-banner { display: none; }`.
* **Preferir CSS sobre JavaScript para interacciones visuales:** los estados de hover, foco, toque y animaciones se resuelven con `:hover`, `:focus-within`, `transition` y `@keyframes`. Reservar Vanilla JS solo para lo que CSS no puede hacer (modales, visor PDF).
* **Clases de Lively que chocan con Bootstrap:** Lively define su propio `.container` (`max-width: 1440px; padding: 0 15px/30px`). Como el CSS Editor se carga después, el `.container` de Bootstrap gana dentro de nuestros bloques, pero hay que contar con ese doble relleno al calcular anchos.
* **URLs relativas dentro del CSS Editor:** el CSS se sirve desde `/s/<sitio>/css-editor`, así que una `url()` relativa se resuelve contra esa ruta. Por eso los recursos de producción se referencian con **rutas absolutas** `/application/asset/vendor/...`, y la relativa solo sirve como respaldo local (ver sección 2).

---

## 6. Estructura del Repositorio
Reorganizada el 19 de noviembre de 2026. **Respetar esta estructura** al crear archivos nuevos.

```text
IBII-Omeka-Frontend/
├── README.md                     # Presentación del repositorio y guía rápida
├── agents.md                     # Contexto técnico para asistentes de IA (reglas, quirks de Omeka, despliegue)
├── .gitignore
│
├── src/                          # Código que se pega en Omeka S (HTML de páginas + CSS de cada sitio)
│   ├── PAPIIT/                   # Sitio /s/papiit/
│   │   ├── papiit.html           #   Home (Hero interactivo + hub de secciones)
│   │   ├── style.css             #   CSS del sitio PAPIIT (se pega en el CSS Editor)
│   │   └── coleccionesPAPIIT/    #   Subpáginas
│   │       ├── publicaciones.html
│   │       ├── productosDeDifusionYDivulgacion.html
│   │       ├── responsables.html
│   │       └── participantes.html
│   └── MuseoTamazola/            # Sitio /s/museo-Tamazola/
│       ├── museoTamazola.html    #   Home del museo
│       ├── style.css             #   CSS del sitio Tamazola
│       └── coleccionesTamazola/  #   Subpáginas y datos
│           ├── ArchivoBienesComunales.html   # Incluye el visor PDF (PDF.js en canvas)
│           ├── museoDigitalComunitario.html
│           └── Archivo_LinksPDFs.csv         # Metadatos y enlaces de los PDF del archivo
│
├── assets/                       # Recursos estáticos para desarrollo local
│   ├── vendor/                   #   ESPEJO de /application/asset/vendor/ del servidor
│   │   ├── bootstrap-5.3.8-dist/
│   │   ├── bootstrap-icons-1.13.1/
│   │   ├── pdfjs/                #   Instalado en el servidor (vendor/pdfjs/)
│   │   ├── papiit-hero/          #   Iconos, logos y fuentes PAPIIT 2026 (instalado en vendor/papiit-hero/)
│   │   ├── papiit-difusion/      #   Iconos de subsecciones de Difusión (instalado en vendor/papiit-difusion/)
│   │   ├── papiit-publicaciones/ #   Iconos de las islas de Publicaciones (instalado)
│   │   ├── papiit-fotos/         #   Fotos optimizadas de los responsables (instalado)
│   │   ├── tamazola-ui/          #   Iconos animados, emblema y fuentes del rediseño Tamazola 2026
│   │   ├── papiit-anim/          #   Versiones animadas de los iconos PAPIIT + fuentes WOFF2
│   │   └── papiit-ui/            #   Iconos triángulo propios (secciones y portadas) del rediseño de islas
│   └── img/                      #   Imágenes de referencia (fotos de responsables, capturas del Hero anterior)
│
├── design/                       # Insumos originales de diseño (NO se publican tal cual)
│   ├── papiit-2026/              #   PDF maestro, SVG de Illustrator, fuentes y plan de animación
│   └── iconos-extras/            #   Iconos y paleta de Difusión entregados por diseño (origen de papiit-difusion/)
│
├── docs/                         # Documentación
│   ├── papiit/
│   │   ├── actualizacion Iconos.md                       # Entregable: iconos, Hero 2026 y despliegue al servidor
│   │   ├── actualizacion_responsables_participantes.md  # Entregable: directorio de Participantes, Responsables y fotos
│   │   ├── correo_rediseno_papiit.md                     # Correo de avance del rediseño
│   │   └── Omeka_colecciones.md                          # FUENTE DE VERDAD de textos y enlaces oficiales
│   │   └── actualizacion_hero_iconos.md                  # Entregable: Hero compacto e iconos de reposo (22-nov-2026)
│   └── tamazola/
│       ├── optimizaciones_visor_pdf.md   # Documentación técnica del visor PDF (cerrado)
│       └── Rediseño_y_optimizacion_pdfs_tamazola.md # Entregable: PDF optimizados en Spaces web/ y ajustes del visor
│
└── tools/
    ├── optimizar_pdfs_tamazola.sh  # Recomprime los PDF de Spaces original/ y los sube a web/ (Ghostscript + s3cmd)
    ├── generar_iconos_tamazola.py  # Genera los iconos SVG animados de vendor/tamazola-ui/
    ├── generar_iconos_animados_papiit.py  # Anima los iconos de diseño PAPIIT -> vendor/papiit-anim/
    ├── generar_iconos_papiit.py  # Iconos triángulo propios de islas y portadas -> vendor/papiit-ui/
    ├── limpieza_css/             # cssclean.py, dedupe.py y fmt.py: limpieza y formato de los style.css
    └── legacy/                   # Scripts de un solo uso ya aplicados (rutas d:/OMEKAS obsoletas)
```

**Reglas de organización:**
* **Sin espacios ni acentos** en nombres de carpetas nuevas: usar `camelCase` para páginas (`coleccionesPAPIIT`) y `kebab-case` para recursos (`papiit-hero`). Los nombres con `ñ` o acentos se guardan de forma distinta en macOS (NFD) y Linux (NFC) y rompen rutas.
* **`assets/vendor/` refleja exactamente** `/application/asset/vendor/` del servidor. Una librería o recurso nuevo que se vaya a instalar en Omeka va aquí, con el mismo nombre de carpeta que tendrá en el servidor.
* **Rutas relativas de desarrollo** (en el bloque `BORRAR PARA PRODUCCIÓN` de cada HTML y en la segunda capa de las `url()` del CSS):
  * Desde `src/<Sitio>/archivo.html`: `../../assets/vendor/...`
  * Desde `src/<Sitio>/colecciones<Sitio>/archivo.html`: `../../../assets/vendor/...`
  * Desde `src/<Sitio>/style.css`: `../../assets/vendor/...` (las `url()` del CSS se resuelven respecto al propio CSS)
* **Documentación nueva** va en `docs/`; los **insumos de diseño** en `design/<proyecto>/`; los scripts auxiliares en `tools/`.
* **Archivos > 100 MB** (el PDF maestro de diseño, de 102 MB) están en `.gitignore` (`design/**/*.pdf`), porque GitHub los rechaza.

---

## 7. Archivos Clave del Proyecto
1. **[src/PAPIIT/papiit.html](src/PAPIIT/papiit.html)**: Home del sitio PAPIIT. Contiene el Hero interactivo 2026 (componente H) con navegación a las 4 subpáginas (`publicaciones`, `ProductosDeDifusionYDivulgacion`, `responsables`, `participantes`) y el hub inferior de tarjetas. Sin estilos en línea en los bloques nuevos.
2. **[src/PAPIIT/coleccionesPAPIIT/publicaciones.html](src/PAPIIT/coleccionesPAPIIT/publicaciones.html)**: Subpágina de la colección de Publicaciones con descarga de EPUBs y lectura directa de PDFs.
3. **[src/PAPIIT/coleccionesPAPIIT/productosDeDifusionYDivulgacion.html](src/PAPIIT/coleccionesPAPIIT/productosDeDifusionYDivulgacion.html)**: Subpágina de la colección de Difusión con tarjetas `.stretched-link`. Hero de sección en cian (componente I).
3a. **`src/PAPIIT/coleccionesPAPIIT/responsables.html`** y **`participantes.html`**: subpáginas de Responsables (Hero vino; las fotos se cargan desde `https://mediateca.iibi.cisan.unam.mx/files/asset/...`) y de Participantes (Hero terracota). Las cuatro subpáginas comparten el componente I.
4. **[src/PAPIIT/style.css](src/PAPIIT/style.css)**: Hoja de estilos centralizada para el tema PAPIIT (`.papiit-theme-wrapper`). Bloques principales:
   * El ajuste full-bleed para Lively, al inicio del archivo.
   * Las clases históricas (portadas, tarjetas horizontales, botones `btn-hero-*`).
   * «HERO INTERACTIVO PAPIIT» (componente H).
   * «HERO DE SUBPÁGINAS PAPIIT» (componentes I y J).
   Las clases `.hero-publications` y `.hero-difusion` ya no se usan, pero se conservan.
4a. **`assets/vendor/papiit-hero/`**: SVG optimizados (4 iconos activos, 4 de reposo y logos) y fuentes; es el espejo local de `/application/asset/vendor/papiit-hero/`.
4b. **`design/papiit-2026/`**: insumos originales del diseño (PDF maestro, SVG de Illustrator, fuentes y `plan_animacion_logos_papiit.md`). **No** se publican tal cual.
4c. **`docs/papiit/actualizacion Iconos.md`**: documentación entregable del rediseño 2026 y del despliegue (secciones 1 a 14). **Cerrado: ya no se actualiza.**
4d. **`docs/papiit/actualizacion_responsables_participantes.md`**: documentación entregable del directorio de Participantes, la página de Responsables, la optimización de fotos y las instalaciones posteriores en el servidor (componentes M y N). **Cerrado.** Las sesiones nuevas crean su propio `.md` (ver la sección 9).
5. **[src/MuseoTamazola/museoTamazola.html](src/MuseoTamazola/museoTamazola.html)**: Portal de inicio y Hub del Museo Tamazola (`/s/museo-Tamazola/page/museo-tamazola`). Contiene el héroe descriptivo y las tarjetas de acceso rápido al Archivo de Bienes Comunales y al Museo Comunitario, 100% libre de atributos `style=""`.
6. **[src/MuseoTamazola/coleccionesTamazola/museoDigitalComunitario.html](src/MuseoTamazola/coleccionesTamazola/museoDigitalComunitario.html)**: Subpágina del Museo Digital Comunitario (`/s/museo-Tamazola/page/museodigitalcomunitario`). Maqueta las 6 colecciones culturales (Memoria oral, música, fiestas patronales, pedimentos, danzas) en tarjetas horizontales semánticas sin estilos inline.
7. **[src/MuseoTamazola/coleccionesTamazola/ArchivoBienesComunales.html](src/MuseoTamazola/coleccionesTamazola/ArchivoBienesComunales.html)**: Subcolección del Archivo del Comisariado de Bienes Comunales de Tamazola (`/s/museo-Tamazola/page/archivo-bienes-comunales`). Integra el grid en 4 columnas temáticas por épocas históricas, soporte dual de versiones (**Manuscrito Original** y **Transcripción Paleográfica**), y el visor seguro en modal Canvas (PDF.js) que permite alternar entre ambas versiones en tiempo real sin barras nativas de descarga ni estilos inline.
8. **[src/MuseoTamazola/style.css](src/MuseoTamazola/style.css)**: Hoja de estilos centralizada para el tema del Museo Tamazola (`.tamazola-theme-wrapper`). Contiene variables ocre/tierra, componentes compartidos (banners, sellos, badges), tarjetas históricas duales y el diseño del visor modal PDF con Canvas.
9. **[src/MuseoTamazola/coleccionesTamazola/Archivo_LinksPDFs.csv](src/MuseoTamazola/coleccionesTamazola/Archivo_LinksPDFs.csv)**: Archivo maestro de metadatos y enlaces PDF para el Archivo de Bienes Comunales (42 registros con columnas de `link pdf original` y `link pdf translitearacion`). Sus enlaces apuntan a los maestros de `original/`; el visor usa las copias de `web/` con el mismo nombre.
9a. **[tools/optimizar_pdfs_tamazola.sh](tools/optimizar_pdfs_tamazola.sh)**: genera las copias web de los PDF del archivo (ver la sección 5).
10. **[docs/papiit/Omeka_colecciones.md](docs/papiit/Omeka_colecciones.md)**: Fuente única de verdad para el contenido textual y los hipervínculos de los recursos.

---

## 8. Despliegue en el Servidor (procedimiento validado)
* **Servidor:** `132.248.159.9` (Ubuntu, Apache 2.4.58), con el dominio público `mediateca.iibi.cisan.unam.mx`. Omeka S está instalado en **`/var/www/omeka/`**.
* **Acceso:** SSH con el usuario `omekaadmin` mediante **llave** (autorizada con `ssh-copy-id`). **Nunca** pedir, escribir ni guardar contraseñas en el chat o en archivos del repositorio.
* **Permisos:** `/var/www/omeka/application/asset/vendor/` pertenece a `www-data`; `omekaadmin` no puede escribir ahí y `sudo` pide contraseña. Por eso el flujo es de dos pasos:
  1. **La IA** sube los archivos a una carpeta temporal en el directorio personal y verifica la integridad comparando SHA-256 local y remoto:
     ```bash
     rsync -av --chmod=D755,F644 assets/vendor/<carpeta>/ omekaadmin@132.248.159.9:<carpeta>/
     ```
  2. **El usuario** ejecuta en su propia terminal el paso con `sudo`:
     ```bash
     ssh -t omekaadmin@132.248.159.9 'sudo cp -r ~/<carpeta> /var/www/omeka/application/asset/vendor/ && sudo chown -R www-data:www-data /var/www/omeka/application/asset/vendor/<carpeta>'
     ```
  3. **La IA** verifica con `curl` que cada archivo responda **HTTP 200** y con el tipo correcto en `https://mediateca.iibi.cisan.unam.mx/application/asset/vendor/<carpeta>/...`, y después borra la carpeta temporal `~/<carpeta>`.
* **Regla:** solo **agregar** carpetas nuevas en `vendor/`; no modificar ni borrar archivos existentes de Omeka S sin confirmación explícita del usuario.
* **Ya instalado (noviembre de 2026):** `vendor/papiit-hero/` (13 archivos), `vendor/pdfjs/` (171 archivos) y `vendor/papiit-difusion/` (15 archivos), `vendor/papiit-publicaciones/` (5 archivos) y `vendor/papiit-fotos/` (3 archivos).
* **Por instalar (subidos a `~/tamazola-ui/` y `~/papiit-anim/`, SHA-256 verificado):** `vendor/tamazola-ui/` (23 archivos), `vendor/papiit-anim/` (32 archivos) y `vendor/papiit-ui/` (42 archivos, en `~/papiit-ui/`).
* **Commits:** los hace **siempre el usuario**. La IA nunca ejecuta `git commit`.
* **Archivos nuevos en una carpeta ya instalada** (por ejemplo, los 3 `icono_*_reposo.svg` de `papiit-hero/`): se suben a una carpeta temporal (`~/papiit-hero-reposo/`) y el usuario los copia con `sudo cp ~/<temporal>/*.svg /var/www/omeka/application/asset/vendor/<carpeta>/` más `chown www-data:www-data` solo de esos archivos. No se sobrescriben los existentes.
* **DigitalOcean Spaces** (PDF de Tamazola): la IA sí puede escribir con `s3cmd`, pero **solo en `web/`**. Nunca en `original/`, salvo instrucción explícita del usuario.
* **Contenido de páginas:** el HTML y el CSS **no** se suben por SSH. El usuario los pega en el panel de administración de Omeka S (CSS Editor del sitio y bloques HTML de cada página), quitando el bloque marcado `BORRAR PARA PRODUCCIÓN` (`<!DOCTYPE>`, `<head>`, `<body>` y el `<script>` final).


---

## 9. Preferencias del Usuario y Estado Actual (22 de noviembre de 2026, actualizado)

**Preferencias de trabajo:**
* Responder siempre en **español**.
* **No redactar ni ofrecer correos** salvo que el usuario lo pida explícitamente.
* Ante decisiones de diseño con varias opciones (colores, jerarquías, qué mostrar), **preguntar antes** con 2–3 alternativas y una recomendación.
* Verificar visualmente cada cambio (captura en Firefox headless servida con `python3 -m http.server`) antes de darlo por terminado.
* **Documentación por sesión (entregable):** cada sesión de trabajo nueva termina con **su propio `.md` nuevo** que recoge todos los cambios de esa sesión, en `docs/papiit/` (o `docs/tamazola/`), con un nombre del tipo `actualizacion_<tema>.md`. **No se agregan secciones a los `.md` de sesiones anteriores**, porque cada uno es documentación que el usuario entrega por separado. Al terminar la sesión también hay que **actualizar este `agents.md`**.
  * Documentos de sesiones anteriores, todos cerrados: `docs/papiit/actualizacion Iconos.md` y `docs/papiit/actualizacion_responsables_participantes.md`.
  * Sesión del 22 de noviembre de 2026: `docs/papiit/actualizacion_hero_iconos.md` (Hero compacto, iconos de reposo y animación) y `docs/tamazola/Rediseño_y_optimizacion_pdfs_tamazola.md` (este último, pedido expresamente como `.md` individual).
* **El banner de Lively (`.main-banner`) se queda visible** en las páginas PAPIIT: el usuario decidió no ocultarlo. No volver a proponerlo.
* **Si el servidor local está bloqueado** por permisos, las capturas se pueden hacer con `file://` y un perfil temporal de Firefox (`--no-remote --profile <scratchpad>/ffprof`). Las fuentes locales cargaron bien así.
* **Diseño:** a partir de ahora el diseño lo definen el usuario y la IA. La paleta y los iconos ya establecidos (secciones 3 y 4) son la base que hay que respetar; cualquier cambio o excepción lo decide el usuario (por ejemplo, Ponencias en rojo YouTube).
* **No mencionar a personas del equipo de diseño** en los `.md` de documentación: los documentos nuevos solo describen el trabajo del usuario y la IA.

**Estado:**
* Las 5 páginas PAPIIT (Home, Publicaciones, Difusión, Responsables y Participantes) están rediseñadas.
* Hero del Home compacto y animación de los 4 iconos unificada (`style.css` y `papiit.html` listos para pegar en Omeka).
* **Pendiente:**
  * Confirmar el cargo del Dr. Salvador Enrique Vázquez Moctezuma (FFyL). En `participantes.html` figura como «Académico» dentro de Profesores.
  * Instalar en el servidor los 3 `icono_{difusion|responsables|participantes}_reposo.svg` (ya están en `~/papiit-hero-reposo/`, con SHA-256 verificado). Después, comprobar con `curl` que respondan HTTP 200 y borrar la carpeta temporal.
  * Pegar en Omeka el `style.css` de PAPIIT y el HTML del Home actualizados.
  * ~~Optimizar los 82 PDF~~: **hecho**. Los 82 están en `web/` (1 525 → 255 MB) y verificados con 206; la documentación está en `docs/tamazola/Rediseño_y_optimizacion_pdfs_tamazola.md`.
  * Instalar `vendor/tamazola-ui/` (`sudo cp -r ~/tamazola-ui /var/www/omeka/application/asset/vendor/` y `chown`). Después, comprobar con `curl` y borrar `~/tamazola-ui`.
  * Pegar en Omeka el `style.css` de Tamazola (CSS Editor de `/s/museo-Tamazola/`) y las 3 páginas rediseñadas.
  * Escribir el `.md` de la sesión del rediseño de Tamazola.
  * Instalar `vendor/papiit-anim/` y `vendor/papiit-ui/`, y pegar en Omeka el `style.css` de PAPIIT y las 5 páginas (con las clases `papiit-enter`, `papiit-reveal`, `pp-island` y `pp-head`).
