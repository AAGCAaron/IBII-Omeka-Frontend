# Actualización PAPIIT · Icono y página de prueba de «Proyectos anteriores»

> **Documento histórico (solo consulta).** Registro de una sesión de trabajo anterior a la reorganización de la documentación (2026-12-18). Las rutas, nombres de archivo y pendientes que menciona pueden haber cambiado: el estado actual está en [`docs/`](../README.md).

**Fecha:** 1 de diciembre de 2026
**Plan:** `docs/papiit/plan_seccion_proyectos_anteriores.md`
**Alcance de esta sesión (decisión del usuario):** solo el icono y una **página de prueba**. Las demás páginas de PAPIIT (Home, Publicaciones, Difusión, Responsables, Participantes) **no se tocaron**; se modificarán cuando la página nueva quede aprobada.

---

## 1. Icono de la sección (fases 1 y 2 del plan)

### 1.1 Diseño elegido
* **Motivo:** globo con la silueta de **América del Norte** y **3 nodos** (Canadá, EUA, México), unido por líneas de red a **4 iconos culturales**: claqueta (cine), nota musical (música), libro abierto (editorial) y televisión (medios).
* **Variante A, «alrededor»** (elegida por el usuario frente a la B, «arco superior»): claqueta arriba a la izquierda, nota a la izquierda, libro abajo y televisión a la derecha, con el globo centrado en el triángulo.
* **Tonos** (aprobados): oscuro `#00504B`, base `#00837B` y claro `#3FBFB3`, más blanco.
* **Red:** claqueta → Canadá, nota → EUA, libro → México y televisión → EUA.

### 1.2 Cómo se construyó
* **Generador nuevo:** `tools/generar_icono_proyectos_papiit.py` → `assets/vendor/papiit-hero/icono_proyectos_{activo,reposo}.svg` (4,5 y 3,9 KB). Con `--bocetos DIR` escribe las variantes A y B para comparar.
* **Triángulo:** se lee el trazado de `icono_publicaciones_activo.svg` / `_reposo.svg` (no se redibuja). Para el reposo, el motivo se dibuja en las coordenadas del activo y se lleva al triángulo pequeño con la transformación medida entre ambos (escala 0.6813).
* **Silueta del continente:** un contorno geográfico real (unos 100 puntos de longitud y latitud) proyectado en vista ortográfica centrada en 100° O, 45° N y acercado ×1.35. La primera versión dibujada a mano no se reconocía como América del Norte.
* **Activo:** motivo en tono claro con trazos oscuros, sombra oscura detrás del globo y brillo blanco; reducido un 10 % alrededor del centro del triángulo para igualar el peso visual de los otros cuatro iconos.
* **Reposo:** motivo compacto **dentro** del triángulo (las líneas blancas se perderían fuera): claqueta, nota y libro en las tres esquinas y la televisión en el borde derecho; globo con el continente en blanco; iconos culturales simplificados (sin franjas, renglones ni patas) para que se lean a ≈ 90 px.
* Comparación final en una lámina con los 4 iconos actuales a tamaño real (caja de 250 px).

### 1.3 Animación «pulsos por la red»
* `tools/generar_iconos_animados_papiit.py` tiene una función nueva, `animar_proyectos()`, y la opción **`--solo proyectos`**, que genera únicamente `papiit-anim/hero_icono_proyectos_{activo,reposo}.svg` sin regenerar los animados ya instalados (comprobado con `git status`: solo aparecen los 2 archivos nuevos).
* **Destellos:** una copia de las líneas de red, encima de ellas, con trazo discontinuo (`pathLength="100"`, patrón 10/200) cuyo `stroke-dashoffset` va de 10 a −100: el destello recorre cada línea del icono cultural al nodo, escalonado cada 0,5 s. Es blanco en el activo y oscuro en el reposo (el tono claro no se veía sobre las líneas blancas).
* Los **nodos** laten al recibir el destello y los **iconos culturales** flotan (`pa-bob`) con retardos distintos.
* **Comprobado en Firefox:** sin animación, el SVG animado es idéntico al estático (reposo 0 píxeles de diferencia; activo, una fracción de píxel de suavizado). Respeta `prefers-reduced-motion`. Sin `filter`.

