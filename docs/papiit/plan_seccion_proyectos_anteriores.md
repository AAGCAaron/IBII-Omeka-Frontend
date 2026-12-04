# Plan · Nueva sección «Proyectos anteriores» e icono del Hero (PAPIIT)

**Fecha:** 1 de diciembre de 2026
**Estado (1-dic-2026):** fases 1 y 2 hechas (icono, variante A, y su animación); fase 3 hecha solo con reglas nuevas; la página existe como **prueba** en `coleccionesPAPIIT/test/proyectos-anteriores.html`. Fases 4 a 7 en espera de aprobación (no se tocaron las demás páginas). Detalle en `actualizacion_proyectos_anteriores.md`.
**Objetivo:** crear una quinta sección del sitio PAPIIT para el proyecto anterior **PAPIIT IN303820 «Redes transnacionales de transmisión de conocimiento en las industrias culturales de América del Norte» (2021-2022)**, proyecto colectivo adscrito al Centro de Investigaciones sobre América del Norte (CISAN) de la UNAM. La sección lleva un icono nuevo con el mismo estilo que los cuatro iconos de diseño del Hero.

---

## 1. Decisiones tomadas con el usuario

| Tema | Decisión |
| :--- | :--- |
| Nombre de la sección | **«Proyectos anteriores»** (pestaña del Hero, mini navegación y título de la página) |
| Motivo del icono | **Globo con iconos culturales**: globo con la silueta de **América del Norte** y **3 nodos** (Canadá, Estados Unidos, México), unido por **líneas curvas** («red de transmisión») a **4 iconos culturales**: **claqueta** (cine), **nota musical** (música), **libro abierto** (editorial) y **televisión/pantalla** (medios). Sin fábrica |
| Color de la sección | **Verde azulado `#00837B`** (ya está en la paleta 2026) |
| Versiones del icono | Las tres, como los demás: **activo** (a color), **reposo** (líneas blancas) y **animado** |
| Animación | **Pulsos por la red**: puntos de luz que viajan por las líneas desde los iconos culturales hasta el globo, mientras los iconos flotan un poco. Se anima solo con `.is-live` (≈ 4 s al aparecer y al tocar), según la sección 5.6 de `agents.md` |
| Hero del Home | **5 columnas iguales** en escritorio (en celular: 2 + 2 + 1 centrada) |
| Hub inferior del Home | La 5.ª tarjeta va **a ancho completo al final**; las 4 actuales no cambian |
| Contenido de la página | **Lo entrega el usuario después.** Mientras tanto se arma el esqueleto (sub-hero, mini navegación e isla vacía). No se inventan textos |

> **Excepción a una regla vigente:** `agents.md` (5.2) marca el Hero como «de diseño: no rediseñar». El cambio a 5 columnas lo pidió expresamente el usuario. Solo se toca la fila de navegación; la cabecera, la caja de texto y los 4 iconos existentes quedan como están.

---

## 2. Especificación del icono

### 2.1 Estilo que debe respetar (tomado de los 4 iconos actuales)
* **Triángulo base** que apunta a la izquierda, con **el mismo trazado** que el de los iconos del Hero (se copia el `path` del triángulo de `icono_publicaciones_activo.svg`, sin redibujarlo).
* **`viewBox` de 520 × 520** en el activo, como los demás, para que tenga el mismo tamaño aparente en la tarjeta.
* **Tres tonos del color de la sección + blanco**, en clases `.st0…`:

  | Sección | Oscuro | Base | Claro |
  | :--- | :--- | :--- | :--- |
  | Publicaciones | `#725915` | `#B08900` | `#F9BA0D` |
  | Difusión | `#00242C` | `#00546C` | `#00A6C2` |
  | Responsables | `#5B150B` | `#91230D` | `#BC2E18` |
  | Participantes | `#9A3915` | `#D3530F` | `#EF7A4E` |
  | **Proyectos anteriores (propuesta)** | **`#00504B`** | **`#00837B`** | **`#3FBFB3`** |

  Los valores oscuro y claro son una propuesta que se valida con capturas junto a los otros cuatro (fase 1).
