# Herramientas

Scripts de `tools/`. Se ejecutan **desde la raíz del repositorio**.

## Requisitos

| Herramienta | Para qué |
| :--- | :--- |
| Python 3.10 o posterior | Todos los `.py` (solo biblioteca estándar) |
| ImageMagick 7 (`magick`) | `generar_iconos_animados_papiit.py` (calcula centros de giro) y comparación de capturas |
| Ghostscript 10 o posterior (`gs`) y poppler (`pdfinfo`) | `optimizar_pdf_papiit.sh` |
| Firefox | Capturas de verificación ([`verificacion.md`](verificacion.md)) |

## Resumen

| Script | Salida | Uso |
| :--- | :--- | :--- |
| `generar_iconos_papiit.py` | `assets/vendor/papiit-ui/` | `python3 tools/generar_iconos_papiit.py` |
| `generar_iconos_animados_papiit.py` | `assets/vendor/papiit-anim/hero_icono_*.svg` | `python3 tools/generar_iconos_animados_papiit.py [--solo proyectos]` |
| `generar_icono_proyectos_papiit.py` | `assets/vendor/papiit-hero/icono_proyectos_*.svg` | `python3 tools/generar_icono_proyectos_papiit.py [--bocetos DIR]` |
| `optimizar_pdf_papiit.sh` | Un PDF en `assets/vendor/papiit-pdf/` | `tools/optimizar_pdf_papiit.sh entrada.pdf assets/vendor/papiit-pdf/salida.pdf` |
| `limpieza_css/cssclean.py` | CSS sin reglas muertas | `python3 tools/limpieza_css/cssclean.py <css> <salida\|-> <html…>` |
| `limpieza_css/dedupe.py` | CSS sin declaraciones sobrescritas (in situ) | `python3 tools/limpieza_css/dedupe.py <css>` |
| `limpieza_css/fmt.py` | CSS formateado | `python3 tools/limpieza_css/fmt.py <css> <html…>` |

> **Los SVG generados no se editan a mano.** Se cambia el generador y se regenera. Después de regenerar, revisar con `git status` qué archivos cambiaron: solo deberían cambiar los que se querían cambiar.

## Generadores de iconos

### `generar_iconos_papiit.py`

Iconos «triángulo enriquecido» de islas y portadas (ver [`diseno.md`](diseno.md#3-iconos-de-islas-y-portadas-papiit-ui)). Escribe, por cada icono, la versión animada y la `_estatico`. Para cambiar o añadir uno, editar los diccionarios `MOTIVOS` e `ICONOS` y regenerar.

### `generar_iconos_animados_papiit.py`

Lee los iconos de diseño de `papiit-hero/` y escribe sus versiones animadas en `papiit-anim/` con el prefijo `hero_`. No redibuja: envuelve grupos del arte original en `<g>` con clases de animación.

* `--solo proyectos` genera únicamente `hero_icono_proyectos_*` y no toca los demás.
* Sin opciones regenera todos; la salida de los 4 iconos de diseño es idéntica byte a byte a la versión instalada (comprobado el 2026-12-18).

### `generar_icono_proyectos_papiit.py`

Dibuja el icono de «Proyectos anteriores» (activo y reposo) con el triángulo leído de `icono_publicaciones_*.svg`. `--bocetos DIR` escribe además las variantes A y B que se compararon al diseñarlo. Las piezas que anima el script anterior llevan `id` (`#pp-red`, `#pp-nodos`, `#pp-cult-1…4`).

Tras regenerarlo: `python3 tools/generar_iconos_animados_papiit.py --solo proyectos`.

## `optimizar_pdf_papiit.sh`

Copia web de un PDF propio: imágenes a 150 ppi, JPEG calidad 75, imágenes repetidas una sola vez y PDF linealizado («Fast Web View»). Si el resultado no es válido, cambia el número de páginas o no pesa menos, copia el original sin cambios. Trabaja **solo en local**. El original se guarda a mano en `design/pdf-originales/`.

## Limpieza de CSS (`limpieza_css/`)

Utilidades para mantener `style.css` sin reglas muertas. Solo evalúan los selectores que viven dentro de `.papiit-theme-wrapper`; lo que apunta al tema de Omeka se conserva siempre.

Flujo recomendado:

```bash
# 1. En seco: con «-» como salida solo lista lo que borraría, sin tocar nada
python3 tools/limpieza_css/cssclean.py src/PAPIIT/style.css - \
  src/PAPIIT/papiit.html src/PAPIIT/coleccionesPAPIIT/*.html src/PAPIIT/coleccionesPAPIIT/test/*.html
# 2. Revisar la lista y, si es correcta, aplicar
python3 tools/limpieza_css/cssclean.py src/PAPIIT/style.css src/PAPIIT/style.css \
  src/PAPIIT/papiit.html src/PAPIIT/coleccionesPAPIIT/*.html src/PAPIIT/coleccionesPAPIIT/test/*.html
python3 tools/limpieza_css/dedupe.py src/PAPIIT/style.css
python3 tools/limpieza_css/fmt.py src/PAPIIT/style.css src/PAPIIT/papiit.html src/PAPIIT/coleccionesPAPIIT/*.html
```

* Pasar **todas** las páginas, incluida la de prueba, o se borrarán reglas que solo usa ella.
* Las clases que añade el JavaScript deben estar en `JS_CLASSES` de `cssclean.py`.
* Verificar **siempre** con capturas antes y después ([`verificacion.md`](verificacion.md)).