---

## 2. CSS (`src/PAPIIT/style.css`) — solo reglas nuevas
**Se añadieron 41 líneas y no se modificó ni quitó ninguna regla existente** (comprobado con `diff`), así que pegar este CSS no cambia el aspecto de las demás páginas.

| Sección del CSS | Regla nueva |
| :--- | :--- |
| 4 · Hero | `.papiit-sec-proyectos` → `--papiit-theme: #00837B`, `--papiit-theme-dark: #00504B` |
| 5 · Sub-héroes | `.papiit-sec-proyectos` → `--papiit-theme-light: #3FBFB3`, **halo claro** `rgba(180, 232, 226, 0.6)` |
| 8 · Iconos | Reposo (estático y `.is-live`), activo (Hero, hub, `.papiit-ico-proyectos`) y activo animado (hover y foco de la tarjeta, `.is-live`, hover de la mini navegación), con doble ruta servidor + local |
| 7 · Directorio | `.papiit-tone-proyectos` → `--tone: #00837B`, `--tone-ink: #006A63` |

**Halo del sub-hero:** con el halo verde (como el de las demás secciones), el triángulo y los trazos oscuros se fundían con el fondo petróleo. Se usó un halo claro, la misma solución que tiene Difusión.

Las reglas de la tarjeta del Hero y del hub ya están, pero no se usan hasta que se añada la 5.ª tarjeta al Home.

---

## 3. Página de prueba
**Archivo:** `src/PAPIIT/coleccionesPAPIIT/test/proyectos-anteriores.html` (rutas locales `../../../../assets/` y `../../style.css`, por estar un nivel más abajo).

* **Estructura** de las subpáginas: bloque «BORRAR PARA PRODUCCIÓN», wrapper, sub-hero, mini navegación, isla y el script de rendimiento (copiado tal cual de `responsables.html`).
* **Sub-hero** `.papiit-sec-proyectos`: eyebrow «Proyecto **PAPIIT IN303820**», título «Proyectos / anteriores», descripción con el texto que dio el usuario y el icono `.papiit-ico-proyectos`.
* **Mini navegación de 5 ítems:** columnas `col-6 col-lg` y `justify-content-center` (en escritorio 5 iguales; en tableta y celular 2 + 2 + 1, con la 5.ª centrada). «Proyectos anteriores» es el `span.is-current`.
* **Isla** `.papiit-tone-proyectos` con cabecera centrada: título del proyecto y «PAPIIT IN303820 · 2021-2022 · Centro de Investigaciones sobre América del Norte (CISAN), UNAM». **El cuerpo está vacío** (comentario «CONTENIDO PENDIENTE»): el contenido lo entregará el usuario; no se inventó texto.
* **Verificado** en capturas a 1600, 900 y 420 px y en comparación con el sub-hero de Participantes. Balance de `<div>`: 26/26.

---

## 4. Pendiente
1. **Aprobación** de la página de prueba.
2. **Contenido** del proyecto IN303820 (productos, integrantes, enlaces) y texto de la tarjeta del hub.
3. Al aprobarse (fases 4 a 7 del plan): 5.ª tarjeta del Hero en 5 columnas, tarjeta del hub a ancho completo, 5.º ítem en la mini navegación de las 4 subpáginas, mover la página de `test/` a `coleccionesPAPIIT/`, crear la página `proyectos-anteriores` en Omeka y medir la compensación del triángulo activo en la tarjeta del Hero.
4. **Despliegue:** subir al servidor `papiit-hero/icono_proyectos_{activo,reposo}.svg` y `papiit-anim/hero_icono_proyectos_{activo,reposo}.svg` (hace falta antes de probar la página en Omeka, porque el CSS los pide por la ruta del servidor).
