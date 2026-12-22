# Actualización de Iconos — Hero interactivo PAPIIT

> **Documento histórico (solo consulta).** Registro de una sesión de trabajo anterior a la reorganización de la documentación (2026-12-18). Las rutas, nombres de archivo y pendientes que menciona pueden haber cambiado: el estado actual está en [`docs/`](../README.md).

**Periodo de trabajo:** del 17 al 19 de noviembre de 2026
**Proyecto:** PAPIIT IG300724 «Comunidades digitales emergentes de creación de conocimiento» (UNAM / IIBI / CISAN)
**Sitio:** `https://mediateca.iibi.cisan.unam.mx/s/papiit/` (Omeka S v4.2.0)
**Fuente del diseño:** `design/papiit-2026/Final_el completo.pdf` + `plan_animacion_logos_papiit.md`

### Resumen

| Ámbito | Qué se hizo | Estado |
| :--- | :--- | :--- |
| Home PAPIIT (`papiit.html`) | Hero vectorial interactivo según el PDF (secciones 1 a 3), rediseño del sello y de la caja de texto (sección 7), iconos convertidos en botones (sección 8). | Código listo |
| Subpáginas (`coleccionesPAPIIT/*.html`) | Nuevo Hero con el color de cada sección, el icono como protagonista y la mini navegación «Estás aquí» (sección 9). | Código listo |
| Enlaces | Todas las URL de `src/PAPIIT/` pasaron de la IP `132.248.159.9` al dominio `mediateca.iibi.cisan.unam.mx` (sección 8). | Código listo |
| Difusión y Divulgación | Iconos y colores de diseño en las 6 islas; Ponencias en rojo con el icono de YouTube (sección 12). | Publicado |
| Publicaciones | Mismo estilo de iconos y colores en las 3 islas, con tarjetas horizontales (sección 14). | Código listo; falta instalar `papiit-publicaciones/` en el servidor |
| Ancho en Omeka (tema Lively) | Ajuste «full-bleed» para que el diseño ocupe todo el ancho (sección 11). | Código listo |
| Servidor | Se instalaron `papiit-hero/` (iconos, logos y fuentes), `pdfjs/` (visor PDF) y `papiit-difusion/` (iconos de Difusión) en `vendor/` (secciones 10 y 13). | **Instalado y verificado** |
| Panel de Omeka S | CSS y HTML pegados en producción por el responsable. Comprobado en la página de Difusión (sección 13). | **Publicado** |

---

## 1. Qué se hizo

Se sustituyó el Hero anterior (GIF `aaf7c5d0...gif` + barra inferior informativa) por un **Hero vectorial interactivo** que replica las 5 mesas de trabajo del PDF:

| Estado | Página del PDF | Comportamiento implementado |
| :--- | :---: | :--- |
| Reposo | 1 | Cabezal con logos + título, etiqueta *Proyecto PAPIIT IG300724*, caja celeste y 4 iconos triangulares pequeños sobre pestañas azul petróleo. |
| Publicaciones activo | 2 | El icono crece y "sale" del triángulo, la tarjeta sube 6 px y la pestaña se pinta de dorado `#B08900`. |
| Difusión activo | 3 | Igual, en cian `#00546C`. |
| Responsables activo | 4 | Igual, en vino `#91230D`. |
| Participantes activo | 5 | Igual, en terracota `#D3530F`. |

Además, las 4 tarjetas del bloque **"Secciones del Proyecto"** (hub inferior) cambiaron sus iconos de Bootstrap Icons por los nuevos iconos triangulares, con borde y botón en el color temático de cada sección.

### Decisiones técnicas importantes

- **Cero JavaScript.** Toda la animación es CSS (`:hover`, `:focus-within`, `transition`). Funciona aunque el tema de Omeka S no cargue scripts y no hay nada que el *HTML Purifier* pueda borrar.
- **Sin etiquetas `<svg>` en el HTML.** Los SVG se cargan como `background-image` desde `style.css` (regla de `agents.md`). En el HTML sólo hay `<span>` con `&zwj;` para que el Purifier no los borre por estar vacíos.
- **Sin estilos en línea** en el nuevo Hero ni en las tarjetas del hub (todo son clases en `style.css`).
- **Navegación por tarjeta completa** con `.stretched-link` (sin envolver bloques en `<a>`).
- **Accesible:** funciona con teclado (Tab → `:focus-within`), en móvil al tocar, y respeta "reducir movimiento" del sistema operativo.
- **Responsive:** 4 columnas en escritorio, cuadrícula 2×2 en tableta y móvil. En móvil los logos pasan a una franja propia encima del título.
- **Texto central siempre azul petróleo `#013E4C` sobre celeste `#84C2CC`**: nunca se anima ni cambia a gris (regla 5 del plan). La variante gris `#706F6F` del PDF se descartó, así que la pestaña activa toma el color de su sección en lugar de gris.

---

## 2. Archivos modificados

