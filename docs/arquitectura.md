# Arquitectura

Cómo está construido el sitio PAPIIT, dónde está cada cosa y cómo llega el código del repositorio a Omeka S.

## Visión general

El sitio **no tiene proceso de compilación**. El repositorio guarda el HTML y el CSS que se **pegan a mano** en el panel de Omeka S, y una copia exacta de los recursos (SVG, fuentes, fotos, PDF) que se instalan en el servidor.

```mermaid
flowchart LR
  subgraph repo["Repositorio"]
    HTML["src/PAPIIT/**/*.html"]
    CSS["src/PAPIIT/style.css"]
    VENDOR["assets/vendor/papiit-*"]
    TOOLS["tools/*.py · *.sh"]
  end
  subgraph omeka["Omeka S · mediateca.iibi.cisan.unam.mx"]
    BLOQUES["Bloques HTML de cada página"]
    EDITOR["Módulo CSS Editor del sitio"]
    SRV["/application/asset/vendor/"]
  end
  TOOLS -- generan --> VENDOR
  HTML -- "se pega (sin el bloque BORRAR PARA PRODUCCIÓN)" --> BLOQUES
  CSS -- "se pega completo" --> EDITOR
  VENDOR -- "rsync + sudo cp" --> SRV
  EDITOR -. "url() absolutas" .-> SRV
```

| Pieza | Valor |
| :--- | :--- |
| CMS | Omeka S v4.2.0 |
| Tema | **Lively** (no carga el JavaScript de Bootstrap) |
| Sitio | `https://mediateca.iibi.cisan.unam.mx/s/papiit/` |
| Bibliotecas | Bootstrap 5.3.8 y Bootstrap Icons 1.13.1, cargadas con `@import` desde `/application/asset/vendor/` |
| CSS | Un solo archivo, `src/PAPIIT/style.css`, pegado en el módulo **CSS Editor** (`/s/papiit/css-editor`), que se carga después del tema |
| JavaScript | Un script Vanilla JS de ~60 líneas al final de cada página (ver [`rendimiento.md`](rendimiento.md)) |

Las restricciones que impone Omeka S (HTML Purifier, rutas, anclas, ancho del tema) están en [`omeka-s.md`](omeka-s.md). Hay que leerlas antes de escribir HTML o CSS.

## Estructura del repositorio

```text
IBII-Omeka-Frontend/
├── README.md · CHANGELOG.md · CONTRIBUTING.md · agents.md
├── .editorconfig · .gitignore · .gitmessage
│
├── src/PAPIIT/                         Código que se pega en Omeka S
│   ├── papiit.html                     Home: Hero interactivo + hub de secciones
│   ├── style.css                       CSS de todo el sitio (CSS Editor)
│   └── coleccionesPAPIIT/
│       ├── publicaciones.html
│       ├── productosDeDifusionYDivulgacion.html
│       ├── responsables.html
│       ├── participantes.html
│       └── test/proyectos-anteriores.html   Sección nueva, en prueba
│
├── assets/vendor/                      ESPEJO de /application/asset/vendor/ del servidor
│   ├── bootstrap-5.3.8-dist/           Solo para ver las páginas en local
│   ├── bootstrap-icons-1.13.1/         Solo para ver las páginas en local
│   ├── papiit-hero/                    Iconos de diseño del Hero, logos y fuentes TTF
│   ├── papiit-anim/                    Iconos del Hero animados y fuentes WOFF2
│   ├── papiit-ui/                      Iconos de islas y portadas (animado + _estatico)
│   ├── papiit-fotos/                   Fotos optimizadas de los responsables
│   └── papiit-pdf/                     PDF propios servidos desde Omeka
│
├── design/                             Insumos originales (no se publican tal cual)
│   ├── papiit-2026/                    SVG de Illustrator y fuentes (el PDF maestro está fuera de git)
│   ├── iconos-extras/                  Iconos de Difusión entregados por diseño
│   ├── fotos-originales/               Fotos de cámara de los responsables
│   ├── referencias/                    Capturas del Hero anterior
│   └── pdf-originales/                 Originales de los PDF de papiit-pdf/ (fuera de git)
│
├── docs/                               Documentación técnica por tema (ver docs/README.md)
│   └── historia/                       Registros de sesiones anteriores (solo consulta)
│
└── tools/                              Generadores de iconos, optimización de PDF y limpieza de CSS
```

**Regla de oro:** las carpetas `papiit-*` de `assets/vendor/` son un **espejo exacto** del servidor. Lo que se añade ahí se instala en Omeka con el procedimiento de [`despliegue.md`](despliegue.md), y lo que se sirve en Omeka existe aquí con la misma ruta. Las dos carpetas de Bootstrap son la excepción: en el servidor Bootstrap ya está instalado por Omeka en `vendor/bootstrap/` y `vendor/bootstrap-icons/`, que son las rutas del `@import` de `style.css`; las copias locales solo sirven para abrir las páginas fuera de Omeka.

## Páginas

| Página | Archivo | URL en Omeka | Color de sección |
| :--- | :--- | :--- | :--- |
| Home | `src/PAPIIT/papiit.html` | `/s/papiit/` | — |
| Publicaciones | `coleccionesPAPIIT/publicaciones.html` | `/s/papiit/page/publicaciones` | Dorado `#B08900` |
| Difusión y divulgación | `coleccionesPAPIIT/productosDeDifusionYDivulgacion.html` | `/s/papiit/page/ProductosDeDifusionYDivulgacion` | Petróleo claro `#00546C` |
| Responsables | `coleccionesPAPIIT/responsables.html` | `/s/papiit/page/responsables` | Vino `#91230D` |
| Participantes | `coleccionesPAPIIT/participantes.html` | `/s/papiit/page/participantes` | Terracota `#D3530F` |
| Proyectos anteriores *(en prueba)* | `coleccionesPAPIIT/test/proyectos-anteriores.html` | `/s/papiit/page/proyectos-anteriores` (por crear) | Verde azulado `#00837B` |