* **El motivo se sale del triángulo** (como el libro, el globo o las personas en órbita) y lleva trazos en el tono oscuro.
* **Reposo:** el mismo dibujo en **líneas blancas** sobre el triángulo, en un `viewBox` más amplio (los actuales usan ≈ 605 × 605), así que se ve más pequeño. La versión de reposo es la que más se ve, porque es la de las tarjetas en reposo.

### 2.2 Composición propuesta
```text
              [claqueta]
                   ╲
   [nota ♪] ──────  ●  Canadá
                 ╱‾‾‾‾‾‾‾╲
                │  ▄▄▄●   │   ← globo con América del Norte
                │  ███● ──┼──── [televisión]
                │   ▀█    │       EUA
                 ╲_______╱
                   ╱   México
          [libro]╱
      (todo sobre el triángulo verde azulado)
```
* **Globo:** círculo en tono claro con el contorno oscuro; continente en tono base; 3 nodos blancos con borde oscuro sobre Canadá, EUA y México. **Sin meridianos**, para no confundirlo con el globo de Difusión.
* **Iconos culturales:** pequeños (≈ 1/4 del diámetro del globo), en arco alrededor del globo y repartidos para equilibrar el triángulo. Asignación propuesta de líneas: claqueta → Canadá, nota → EUA, televisión → EUA, libro → México (dos iconos comparten el nodo de EUA).
* **Líneas de red:** curvas suaves de trazo oscuro, de grosor similar a los trazos de los otros iconos.

### 2.3 Riesgo conocido: 4 iconos en la versión de reposo
Con 4 iconos culturales, la versión de reposo (líneas blancas, ≈ 80–110 px en pantalla) puede verse saturada. Plan:
1. Probar primero el reposo **completo** a tamaño real.
2. Si no se lee bien, simplificarlo **solo en reposo** (líneas más gruesas, sin detalles internos de los iconos, y la televisión como un rectángulo con antena).
3. Si aún así no funciona, **consultar al usuario** antes de quitar algún icono.

### 2.4 Cómo se produce
* **Generador nuevo:** `tools/generar_icono_proyectos_papiit.py` escribe `icono_proyectos_activo.svg` e `icono_proyectos_reposo.svg` en `assets/vendor/papiit-hero/`. Los SVG generados **no se editan a mano** (regla de `agents.md`, sección 8): todo ajuste se hace en el script.
* El script toma el `path` del triángulo de un SVG existente y dibuja el resto con primitivas SVG (círculos, `path`, rectángulos redondeados).
* **Solo** `path`, `circle`, `rect`, `g` y `<style>` con clases: nada de filtros, máscaras ni degradados complejos, para que pese poco y la animación sea ligera (el icono de Difusión pesa 29 KB; objetivo ≤ 15 KB).

---

## 3. Fases de ejecución

### Fase 1 · Bocetos del icono (requiere la aprobación del usuario)
1. Escribir el generador con la composición de la sección 2.2.
2. Generar **2 variantes** de acomodo (por ejemplo, iconos en arco superior o alrededor del globo) en activo y reposo.
3. Mostrar una **lámina comparativa** con los 5 iconos (4 actuales + nuevo) sobre fondo petróleo, a tamaño real de la tarjeta y del sub-hero, y ajustar los tonos oscuro y claro.
4. **El usuario elige** una variante y aprueba los colores. No se pasa a la fase 2 sin ese visto bueno.

### Fase 2 · Versión animada
1. Añadir el icono a `tools/generar_iconos_animados_papiit.py`:
   * **Pulsos:** cada línea de red se duplica como trazo claro con `stroke-dasharray` corto, y se anima `stroke-dashoffset` para que el destello recorra la línea del icono cultural al nodo. Se escalonan con retardos (`.pa-d1`, `.pa-d2` y uno nuevo `.pa-d3`).
   * **Flotación:** los 4 iconos culturales con `.pa-bob` y retardos distintos.
   * Nodos con `.pa-blink` suave al recibir el pulso.