| Archivo | Cambio |
| :--- | :--- |
| `src/PAPIIT/papiit.html` | Nuevo bloque Hero (reemplaza el GIF y la barra inferior) y tarjetas del hub con los nuevos iconos y clases. Los "Banners informativos rápidos" se dejaron como estaban. |
| `src/PAPIIT/style.css` | Nueva sección al final: **"HERO INTERACTIVO PAPIIT"** (`@font-face`, paleta, cabezal, logos, caja de texto, tarjetas, estados activos, hub, responsive). Las clases antiguas no se tocaron. |
| `src/PAPIIT/coleccionesPAPIIT/publicaciones.html` | Nuevo Hero de sección en dorado, con mini navegación «Estás aquí» (sección 9). |
| `src/PAPIIT/coleccionesPAPIIT/productosDeDifusionYDivulgacion.html` | Nuevo Hero de sección en cian (sección 9). |
| `src/PAPIIT/coleccionesPAPIIT/responsables.html` | Nuevo Hero de sección en vino (sección 9); las fotos pasaron de la IP al dominio (sección 8). |
| `src/PAPIIT/coleccionesPAPIIT/participantes.html` | Nuevo Hero de sección en terracota (sección 9). |
| `assets/vendor/papiit-hero/` *(nuevo)* | SVG optimizados y tipografías. **Ya instalados en el servidor** (sección 10). |
| `assets/vendor/papiit-difusion/` *(nuevo)* | 15 iconos de Difusión y Divulgación. **Ya instalados en el servidor** (sección 13). |
| `docs/actualizacion Iconos.md` *(nuevo)* | Este documento. |

---

## 3. Recursos generados (`assets/vendor/papiit-hero/`)

Los SVG originales de Illustrator se limpiaron: se quitaron metadatos y espacios, se separaron los logos y se normalizó el `viewBox` para que los 4 triángulos queden alineados al mismo tamaño.

| Archivo nuevo | Origen | Peso |
| :--- | :--- | ---: |
| `icono_publicaciones_activo.svg` | `publicaciones_icono_front_iconoseleccionado_Mesa de trabajo 1 copia.svg` | 7.6 KB |
| `icono_publicaciones_reposo.svg` | `publicaciones_icono_front_iconoseleccionado_Mesa de trabajo 1.svg` | 7.2 KB |
| `icono_difusion_activo.svg` | `dif_div_icono_front_iconoseleccionado.svg` | 28 KB |
| `icono_responsables_activo.svg` | `responsables_icono_front_iconoseleccionado.svg` | 17 KB |
| `icono_participantes_activo.svg` | `participantes_icono_front_iconoseleccionado.svg` | 26 KB |
| `logo_unam.svg` | `logos_institucionales.svg` (grupo 1) | 130 KB |
| `logo_iibi.svg` | `logos_institucionales.svg` (grupo 3) | 2 KB |
| `logo_cisan.svg` | `logos_institucionales.svg` (grupo 2, incluye PNG incrustado) | 25 KB |
| `logo_dgapa.svg` | `logos_institucionales.svg` (grupo 4) | 9 KB |
| `antonio-bold.ttf` | `antonio.bold.ttf` | 47 KB |
| `roboto-regular.ttf` | `Roboto/Roboto-Regular.ttf` | 164 KB |
| `roboto-medium.ttf` | `Roboto/Roboto-Medium.ttf` | 164 KB |
| `LICENSE-Roboto.txt` | Licencia de Roboto | — |

### Archivos del diseño que **no** se usan (y por qué)

| Archivo | Motivo |
| :--- | :--- |
| `cinta_cabezalazul.svg` (6.2 MB) | Se reconstruyó con CSS: fondo `#013E4C` + patrón + degradado gris para la cinta. |
| `cabezal_antoniofont.svg` (4.2 MB) | El título ahora es texto real (`<h1>`) con la fuente Antonio Bold: pesa menos, se puede seleccionar y lo leen los buscadores. |
| `fondo_degradado3_formatos_*.svg` (0.9–2.1 MB) | Se sustituyó por un patrón isométrico de ~1 KB embebido en el CSS (data URI), en celeste para el cuerpo y en petróleo para el cabezal. **Es una aproximación**, no una copia exacta del trazo a mano del diseño. |
| `proyecto_papiit.svg` | La etiqueta y la franja de 4 colores ahora son HTML/CSS (texto real). |
| `cuadro_texto_azul_*.svg` | La caja celeste ahora es un `<div>` con el texto real. El texto del PDF tenía erratas ("divulgacióngeneradas", "travès", "deInvestigaciones", "América **Latina** del Norte"), así que se usó el texto que ya estaba en la página. |
| `cuadros_de_texto_*.svg` | La pestaña con apuntador se dibuja con CSS (`clip-path`) usando la misma geometría del polígono original, para poder cambiarle el color en la animación. |

---

## 4. Instalación en el servidor Omeka S

> **Esta instalación ya se hizo.** Los pasos exactos que se siguieron y cómo se verificaron están en la **sección 10**.

