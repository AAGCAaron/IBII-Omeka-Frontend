# Componentes

Referencia de los bloques que forman las páginas, sus clases y dónde están en `style.css`. Los colores y los iconos están en [`diseno.md`](diseno.md); las reglas de rendimiento que afectan a los iconos y a las islas, en [`rendimiento.md`](rendimiento.md).

## Organización de `style.css`

El archivo empieza con un índice numerado. **Los estilos nuevos se añaden en la sección que corresponde**, no al final.

| Sección | Contenido |
| :---: | :--- |
| 1 | Base: `@import` de Bootstrap, variables generales, *full-bleed* para Lively, tipografía base |
| 2 | Islas (`.floating-section`) y tarjetas horizontales: estructura base |
| 3 | Ajustes al tema: ocultar `nav.sub-menu` |
| 4 | Hero interactivo del Home, `@font-face`, paleta y `.papiit-sec-*` |
| 5 | Hero de subpáginas (sub-hero), iconos de sección `.papiit-ico-*` y mini navegación |
| 6a / 6b | Tonos de Difusión y de Publicaciones |
| 7 | Directorio de Participantes y Responsables, y tonos de esas páginas |
| 8 | Iconos animados y movimiento (estático por defecto, `.is-live`, aparición de islas) |
| 9 | Islas `pp-`: cabecera, tarjetas, portadas, botones, `.pp-listen`, iconos de `papiit-ui/` |
| 10 | Fondo de marca y cabecera petróleo de las islas |

## Mapa de una página

```text
.papiit-theme-wrapper
├── Hero (.papiit-hero, solo en el Home)   o   Sub-hero (.papiit-subhero, subpáginas)
├── .pp-island × N                            islas de contenido
│   ├── .pp-head                              cabecera petróleo con icono y título
│   └── .row > .col-* > .card | .horizontal-card
└── <script> de rendimiento
```

## Hero del Home (`papiit.html`) — de diseño

```text
.papiit-hero
├── .papiit-hero-head            petróleo: logos .papiit-logo-{unam|iibi|cisan|dgapa} + h1.papiit-hero-title
├── .papiit-hero-body
│   ├── .papiit-project-tag      sello «Proyecto multidisciplinario · PAPIIT · IG300724»
│   ├── leyenda                  triángulo de color por sección (enlaces)
│   └── .papiit-desc-box         «Acerca del proyecto»: .papiit-desc-lead / -text / -collab
└── .papiit-nav-row              4 tarjetas .papiit-nav-card.papiit-sec-*
    └── .papiit-nav-card
        ├── a.papiit-nav-icon    .papiit-icon-rest (reposo) + .papiit-icon-active (activo)
        └── .papiit-nav-tab      a.papiit-nav-label.stretched-link
```

* **Altura compacta:** el Hero cabe en una pantalla de 1080p (~790 px). No agrandar rellenos, logos ni título sin medir.
* **Interacción (solo CSS):** con `:hover` o `:focus-within` la capa activa aparece, la tarjeta sube y la pestaña toma el color de la sección.
* **Tamaño del icono:** `--papiit-nav-icon-size: min(130cqw, 250px)` (contenedor `inline-size`), solape de `-0.26 ×` el tamaño y `.papiit-nav-row { margin-top: -1.75rem }` en escritorio. Más arriba choca con la caja de texto.
* **Compensación del triángulo activo** para que no «salte» al pasar de reposo a activo: Responsables `background-size: 105.7%; background-position: 49.6% 49.9%`; Participantes `105%`, `48.5% 51.3%`. Si se cambia un SVG activo, volver a medir.
* **Zona de clic:** el icono es más ancho que su columna, así que lleva `pointer-events: none` y solo su `::after` central recibe el clic.
* **Entrada:** `.papiit-enter` (`-2` a `-4`) es una animación CSS única al cargar.

### Hub inferior

Isla con cabecera centrada (`.pp-head-center`) y 4 `.papiit-hub-card.papiit-sec-*`, cada una con `.papiit-hub-icon` y un botón `.btn-papiit-theme`.

## Sub-hero de las subpáginas — de diseño

```text
.papiit-subhero
├── .papiit-subhero-logos                     franja compacta de logos + nombre del proyecto
├── .papiit-subhero-main.papiit-sec-<sección>
│   ├── eyebrow · h1.papiit-subhero-title (segunda línea en <span>) · .papiit-here-badge «Estás aquí»
│   ├── descripción
│   └── .papiit-subhero-icon.papiit-ico-<sección>
└── .papiit-subnav                            mini navegación
    └── .papiit-subnav-item.papiit-sec-*      la actual es span.is-current; las demás, enlaces en gris hasta el hover
```

* Para poner el icono de una sección se usa **`.papiit-ico-<sección>`**, no selectores anidados `.papiit-sec-X .icono`: con secciones anidadas ganaría el ancestro equivocado.
* Sin anillo punteado y **sin flotación continua** del icono.

## Islas (`pp-`)