2. Salida: `assets/vendor/papiit-anim/hero_icono_proyectos_{activo|reposo}.svg`.
3. **Comprobaciones:** sin animar, cada versión debe ser idéntica píxel a píxel a la estática (`magick compare -metric AE`); respeta `prefers-reduced-motion`; sin `filter`.

### Fase 3 · CSS (`src/PAPIIT/style.css`, cada cosa en su sección del índice)
1. **Variables** (sección 4 · Hero): `--papiit-proy: #00837B` y `--papiit-proy-dark` (oscuro aprobado en la fase 1), y la clase `.papiit-sec-proyectos` en los **dos** bloques donde hoy se definen las 4 secciones (líneas ≈ 232 y ≈ 950).
2. **Icono** (sección 8 · Iconos animados): las mismas reglas que tiene Participantes (líneas ≈ 1846–1866):
   * `.papiit-sec-proyectos .papiit-icon-rest` (reposo estático) y `.is-live` (reposo animado);
   * `.papiit-icon-active`, `.papiit-hub-icon` y `.papiit-ico-proyectos` (activo estático);
   * hover/foco de la tarjeta, `.is-live`, y hover de la mini navegación → activo animado.
   * Todas con el patrón de **doble ruta** (servidor + local).
3. **Compensación del triángulo activo:** medir si la capa activa «salta» respecto a la de reposo al pasar el cursor y, si hace falta, ajustar `background-size` y `background-position`, como en Responsables y Participantes.
4. **Fila de 5 columnas** (sección 4): ver la fase 4.

### Fase 4 · Hero del Home (`src/PAPIIT/papiit.html`)
1. Añadir la 5.ª `.papiit-nav-card.papiit-sec-proyectos` con sus dos capas de icono, su pestaña `.papiit-nav-tab` y su enlace `a.papiit-nav-label.stretched-link` a la página nueva.
2. Cambiar las columnas de la fila de `col-6 col-lg-3` a `col-6 col-lg` (5 columnas iguales) y poner `justify-content-center` en la `.row`, para que en celular la 5.ª tarjeta quede centrada.
3. **Volver a medir:**
   * tamaño del icono: `--papiit-nav-icon-size: min(130cqw, 250px)` se reduce solo al estrecharse la columna (≈ 20 % menos); confirmar que sigue viéndose bien;
   * solape (`-0.26 ×` tamaño) y `margin-top: -1.75rem` de la fila;
   * que la pestaña «PROYECTOS ANTERIORES» quepa (es la etiqueta más larga; si se parte en dos líneas, ajustar el `font-size` de las pestañas solo en `lg`, o pedir al usuario una versión corta);
   * que la isla del Hero siga cabiendo en **1080p** (≈ 790 px).
4. **Hub inferior:** añadir la 5.ª `.papiit-hub-card.papiit-sec-proyectos` en una `col-12` al final, con su `.papiit-hub-icon` y su `.btn-papiit-theme`. Texto del hub: **pendiente del usuario**.

### Fase 5 · Mini navegación de las subpáginas
* En `publicaciones.html`, `productosDeDifusionYDivulgacion.html`, `responsables.html` y `participantes.html`: añadir el 5.º `.papiit-subnav-item.papiit-sec-proyectos` y pasar las columnas a `col-6 col-lg` con `justify-content-center`.
* Comprobar que «Proyectos anteriores» quepa en el ítem (en `lg` cada ítem queda ≈ 20 % más estrecho).