Los recursos están en `/var/www/omeka/application/asset/vendor/papiit-hero/` (misma convención que el resto de `vendor/`). Desde el navegador se accede así:

```
https://mediateca.iibi.cisan.unam.mx/application/asset/vendor/papiit-hero/<archivo>
```

Apache ya entrega los archivos con el tipo correcto (`image/svg+xml` y `font/ttf`), así que no hizo falta configurar `AddType`.

> **No hace falta editar rutas.** Cada `url()` del CSS declara dos capas: la de producción (`/application/asset/vendor/papiit-hero/...`) y la local (`../../assets/vendor/papiit-hero/...`). El navegador usa la que exista. Si algún día los archivos se mueven, basta con buscar y reemplazar `/application/asset/vendor/papiit-hero/` en `style.css`.

---

## 5. Probar en local

Las fuentes no cargan bien abriendo el archivo con doble clic (`file://`), porque Firefox bloquea fuentes de carpetas superiores. Conviene levantar un servidor desde la raíz del repositorio:

```bash
cd IBII-Omeka-Frontend
python3 -m http.server 8000
```

Y abrir `http://localhost:8000/src/PAPIIT/papiit.html`.

Se verificó así en Firefox (headless) a 1440 px y a 390 px, en reposo y en estado activo.

---

## 6. Pendientes y observaciones

1. **Iconos de reposo faltantes.** Sólo *Publicaciones* trae su versión de reposo (icono blanco de líneas). Para *Difusión*, *Responsables* y *Participantes* el reposo usa el mismo SVG activo a escala reducida. Si el diseño exporta esos 3 SVG de reposo, basta con agregarlos como `icono_<seccion>_reposo.svg` y añadir en `style.css` una regla como la de `.papiit-sec-publicaciones .papiit-icon-rest`.
2. **Patrón de fondo.** El patrón isométrico es una recreación ligera. Si se quiere el trazo exacto del diseño, pedir a el diseño **un módulo repetible (tile)** del patrón exportado como SVG pequeño.
3. **Conflicto con `agents.md`.** La sección 3 de `agents.md` prohíbe naranjas y amarillos, pero el diseño nuevo los usa oficialmente (dorado `#B08900`, terracota `#D3530F`, título `#DDAA04`). Conviene actualizar esa regla para que futuras IAs no los "corrijan".
4. **Banners informativos rápidos** (Enfoque / 4 Secciones / Red Institucional) siguen con la paleta azul anterior y estilos en línea; no forman parte del PDF. Se pueden adaptar a la nueva paleta si se desea.
5. **Logo UNAM** (130 KB) es el más pesado por la cantidad de trazos del escudo; con la compresión gzip del servidor baja a una fracción.

---

## 7. Rediseño v2: `.papiit-desc-box` y `.papiit-project-tag`

Se rediseñaron estos dos bloques para que se vean más modernos e institucionales. Ya no siguen al pie de la letra la caja celeste plana del PDF.

**`.papiit-project-tag` (sello del proyecto)**
- Bloque azul petróleo con el patrón isométrico oscuro, pegado al borde izquierdo y con **corte diagonal** a la derecha (el mismo lenguaje que el apuntador de las pestañas).
- Tres niveles: la etiqueta *Proyecto multidisciplinario* (Roboto, celeste, espaciada), **PAPIIT** en blanco y **IG300724** en naranja (Antonio Bold).
- Debajo, la franja de 4 colores y una **leyenda** con un triángulo de color por sección (Difusión, Publicaciones, Responsables, Participantes).

**`.papiit-desc-box` (texto institucional)**
- Tarjeta blanca con un velo celeste, bordes redondeados, sombra suave y la **franja de 4 colores en el borde superior**.
- Triángulo celeste decorativo en la esquina superior derecha, como eco de los iconos.
- Encabezado *Acerca del proyecto* con un distintivo cuadrado (`bi-diagram-3-fill`).
- El texto oficial se dividió en tres partes, **sin cambiar ninguna palabra**:
  1. `.papiit-desc-lead`: la primera oración destacada (Roboto Medium, con filete celeste a la izquierda).
  2. `.papiit-desc-text`: el resto del párrafo, justificado.
  3. `.papiit-desc-collab`: el bloque de colaboración, con fondo celeste tenue, borde petróleo, icono `bi-buildings`, los nombres de las instituciones en `<strong>` y las pastillas **IIBI · CISAN · UNAM**.
- Todo el texto sigue siendo azul petróleo `#013E4C`, nunca gris.
- En móvil se reducen la frase destacada y el triángulo, el texto se alinea a la izquierda y el bloque de colaboración se apila.

Sigue sin JavaScript, sin `<svg>` y sin estilos en línea. Los iconos `<i>` llevan `&zwj;` para que el HTML Purifier no los borre.

---

## 8. Iconos como botones y nuevo dominio

