# Rendimiento y movimiento

Las páginas se trababan al desplazarse en computadoras modestas y en celulares. Este documento explica las causas y las **reglas obligatorias** que lo evitan. No se deshacen sin medir.

## Causas

1. **Muchos SVG animados a la vez.** Un SVG animado usado como `background-image` se vuelve a rasterizar en cada fotograma. Con decenas de iconos animados en pantalla, el desplazamiento se traba.
2. **`animation-timeline: view()`** para la aparición de las islas: se recalcula con cada movimiento del scroll.
3. **Animaciones infinitas sobre dibujos complejos** (la flotación del icono del sub-hero) y `filter: drop-shadow` en iconos que se animan.

## Reglas

| Regla | Detalle |
| :--- | :--- |
| **Estático por defecto** | Todo icono se pinta con su versión estática: `_estatico` de `papiit-ui/` y los originales de `papiit-hero/` |
| **Animado solo con `.is-live`** | El script pone `.is-live` unos **4 s** la primera vez que el icono aparece (umbral 0.6) y otros 4 s al pasar el cursor o tocar su tarjeta o cabecera («al aparecer y al tocar», decisión del usuario) |
| Capa activa del Hero | Se anima solo con hover o foco; la mini navegación, solo con hover |
| **Nada infinito** sobre dibujos complejos | Se quitó la flotación del icono del sub-hero |
| **Sin `filter: drop-shadow`** | En iconos que se animan |
| **Sin `animation-timeline: view()`** | La aparición de islas es una transición única controlada por el script |
| `content-visibility: auto` | En `.pp-island`, con `contain-intrinsic-size: auto 900px` |
| Fotos | `decoding="async"`; **sin** `loading="lazy"` en las de Responsables y Participantes (visibles al cargar) |
| `prefers-reduced-motion` | El script no hace nada y los SVG animados no se mueven |

## El script de rendimiento

Va al final del wrapper en **las 5 páginas** y se pega en Omeka junto con el contenido. Es Vanilla JS (~60 líneas), sin dependencias.

```mermaid
flowchart TD
  A[Carga de la página] --> B{prefers-reduced-motion?}
  B -- sí --> Z[No hace nada: todo queda estático y visible]
  B -- no --> C[Pone .papiit-js en el wrapper]
  C --> D[IntersectionObserver de islas]
  D -- "isla entra en pantalla" --> E[.is-visible: transición única]
  C --> F[Respaldo de scroll con requestAnimationFrame]
  F -- "isla ya por encima del borde" --> E
  E -- "todas visibles" --> G[Se desconecta el respaldo]
  C --> H[IntersectionObserver de iconos, umbral 0.6]
  H -- "primera vez visible" --> I[.is-live durante 4 s]
  C --> J[pointerenter / touchstart en tarjeta o cabecera]
  J --> I
```

* Selecciona los iconos con `.pp-icon`, `.papiit-icon-rest`, `.papiit-hub-icon` y `.papiit-subhero-icon` dentro del wrapper.
* La zona que reacciona al cursor es el contenedor más cercano entre `.card`, `.horizontal-card`, `.pp-head`, `.papiit-nav-card`, `.papiit-hub-card` y `.papiit-subhero-main`.
* **Sin script no se oculta nada:** las islas solo empiezan ocultas si el wrapper tiene `.papiit-js`, que pone el propio script.
* No usa `:is()` en `querySelectorAll` (compatibilidad con navegadores antiguos).
* El respaldo de scroll existe porque, al desplazarse muy rápido, una isla puede cruzar la pantalla sin que el observador la detecte.

**Si el JS crea clases nuevas**, añadirlas a `JS_CLASSES` de `tools/limpieza_css/cssclean.py`, o la limpieza de CSS borraría sus reglas.

## Cómo se anima un icono en el CSS

Cada icono tiene, como mínimo, la regla estática y la animada:

```css
/* Estático (por defecto) */
.papiit-theme-wrapper .pp-ico-libro_dorado {
  background-image: url("/application/asset/vendor/papiit-ui/icono_libro_dorado_estatico.svg"),
                    url("../../assets/vendor/papiit-ui/icono_libro_dorado_estatico.svg");
}
/* Animado (solo mientras el script lo marca) */
.papiit-theme-wrapper .pp-ico-libro_dorado.is-live {
  background-image: url("/application/asset/vendor/papiit-ui/icono_libro_dorado.svg"),
                    url("../../assets/vendor/papiit-ui/icono_libro_dorado.svg");
}
```

Más las variantes `.is-static.is-live` y las de hover y foco de la tarjeta (ver [`diseno.md`](diseno.md#3-iconos-de-islas-y-portadas-papiit-ui)).