### Fase 6 · Página nueva (esqueleto)
* **Archivo:** `src/PAPIIT/coleccionesPAPIIT/proyectosAnteriores.html`, a partir de la estructura de `responsables.html` (bloque «BORRAR PARA PRODUCCIÓN», wrapper, sub-hero, mini navegación con `span.is-current`, script de rendimiento).
* **Sub-hero:** `.papiit-subhero-main.papiit-sec-proyectos`, icono `.papiit-subhero-icon.papiit-ico-proyectos`. Lo único con texto confirmado: el título «Proyectos anteriores» y los datos del proyecto que dio el usuario (clave **IN303820**, título, **2021-2022**, adscripción al **CISAN-UNAM**).
* **Isla:** `.pp-island.papiit-reveal` con su tono, vacía hasta que llegue el contenido.
* **Tono de isla:** añadir `.papiit-tone-proyectos` (`--tone: #00837B`) en la sección 6 del CSS si la página lo necesita.
* **Omeka:** el usuario crea la página en el sitio `papiit` con la ruta **`proyectos-anteriores`** (enlace absoluto: `https://mediateca.iibi.cisan.unam.mx/s/papiit/page/proyectos-anteriores`) y, si quiere, la añade al menú de Lively.

### Fase 7 · Despliegue
1. **La IA:** `rsync` de los 4 SVG nuevos (`papiit-hero/` y `papiit-anim/`) a carpetas temporales del servidor y comparación de SHA-256 (requiere que el usuario autorice SSH).
2. **El usuario:** `sudo cp` + `chown` a `vendor/` (comando de la sección 7 de `agents.md`).
3. **La IA:** `curl` → HTTP 200 de los 4 SVG.
4. **El usuario:** pega en Omeka el `style.css`, `papiit.html`, las 4 subpáginas y la página nueva.

---

## 4. Archivos afectados

| Archivo | Cambio |
| :--- | :--- |
| `tools/generar_icono_proyectos_papiit.py` | **Nuevo**: genera el activo y el reposo |
| `tools/generar_iconos_animados_papiit.py` | Añade el icono nuevo y el pulso por las líneas |
| `assets/vendor/papiit-hero/icono_proyectos_{activo,reposo}.svg` | **Nuevos** |
| `assets/vendor/papiit-anim/hero_icono_proyectos_{activo,reposo}.svg` | **Nuevos** |
| `src/PAPIIT/style.css` | Variables, `.papiit-sec-proyectos`, reglas del icono, posible compensación, fila de 5 |
| `src/PAPIIT/papiit.html` | 5.ª tarjeta del Hero (5 columnas) y 5.ª tarjeta del hub |
| `src/PAPIIT/coleccionesPAPIIT/*.html` (4) | 5.º ítem de la mini navegación |
| `src/PAPIIT/coleccionesPAPIIT/proyectosAnteriores.html` | **Nueva** (esqueleto) |
| `docs/papiit/actualizacion_<tema>.md` + `agents.md` | Documentación de la sesión de ejecución |

---

## 5. Verificación (antes de dar cada fase por terminada)
* **Capturas** (Firefox headless) a **1600, 1366, 900 y 420 px** del Home y de una subpágina, comparadas con el estado actual. Las 4 tarjetas existentes deben verse igual, salvo el ancho.
* **Hover/foco** de la 5.ª tarjeta (con `:focus-within`, porque el puntero simulado no genera `:hover`): la capa activa aparece sin «saltar».
* **Rendimiento:** el icono nuevo se pinta estático por defecto y solo se anima con `.is-live`.
* **Animado sin mover = estático** píxel a píxel.
* **Balance de `<div>`** en todos los HTML tocados.
* **Altura del Hero** ≤ 1080p en 1920 × 1080.

---

## 6. Pendiente del usuario
1. **Aprobar los bocetos** del icono y la paleta (fase 1).
2. **Contenido de la página** «Proyectos anteriores»: descripción del sub-hero, texto de la tarjeta del hub y contenido del proyecto IN303820 (productos, integrantes, enlaces).
3. **Confirmar la ruta** de la página en Omeka (`proyectos-anteriores`) y si se añade al menú de Lively.
4. **Autorizar SSH** para la fase 7, o ejecutar el usuario los comandos de subida.

> **Nota:** el nombre «Proyectos anteriores» es genérico y deja espacio para sumar otros proyectos, pero el icono habla de un proyecto concreto (industrias culturales de América del Norte). Si en el futuro se añaden proyectos de otro tema, el icono podría quedarse corto; por ahora es coherente porque solo existe el IN303820.