- **Los 4 iconos triangulares del Hero ahora son enlaces** (`<a class="papiit-nav-icon">`) que llevan a su subpágina. La pestaña con el nombre de cada sección también sigue siendo un enlace.
  - El cuadro de cada icono es más ancho que su columna, para que el icono activo pueda "salir" del triángulo. Por eso solo la zona central (un `::after` invisible) recibe el clic: así nunca se activa por error la tarjeta vecina.
  - Con el teclado, al llegar con Tab al icono se activa la animación y aparece un halo.
- **La leyenda de colores** bajo el sello del proyecto también es ahora un conjunto de enlaces: al pasar el cursor, el texto toma el color de su sección.
- **Todos los enlaces de `papiit.html`** (iconos, pestañas, leyenda y botones del hub) usan el dominio oficial:

| Sección | URL |
| :--- | :--- |
| Publicaciones | `https://mediateca.iibi.cisan.unam.mx/s/papiit/page/publicaciones` |
| Difusión y divulgación | `https://mediateca.iibi.cisan.unam.mx/s/papiit/page/ProductosDeDifusionYDivulgacion` |
| Responsables | `https://mediateca.iibi.cisan.unam.mx/s/papiit/page/responsables` |
| Participantes | `https://mediateca.iibi.cisan.unam.mx/s/papiit/page/participantes` |

> Las 3 fotos de `coleccionesPAPIIT/responsables.html` también se cambiaron de `http://132.248.159.9/files/asset/...` a `https://mediateca.iibi.cisan.unam.mx/files/asset/...`; se comprobó que el servidor responde 200 en las tres. Ya no queda ninguna referencia a la IP en `src/PAPIIT/`.

---

## 9. Hero de las subpáginas (Publicaciones, Difusión, Responsables, Participantes)

Las 4 subpáginas de `src/PAPIIT/coleccionesPAPIIT/` reemplazan su Hero azul anterior por uno con la misma identidad que el Home. Decisiones tomadas con el usuario:

- **Color de cada sección** sobre la base azul petróleo:
  - Publicaciones: dorado.
  - Difusión: cian. Lleva un halo celeste más claro, porque su triángulo casi coincide con el fondo petróleo.
  - Responsables: vino.
  - Participantes: terracota.
- **Franja compacta de logos** (UNAM, IIBI, CISAN, DGAPA) con el nombre del proyecto a la derecha. En móvil solo se muestran los logos.
- **Icono de la sección como protagonista**: icono grande con un halo del color de la sección y una flotación suave (el anillo punteado que lo rodeaba se retiró a petición del usuario). La flotación se desactiva si el usuario tiene activado "reducir movimiento".
- **Indicador de página actual**: una franja del color de la sección y la insignia «Estás aquí» junto al título.
- **Mini navegación** al pie del Hero con las 4 secciones:
  - La sección actual aparece resaltada (tarjeta blanca, subrayado de color, «Estás aquí») y no es un enlace.
  - Las otras 3 aparecen en gris y recuperan su color al pasar el cursor; llevan a `https://mediateca.iibi.cisan.unam.mx/s/papiit/page/...`.
  - En móvil se acomodan en una cuadrícula de 2×2.
- Los textos descriptivos de cada Hero son los mismos que ya existían, sin cambios.

**Clases nuevas en `style.css`** (sección «HERO DE SUBPÁGINAS PAPIIT»):
- Estructura: `.papiit-subhero`, `.papiit-subhero-logos`, `.papiit-subhero-main`, `.papiit-subhero-title`, `.papiit-subhero-figure`, `.papiit-subhero-icon`, `.papiit-here-badge`.
- Mini navegación: `.papiit-subnav`, `.papiit-subnav-item`, `.is-current`.
- Iconos independientes: `.papiit-ico-publicaciones`, `.papiit-ico-difusion`, `.papiit-ico-responsables`, `.papiit-ico-participantes`. No dependen de la clase de la sección en un elemento padre, así que se pueden anidar sin que se mezclen.

Sigue sin JavaScript, sin `<svg>` y sin estilos en línea en los nuevos bloques. No hay que subir ningún archivo nuevo al servidor: se reutilizan los SVG de `papiit-hero/`.

> Las clases antiguas `.hero-publications` y `.hero-difusion` ya no se usan en el HTML, pero se dejaron en `style.css` por compatibilidad. Las secciones debajo del Hero (listados, tarjetas) no se modificaron.

---

## 10. Despliegue en el servidor (18 de noviembre de 2026)

### 10.1 Datos del servidor

| Dato | Valor |
| :--- | :--- |
| Servidor | `132.248.159.9` (Ubuntu, Apache 2.4.58) |
| Dominio público | `https://mediateca.iibi.cisan.unam.mx` |
| Usuario SSH | `omekaadmin` |
| Instalación de Omeka S | `/var/www/omeka/` |
| Carpeta de recursos | `/var/www/omeka/application/asset/vendor/` (dueño `www-data`) |

### 10.2 Procedimiento

1. **Acceso por llave SSH.** Para no compartir la contraseña, el responsable autorizó una vez la llave pública del equipo de desarrollo:
   ```bash
   ssh-copy-id -i ~/.ssh/id_ed25519.pub omekaadmin@132.248.159.9
   ```