Todas las URL se escriben **absolutas** con el dominio `https://mediateca.iibi.cisan.unam.mx`, nunca con la IP del servidor.

## Anatomía de una página

Todas las páginas siguen el mismo esqueleto:

```html
<!-- DE INICIO A FIN DE ESTE BLOQUE: BORRAR PARA PRODUCCIÓN EN OMEKA S -->
<!DOCTYPE html> <html> <head> … Bootstrap, Bootstrap Icons y style.css locales … </head> <body>
<!-- FIN DEL BLOQUE A BORRAR PARA PRODUCCIÓN -->

<div class="container-fluid px-0 papiit-theme-wrapper">   ← todo el contenido va aquí
  <div class="papiit-subhero …"> … </div>                 ← Hero (Home) o sub-hero (subpáginas)
  <div class="floating-section pp-island papiit-reveal papiit-tone-…"> … </div>   ← islas
  <script> … rendimiento: .is-live e .is-visible … </script>   ← SÍ se pega
</div>

<!-- DE INICIO A FIN DE ESTE BLOQUE: BORRAR PARA PRODUCCIÓN EN OMEKA S -->
<script src="…/bootstrap.bundle.min.js"></script> </body> </html>
<!-- FIN DEL BLOQUE A BORRAR PARA PRODUCCIÓN -->
```

* Los dos bloques **«BORRAR PARA PRODUCCIÓN»** solo existen para poder abrir la página en local. En Omeka se pega lo que hay **entre** ellos.
* El `<script>` de rendimiento está **dentro** del wrapper y sí se pega: Omeka ejecuta los `<script>` de los bloques HTML.
* Los componentes (Hero, sub-hero, islas, tarjetas) se describen en [`componentes.md`](componentes.md).

## Rutas de los recursos

Cada `url()` del CSS declara **dos capas**: la del servidor (absoluta) y la local (relativa). El navegador ignora la que no existe, así que el mismo archivo funciona en Omeka y en local sin cambios:

```css
background-image:
  url("/application/asset/vendor/papiit-ui/icono_libro_dorado_estatico.svg"),
  url("../../assets/vendor/papiit-ui/icono_libro_dorado_estatico.svg");
```

En el CSS Editor una ruta relativa se resolvería contra `/s/papiit/css-editor`; por eso la de producción es absoluta.

| Desde | Ruta local a `assets/vendor/` |
| :--- | :--- |
| `src/PAPIIT/style.css` | `../../assets/vendor/…` |
| `src/PAPIIT/papiit.html` | `../../assets/vendor/…` |
| `src/PAPIIT/coleccionesPAPIIT/*.html` | `../../../assets/vendor/…` |
| `src/PAPIIT/coleccionesPAPIIT/test/*.html` | `../../../../assets/vendor/…` |

En el HTML, las fotos y los PDF usan directamente la URL absoluta del dominio (`https://mediateca.iibi.cisan.unam.mx/application/asset/vendor/papiit-fotos/…`).

## Convenciones de nombres

| Qué | Convención | Ejemplo |
| :--- | :--- | :--- |
| Páginas HTML | `camelCase`, sin acentos | `productosDeDifusionYDivulgacion.html` |
| Carpetas de recursos | `kebab-case` con prefijo `papiit-` | `papiit-fotos/` |
| Iconos de islas | `icono_<motivo>_<tono>[_estatico].svg` | `icono_reloj_dorado_estatico.svg` |
| Iconos del Hero | `icono_<sección>_<activo\|reposo>.svg` | `icono_difusion_reposo.svg` |
| Fotos | `responsable_<nombre>[_<año>].jpg` | `responsable_graciela_martinez_zalce_2026.jpg` |
| Clases CSS | `papiit-*` (Hero, sub-hero, directorio) y `pp-*` (islas) | `.papiit-subhero-icon`, `.pp-head` |

Sin espacios, acentos ni `ñ` en nombres de archivo nuevos: se guardan distinto en macOS y Linux.

## Cómo añadir una página

1. Copiar la subpágina más parecida (por ejemplo, `responsables.html`) dentro de `coleccionesPAPIIT/`, con nombre en `camelCase`.
2. Cambiar en el sub-hero la clase de sección (`.papiit-sec-<sección>`) y el icono (`.papiit-ico-<sección>`). Si es una sección nueva, añadir sus variables de color en las secciones 4 y 5 de `style.css` y su tono en la sección 7 (ver [`diseno.md`](diseno.md)).
3. En la mini navegación (`.papiit-subnav`), la página actual va como `span.is-current` y no como enlace. **Añadir el ítem nuevo en todas las subpáginas** y, si procede, una tarjeta en el Hero y en el hub del Home.
4. Conservar el `<script>` de rendimiento al final del wrapper.
5. Crear la página en Omeka (*Sitio → Páginas → Añadir*), con un bloque HTML, y pegar el contenido.
6. Si la página usa recursos nuevos, instalarlos en el servidor **antes** de pegarla ([`despliegue.md`](despliegue.md)).
7. Documentarlo: [`CHANGELOG.md`](../CHANGELOG.md) y, si aplica, este documento.