```text
.floating-section.pp-island.papiit-reveal.papiit-tone-<tono>
├── .pp-head                                  banda petróleo con hexágonos; ::before brillo del tono, ::after franja de 4 colores
│   ├── span.pp-icon.pp-head-icon.pp-ico-<motivo>_<tono>
│   └── .pp-head-text: h2.pp-title · p.pp-subtitle · .papiit-count-chip
└── cuerpo blanco con tarjetas
```

* **Variantes de cabecera:** `.pp-head-center` (sin icono, centrada: hub del Home y Responsables) y `.pp-page-intro` (titular sobre el fondo, fuera de isla: «Directorio de Colaboradores» en Participantes).
* **Icono del Hero en una cabecera:** `.pp-head .papiit-ico-proyectos` se agranda al 135 % y lleva halo claro (isla «Publicaciones relacionadas»).
* `content-visibility: auto` y `contain-intrinsic-size: auto 900px` en `.pp-island` (rendimiento).

## Tarjetas

| Componente | Uso |
| :--- | :--- |
| `.card` | Tarjeta vertical con borde celeste; se eleva al pasar el cursor |
| `.horizontal-card` | Tarjeta horizontal (Publicaciones) |
| `.papiit-cover` / `.papiit-cover-h` | Portada con hexágonos, borde del tono y triángulo en la esquina; `-h` en horizontales |
| `.is-pending` + `span.papiit-cover-ribbon` | Obra no publicada: cinta «En proceso» |

## Botones de acción

Colores semánticos de Bootstrap, con esquinas de 0.35 rem:

| Destino | Clase e icono |
| :--- | :--- |
| YouTube | `btn-outline-danger` + `bi-youtube` |
| Spotify | `btn-outline-success` |
| Repositorio UNAM | `btn-outline-primary` + `bi-bank` |
| EPUB | `btn-outline-success` + `bi-download`, con atributo `download` |
| PDF propio | `btn-outline-danger` + `bi-file-earmark-pdf` («Leer PDF»), URL absoluta a `vendor/papiit-pdf/` |

### Plataformas del podcast (`.pp-listen`)

```html
<div class="pp-listen">
  <span class="pp-listen-label">Escuchar en</span>
  <div class="pp-listen-row">
    <a class="btn btn-sm pp-listen-btn pp-brand-spotify stretched-link" title="…" aria-label="…">Spotify</a>
    <a class="btn btn-sm pp-listen-btn pp-brand-apple position-relative z-2" …>Apple</a>
    <a class="btn btn-sm pp-listen-btn pp-brand-youtube position-relative z-2" …>YouTube</a>
  </div>
</div>
```

Rejilla fija de 3 columnas; en reposo, borde celeste, texto petróleo y logo en color de marca; al pasar el cursor se rellenan con `--brand` (Spotify `#168D40`, Apple `#872EC4`, YouTube `#D32F2F`).

## Directorio (Participantes y Responsables)

| Clase | Uso |
| :--- | :--- |
| `.papiit-lead-card` | Responsable con foto circular; en Responsables lleva `.papiit-lead-bio` (semblanza) |
| `.papiit-person-card` | Integrante: `.papiit-person-avatar` (iniciales, esquina diagonal), `h3.papiit-person-name`, `.papiit-person-role`, `.papiit-person-inst` y, si aplica, `.papiit-person-note` («Graduada») |
| `.papiit-group-subtitle` | Subgrupo dentro de una isla («Posgrado», «Licenciatura») |
| `.papiit-count-chip` | Contador de integrantes en la cabecera |

**Reglas de contenido del directorio:**

* **Participantes:** grupos de mayor a menor nivel, cada uno en su isla: Responsables del proyecto, Investigadores, Profesores, Posdoctorantes, Técnicos académicos y Estudiantes (Posgrado y luego Licenciatura). Orden alfabético por primer apellido; Alejandro Mercado-Celis va primero entre los responsables.
* **Nombres sin grado académico** en Participantes, también en el `alt` de las fotos. Responsables **sí** conserva «Dr.»/«Dra.».
* **Cargos en Responsables:** Mercado-Celis «Responsable»; Graciela Martínez-Zalce y Georgina Araceli Torres «Responsable asociada». En Participantes los tres siguen como «Responsable».
* **«Mercado-Celis»** con guion solo en Responsables y Participantes; en Publicaciones y Difusión sigue «Mercado Celis».
* Solo los 3 responsables llevan foto (de `papiit-fotos/`). Fotos con `decoding="async"` y **sin** `loading="lazy"` (están visibles al cargar).
* No modificar las tarjetas de Responsables sin petición expresa.

## Contenido de Publicaciones

* **Libros:** primero los publicados; después los no publicados por avance: *Estados del arte* (en prensa) → *Estudios de caso* (en dictamen). Los no publicados llevan reloj dorado y cinta «En proceso».
* **Publicaciones relacionadas** (última isla): obras del proyecto antecedente IN303820, con el tono y el icono de «Proyectos anteriores». La descripción del rubro es texto del equipo: no se cambia.