2. **Subida a una carpeta temporal.** `omekaadmin` no puede escribir en `vendor/`, porque pertenece a `www-data`. Por eso los archivos se subieron primero a la carpeta personal del usuario:
   ```bash
   rsync -av --chmod=D755,F644 assets/vendor/papiit-hero/ omekaadmin@132.248.159.9:papiit-hero/
   rsync -a  --chmod=D755,F644 assets/vendor/pdfjs/       omekaadmin@132.248.159.9:pdfjs/
   ```
3. **Verificación de integridad.** Se comparó el SHA-256 de cada archivo local con su copia en el servidor. Las 184 sumas coincidieron (13 de `papiit-hero` y 171 de `pdfjs`).
4. **Instalación en `vendor/`.** El responsable la ejecutó con su contraseña de `sudo`:
   ```bash
   ssh -t omekaadmin@132.248.159.9 'sudo cp -r ~/papiit-hero /var/www/omeka/application/asset/vendor/ && sudo chown -R www-data:www-data /var/www/omeka/application/asset/vendor/papiit-hero'
   ssh -t omekaadmin@132.248.159.9 'sudo cp -r ~/pdfjs /var/www/omeka/application/asset/vendor/ && sudo chown -R www-data:www-data /var/www/omeka/application/asset/vendor/pdfjs'
   ```
5. **Limpieza.** Después de verificar la instalación se borraron las copias temporales `~/papiit-hero` y `~/pdfjs`.

Solo se **agregaron** las carpetas `papiit-hero/` y `pdfjs/`. No se modificó ni se borró ningún archivo existente de Omeka S.

### 10.3 Contenido instalado y verificación pública

**`vendor/papiit-hero/`**: 13 archivos (≈ 655 KB). Los 12 recursos que usa el CSS responden **HTTP 200** desde el dominio público:

| Archivo | Respuesta | Tipo |
| :--- | :---: | :--- |
| `icono_publicaciones_activo.svg` | 200 | `image/svg+xml` |
| `icono_publicaciones_reposo.svg` | 200 | `image/svg+xml` |
| `icono_difusion_activo.svg` | 200 | `image/svg+xml` |
| `icono_responsables_activo.svg` | 200 | `image/svg+xml` |
| `icono_participantes_activo.svg` | 200 | `image/svg+xml` |
| `logo_unam.svg` | 200 | `image/svg+xml` |
| `logo_iibi.svg` | 200 | `image/svg+xml` |
| `logo_cisan.svg` | 200 | `image/svg+xml` |
| `logo_dgapa.svg` | 200 | `image/svg+xml` |
| `antonio-bold.ttf` | 200 | `font/ttf` |
| `roboto-regular.ttf` | 200 | `font/ttf` |
| `roboto-medium.ttf` | 200 | `font/ttf` |
| `LICENSE-Roboto.txt` | — | Licencia (no la usa la página) |

**`vendor/pdfjs/`**: 171 archivos (≈ 3 MB): `pdf.min.js`, `pdf.worker.min.js` y la carpeta `cmaps/`. Se comprobó HTTP 200 en `pdf.min.js`, `pdf.worker.min.js` y un archivo de `cmaps/`. Con esto, el visor PDF de `ArchivoBienesComunales.html` (Museo Tamazola) carga PDF.js desde el propio servidor (`/application/asset/vendor/pdfjs/`) en lugar de la ruta de respaldo.

### 10.4 Pendiente: actualizar el contenido en el panel de Omeka S

Los recursos ya están en el servidor, pero el diseño nuevo **no se verá hasta que se actualice el contenido de las páginas** en el panel de administración:

1. **CSS del sitio PAPIIT:** reemplazarlo por el contenido completo de `src/PAPIIT/style.css`.
2. **HTML de las 5 páginas.** En cada página se pega su archivo **sin** el bloque marcado como `BORRAR PARA PRODUCCIÓN` (`<!DOCTYPE>`, `<head>`, `<body>` y el `<script>` final):

| Página en Omeka S | Archivo |
| :--- | :--- |
| Home PAPIIT | `src/PAPIIT/papiit.html` |
| `/s/papiit/page/publicaciones` | `src/PAPIIT/coleccionesPAPIIT/publicaciones.html` |
| `/s/papiit/page/ProductosDeDifusionYDivulgacion` | `src/PAPIIT/coleccionesPAPIIT/productosDeDifusionYDivulgacion.html` |
| `/s/papiit/page/responsables` | `src/PAPIIT/coleccionesPAPIIT/responsables.html` |
| `/s/papiit/page/participantes` | `src/PAPIIT/coleccionesPAPIIT/participantes.html` |

3. **Revisión final** en el sitio público:
   - En escritorio y en móvil: logos, fuentes Antonio y Roboto, iconos, la animación al pasar el cursor y el «Estás aquí» de cada subpágina.
   - Que los enlaces lleven a las URL de `mediateca.iibi.cisan.unam.mx`.

