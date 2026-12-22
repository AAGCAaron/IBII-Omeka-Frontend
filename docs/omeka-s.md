# Reglas de Omeka S

Omeka S filtra y envuelve el contenido de las páginas. Estas reglas **son obligatorias**: si se rompen, el contenido se ve bien en local y roto en producción.

## HTML Purifier

Omeka pasa cada bloque HTML por HTML Purifier, que elimina o altera lo que no está en su lista blanca.

| El Purifier… | Consecuencia | Qué hacer |
| :--- | :--- | :--- |
| Borra `<svg>` | Los gráficos en línea desaparecen | Usar SVG como `background-image` desde `assets/vendor/` o como data URI en el CSS |
| Borra etiquetas vacías | Iconos `<span></span>` o `<i></i>` desaparecen | Poner `&zwj;` dentro. **No** `&nbsp;`, que descentra en flex |
| Borra `<header>`, `<footer>` | Se pierde la estructura | Usar `<div>` |
| Mutila `style="…"` | Se pierden `var()`, `rgba()`, `object-fit`, `overflow` | **Prohibido** `style` para cualquier cosa recurrente: todo va en clases de `style.css`. En el raro caso de usarlo, solo hex puros |
| Desarma bloques dentro de `<a>` | Las tarjetas envueltas en un enlace se rompen | `.stretched-link` en el enlace y `.position-relative` en la tarjeta |

**Tarjetas con dos enlaces:** el principal lleva `.stretched-link`; el secundario, `position-relative z-2`, para poder pulsarse aparte. No usar `.stretched-link` en tarjetas con dos acciones del mismo peso.

**Fotos:** para recortes circulares usar las clases de Bootstrap `rounded-circle object-fit-cover` en el `<img>`, no estilos en línea.

## Wrapper y prefijo

* Todo el contenido va dentro de `<div class="container-fluid px-0 papiit-theme-wrapper">`.
* **Todo selector de `style.css` lleva el prefijo `.papiit-theme-wrapper`**, para no afectar al tema ni al panel de administración.
* Las únicas reglas sin prefijo son los ajustes al propio tema: `nav.sub-menu`, `#content:has(.papiit-theme-wrapper)` y `html:has(…)` / `body:has(…)`.

## Tema Lively

| Comportamiento | Solución aplicada |
| :--- | :--- |
| No carga Bootstrap | `@import` de Bootstrap 5.3.8 y Bootstrap Icons al inicio de `style.css`, desde `/application/asset/vendor/` |
| No carga el JavaScript de Bootstrap | Modales, cierres y demás se hacen con CSS o Vanilla JS propio. Los `<script>` de los bloques HTML **sí** se ejecutan |
| `#content.container` limita el ancho a 1440 px + 30 px de relleno | Técnica *full-bleed* en la sección 1 de `style.css` (ver abajo) |
| Muestra un submenú propio (`nav.sub-menu`) | Se oculta en la sección 3 de `style.css` |
| Muestra el banner de página (`.main-banner`) | **Se deja visible** (decisión del usuario) |

**Full-bleed:**

```css
html:has(.papiit-theme-wrapper), body:has(.papiit-theme-wrapper) { overflow-x: clip; }
.papiit-theme-wrapper { width: 100vw; max-width: 100vw;
  margin-left: calc(50% - 50vw); margin-right: calc(50% - 50vw); }
#content:has(.papiit-theme-wrapper) { padding-top: 1.5rem; padding-bottom: 0; }
```

Usar `overflow-x: clip` y **no** `hidden`: `hidden` rompe los elementos `sticky` del tema. Como usa `:has()`, solo actúa en las páginas de PAPIIT. En local no tiene efecto visible porque no existe el contenedor de Lively.

## Navegación y enlaces

* **Las anclas `#id` no funcionan** con el enrutador de Omeka: no hacer menús internos ni botones que salten a secciones de la misma página.
* Enlaces absolutos siempre con `https://mediateca.iibi.cisan.unam.mx`. La IP `132.248.159.9` es solo para SSH.
* La ruta de Difusión empieza con mayúscula (`/s/papiit/page/ProductosDeDifusionYDivulgacion`): copiarla tal cual.

## Listas y rejillas

* Omeka fuerza viñetas en `<ul>/<li>`. Si se usan, quitarlas desde el CSS con `list-style: none !important` y `::marker { content: none }`.
* Rejillas con columnas explícitas (`col-lg-4`, etc.) y `justify-content-center` en la `.row`, para centrar la última fila incompleta.

## Botones

El tema tiñe los enlaces. En botones propios, declarar `color: #ffffff !important` en `:hover` y `:focus`.

## Recursos

Las rutas de `url()` llevan doble capa (servidor + local); ver [`arquitectura.md`](arquitectura.md#rutas-de-los-recursos). Los recursos se instalan en `/var/www/omeka/application/asset/vendor/` con el procedimiento de [`despliegue.md`](despliegue.md).