### 10.5 Mantenimiento futuro

- **Para cambiar un icono o un logo** basta con reemplazar el archivo en `vendor/papiit-hero/`, conservando el mismo nombre. Se sube a `~/` y se copia con `sudo cp`, como en el paso 4. No hay que tocar el HTML ni el CSS.
- **El acceso por llave SSH** del equipo de desarrollo queda autorizado en `~/.ssh/authorized_keys` de `omekaadmin`. Si se quiere retirar al terminar el proyecto, se borra esa línea del archivo.

---

## 11. Ajuste de ancho para el tema Lively de Omeka S

**Problema.** Al pegar el contenido en Omeka S el diseño se veía angosto y con mucho espacio a los lados. El tema **Lively** mete todo el contenido de la página en `#content.container`, que tiene un **máximo de 1440 px** y **30 px de relleno lateral**, además de 4 rem de relleno arriba. A eso se sumaban los márgenes laterales propios de los bloques (`mx-3 mx-lg-5`), así que en pantallas anchas el Hero quedaba reducido y centrado con grandes franjas vacías.

**Solución («full-bleed», solo CSS).** Al inicio de `src/PAPIIT/style.css` se añadió el bloque *«AJUSTE PARA OMEKA S (tema Lively)»*:

```css
html:has(.papiit-theme-wrapper),
body:has(.papiit-theme-wrapper) { overflow-x: clip; }

.papiit-theme-wrapper {
  width: 100vw !important;
  max-width: 100vw !important;
  margin-left: calc(50% - 50vw) !important;
  margin-right: calc(50% - 50vw) !important;
}

#content:has(.papiit-theme-wrapper) { padding-top: 1.5rem; padding-bottom: 0; }
```

- El contenedor `.papiit-theme-wrapper` «sale» del contenedor de Lively y ocupa **todo el ancho de la ventana**. El contenido interior sigue centrado por los `.container` de Bootstrap (máximo 1320 px), así que el texto no se estira de más.
- `overflow-x: clip` evita que aparezca una barra de desplazamiento horizontal y, a diferencia de `hidden`, no rompe los encabezados fijos del tema.
- Las reglas usan `:has(...)`, así que **solo afectan a las páginas que contienen el diseño PAPIIT**. El resto del sitio y el panel de administración no cambian.
- También se redujo el tamaño máximo del título del Home (`.papiit-hero-title`, de 3.4 rem a 2.95 rem) para que en pantallas anchas siga ocupando **2 líneas**, como en el PDF.

**Cómo se comprobó.** Se reconstruyó localmente la página real de Omeka S: el HTML de `mediateca.iibi.cisan.unam.mx` con el CSS del tema Lively cargado desde el servidor, y dentro el nuevo HTML y `style.css`. Se capturó en Firefox a 1920, 1440, 1280 y 390 px:
- Antes del ajuste, el bloque quedaba limitado al ancho del contenedor de Lively.
- Después, ocupa todo el ancho, sin barra horizontal.

> En la vista local sin Omeka (abriendo los HTML de `src/`) el ajuste no tiene efecto visible, porque no existe el contenedor de Lively. Solo se nota en el sitio real.

---

## 12. Iconos y colores de Difusión y Divulgación («iconos extras» de diseño)

**Insumo:** `design/iconos-extras/`. Son 16 SVG: 15 iconos y 1 muestra de la paleta. Según el diseño, **los colores son definitivos** y los iconos todavía pueden cambiar.

**Paleta (Pantone → HEX), una por subsección de la página de Difusión:**

| Subsección | Pantone | Color |
| :--- | :--- | :--- |
| Blogs, Wikis y Sitios Web | P120-16U | `#00546C` |
| Ponencias | P34-16U `#D3530F` → **cambiado a rojo YouTube `#D32F2F`** por decisión del usuario | `#D32F2F` |
| Presentaciones de Libro | P11-16U | `#B08900` |
| Podcast | P3282C | `#00837B` |
| Glosarios | P3965C | `#EDDB00` |
| Bibliografías | P47-8U | `#91230D` |

**Qué se hizo:**
1. **Optimización.** Cada SVG traía un PNG incrustado solo para la sombra (150 KB–1 MB). Se extrajo únicamente el dibujo vectorial, sin el fondo gris ni el PNG, y la sombra se recreó con CSS. Resultado: 15 iconos de 0.5 a 4 KB en `assets/vendor/papiit-difusion/` (6 `seccion_*.svg` y 9 `tarjeta_*.svg`).
2. **Cajas de subsección.** Las 6 cajas de 250×120 px, que tenían estilos en línea y un icono de Bootstrap semitransparente, ahora usan el color de diseño con su icono, una sombra y una franja diagonal sutil (`.papiit-section-badge`).
3. **Títulos.** Cada `h2` de subsección lleva un filete lateral del mismo color.
4. **Portadas de las 14 tarjetas.** Los degradados genéricos (naranja, rojo, gris, verde, azul, violeta) se sustituyeron por el estilo de diseño: fondo gris `#EDEDED`, icono a color con sombra, etiqueta en Antonio Bold, borde inferior y una esquina triangular del color de la subsección. El icono se agranda ligeramente al pasar el cursor por la tarjeta.
5. **Legibilidad.** En Glosarios, el texto de la etiqueta usa un tono oliva oscuro (`#7A7100`), porque el amarillo sobre gris no se lee. El icono y la caja conservan el amarillo exacto.
6. **Sin cambios:** los textos, los enlaces y los botones de acción (YouTube en rojo, Spotify en verde, etc.).

**Ajuste posterior: iconos de sección sin recuadro.** Los 6 `seccion_*.svg` traían su propio cuadrado de color detrás del dibujo. Puestos dentro de la caja de color de cada subsección, se veía un **doble fondo**. Se eliminó ese cuadrado y el icono quedó en blanco puro (`#FFFFFF`) sobre el color de la caja. Además, el icono se agrandó de 92 a 104 px y, en Glosarios (blanco sobre amarillo), se reforzó la sombra para que el icono se lea. Los 9 iconos de tarjeta no tenían recuadro y no cambiaron.

**Ajuste posterior: Ponencias en rojo con el icono de YouTube.** A petición del usuario, las 6 tarjetas de Ponencias usan el **estilo nuevo** de las demás islas (fondo gris `#EDEDED`, etiqueta en Antonio, borde inferior y esquina de color), pero con el **icono de YouTube de Bootstrap** (`bi-youtube`), que el usuario prefirió al de diseño. Toda la isla pasó al **rojo YouTube `#D32F2F`** (texto en `#B71C1C`): la caja del título, su filete, el icono, el borde y la esquina. Esto se aparta del naranja `#D3530F` que proponía el diseño para Ponencias, por decisión del usuario.

**Para cambiar un icono** cuando el diseño entregue la versión final, basta con reemplazar el SVG en `assets/vendor/papiit-difusion/` (y en el servidor) **con el mismo nombre de archivo**.

**Instalación en el servidor:** completada el 19 de noviembre de 2026 (ver sección 13).

---

## 13. Despliegue de los iconos de Difusión y publicación en producción (19 de noviembre de 2026)

### 13.1 Incidencia detectada

Después de pegar el CSS y el HTML en el panel de Omeka S, la página **Difusión y Divulgación** (`https://mediateca.iibi.cisan.unam.mx/s/papiit/page/ProductosDeDifusionYDivulgacion`) mostraba las cajas y las portadas **sin iconos**.

**Diagnóstico:**

| Revisión | Resultado |
| :--- | :--- |
| HTML publicado | Correcto: 14 portadas `.papiit-cover` y 6 cajas `.papiit-section-badge` |
| CSS publicado (`/s/papiit/css-editor`) | Correcto: 15 reglas `.papiit-dicon-*` y la regla `.papiit-cover-bi` |
| `https://mediateca.iibi.cisan.unam.mx/application/asset/vendor/papiit-difusion/*.svg` | **HTTP 404**: la carpeta seguía en `~/papiit-difusion` y aún no se había copiado a `vendor/` |

**Causa:** faltaba el paso con `sudo` que copia la carpeta a `vendor/`. El código estaba bien; solo faltaba ese archivo en el servidor.

### 13.2 Procedimiento aplicado

Es el mismo de la sección 10.2:

1. **Comprobación previa.** Se verificó que lo ya instalado seguía idéntico a la copia local (resumen SHA-256 de cada carpeta):
   - `vendor/papiit-hero/`: igual.
   - `vendor/pdfjs/`: igual.
2. **Subida a una carpeta temporal:**
   ```bash
   rsync -a --chmod=D755,F644 assets/vendor/papiit-difusion/ omekaadmin@132.248.159.9:papiit-difusion/
   ```
   Las 15 sumas SHA-256 coincidieron.
3. **Instalación en `vendor/`.** El responsable la ejecutó con su contraseña de `sudo`:
   ```bash
   ssh -t omekaadmin@132.248.159.9 'sudo cp -r ~/papiit-difusion /var/www/omeka/application/asset/vendor/ && sudo chown -R www-data:www-data /var/www/omeka/application/asset/vendor/papiit-difusion'
   ```
4. **Verificación en producción:**
   - Los 15 archivos responden **HTTP 200** con tipo `image/svg+xml`.
   - El dueño de la carpeta es `www-data:www-data`.
   - El SHA-256 de cada archivo en `vendor/` es igual al local.
5. **Limpieza.** Se borró la copia temporal `~/papiit-difusion`.

### 13.3 Contenido instalado: `vendor/papiit-difusion/` (15 iconos)

| Archivo | Uso | Respuesta |
| :--- | :--- | :---: |
| `seccion_sitios_web.svg` | Caja de «Blogs, Wikis y Sitios Web» | 200 |
| `seccion_ponencias.svg` | Caja de «Ponencias» | 200 |
| `seccion_presentaciones.svg` | Caja de «Presentaciones de Libro» | 200 |
| `seccion_podcast.svg` | Caja de «Podcast» | 200 |
| `seccion_glosarios.svg` | Caja de «Glosarios» | 200 |
| `seccion_bibliografias.svg` | Caja de «Bibliografías» | 200 |
| `tarjeta_sitio_web.svg` | Tarjeta «Web Grupo de investigación IIBI» | 200 |
| `tarjeta_medium.svg` | Tarjeta «Medium» | 200 |
| `tarjeta_presentacion.svg` | Tarjeta «FILUNI» | 200 |
| `tarjeta_spotify.svg` | Tarjeta de podcast en Spotify | 200 |
| `tarjeta_youtube.svg` | Tarjeta de videopodcast en YouTube | 200 |
| `tarjeta_glosario.svg` | Tarjeta «Glosario» | 200 |
| `tarjeta_zotero.svg` | Tarjeta «Grupo de Zotero» | 200 |
| `tarjeta_en_prensa.svg` | Tarjeta «Compilación comentada» (en prensa) | 200 |
| `tarjeta_video.svg` | Instalado pero **sin uso**: Ponencias usa el icono `bi-youtube` | 200 |

### 13.4 Estado final del servidor

| Carpeta en `/var/www/omeka/application/asset/vendor/` | Archivos | Estado |
| :--- | ---: | :--- |
| `papiit-hero/` | 13 | Instalada y verificada (18 de noviembre de 2026) |
| `pdfjs/` | 171 | Instalada y verificada (18 de noviembre de 2026) |
| `papiit-difusion/` | 15 | Instalada y verificada (19 de noviembre de 2026) |

No quedan copias temporales en la carpeta personal de `omekaadmin`. No se modificó ni se borró ningún archivo existente de Omeka S.

> **Si después de publicar no se ven los iconos:** recargar sin caché (**Ctrl + Shift + R**). Si sigue igual, comprobar que la URL `https://mediateca.iibi.cisan.unam.mx/application/asset/vendor/<carpeta>/<archivo>.svg` responda 200. Un 404 indica que falta el paso de `sudo cp` de la sección 13.2.

---

## 14. Iconos y colores de Publicaciones (mismo estilo que Difusión)

Se aplicó a `src/PAPIIT/coleccionesPAPIIT/publicaciones.html` el mismo lenguaje visual de la página de Difusión y Divulgación. Las decisiones se tomaron con el usuario.

**Colores (paleta de diseño), uno por isla:**

| Isla | Color |
| :--- | :--- |
| Libros | Dorado `#B08900` (el color de Publicaciones en el Home) |
| Capítulos de Libro | Vino `#91230D` |
| Artículos Académicos | Verde azulado `#00837B` |

**Iconos:**

| Uso | Icono | Origen |
| :--- | :--- | :--- |
| Caja de «Libros» | Libro abierto (blanco) | Diseño (`iconos extras`), recoloreado |
| Caja de «Capítulos de Libro» | Cuaderno con separador (blanco) | Diseño, recoloreado |
| Caja de «Artículos Académicos» | `bi-file-earmark-text` (blanco) | Bootstrap Icons: el diseño no tiene un icono de artículo |
| Portada «Libro» | Libro abierto (dorado) | Diseño, recoloreado |
| Portada «En dictamen» | Reloj de arena (dorado) | Diseño, recoloreado |
| Portada «Compilación» | `bi-tools` (dorado) | Bootstrap Icons |
| Portada «Capítulo» | Cuaderno con separador (vino) | Diseño, recoloreado |
| Portada «Artículo» | `bi-file-earmark-text` (verde azulado) | Bootstrap Icons |

Los 5 SVG nuevos (1–2 KB cada uno) están en `assets/vendor/papiit-publicaciones/`.

**Qué cambió en la página:**
1. **Cajas de isla.** Las 3 cajas de 250×120 px, con estilos en línea, ahora son `.papiit-section-badge` con el color de la isla y su icono en blanco.
2. **Títulos.** Cada `h2` lleva el filete lateral del color de su isla.
3. **Portadas de las 9 tarjetas horizontales:**
   - Fondo gris `#EDEDED`, icono a color y etiqueta en Antonio Bold.
   - El **lomo del libro** del color de la isla y una esquina triangular.
   - Borde lateral del color en escritorio, inferior en móvil.
   - El icono crece un poco al pasar el cursor por la tarjeta.
4. **Obras aún no publicadas** («En dictamen» y «En compilación»): misma portada con el icono tenue y un **sello diagonal «En proceso»** en el color de la isla. Antes se mostraban en gris apagado.
5. **Sin cambios:** los textos, los enlaces y los botones (RU UNAM, Leer PDF, EPUB, Ver DOI).

**Verificación:** capturas en Firefox a 1280 px y a 390 px.

**Pendiente en el servidor:** instalar `vendor/papiit-publicaciones/` (5 archivos) con el procedimiento de la sección 10.2.
