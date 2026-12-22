# Actualización PAPIIT · Libro «Mapas» publicado y rubro «Publicaciones relacionadas»

> **Documento histórico (solo consulta).** Registro de una sesión de trabajo anterior a la reorganización de la documentación (2026-12-18). Las rutas, nombres de archivo y pendientes que menciona pueden haber cambiado: el estado actual está en [`docs/`](../README.md).

**Fecha:** 4 de diciembre de 2026
**Página:** `src/PAPIIT/coleccionesPAPIIT/publicaciones.html` (+ reglas nuevas en `src/PAPIIT/style.css`)

## Solicitud
1. Cambiar a «publicado» el libro *Mapas hacia el conocimiento digital. Enfoques, soportes, metodologías y estudios para entender la lectura extendida. Una biblio-hemerografía comentada*, y agregar su PDF al sitio.
2. Agregar al final de Publicaciones el rubro «Publicaciones relacionadas», con la descripción enviada (proyecto PAPIIT IN303820) y el número especial de la revista *Voices of Mexico*, Issue 122, Spring 2024 (`https://www.cisan.unam.mx/voices/no122.php`), con su PDF.
3. Los PDF van al **servidor de Omeka** (no a DigitalOcean, que es solo para Tamazola).

---

## 1. Libro «Mapas hacia el conocimiento digital» → publicado
* **Datos tomados de la página legal del propio PDF:** coordinación editorial de Graciela Martínez-Zalce; UNAM, IIBI y CISAN; primera edición, septiembre de 2026; serie «Culturas digitales», 1; ISBN 978-607-647-172-2.
* **Tarjeta:** sin `.is-pending` ni cinta «En proceso»; portada con el libro dorado y la etiqueta «Libro», como los volúmenes 1 y 2.
  * Línea de datos: «Coordinación editorial: Graciela Martínez-Zalce • IIBI y CISAN, UNAM • 2026».
  * Descripción: se quitó «actualmente en prensa para su publicación editorial» y se añadió «Primer volumen de la serie “Culturas digitales”».
  * Botón **Leer PDF** (`btn-outline-danger`), que apunta a `vendor/papiit-pdf/mapas_hacia_el_conocimiento_digital.pdf`.
* **Orden de Libros:** al estar publicado, pasa al grupo de publicados, después del volumen 2 (orden por avance acordado). Queda: vol. 1 → vol. 2 → *Mapas* (publicado) → *Estados del arte* (en prensa) → *Estudios de caso* (en dictamen).
* **PDF:** 2,4 MB y 128 páginas; ya venía linealizado desde InDesign, así que **se sube tal cual** (no hacía falta optimizarlo).

## 2. Rubro «Publicaciones relacionadas»
* **Isla nueva al final de la página** (sección 1.4, después de Artículos), con el estilo de la sección «Proyectos anteriores», decisión del usuario:
  * cabecera en verde azulado (`.papiit-tone-proyectos`) con el icono del globo y los iconos culturales (`.papiit-ico-proyectos`);
  * título «Publicaciones relacionadas» y, como subtítulo, la descripción **exactamente como la enviaron**.
* **Tarjeta de la revista** (horizontal, como las de Artículos): portada verde azulado con el icono de artículo y la etiqueta «Revista».
  * Título: «Número especial de la revista *Voices of Mexico*, Issue 122».
  * Datos: «Voices of Mexico • Issue 122 • Spring 2024 • CISAN, UNAM».
  * Descripción: resumen en español del editorial «Our Voice» de la revista (decisión del usuario), sin datos inventados.
  * Botones: **Sitio del CISAN** (`btn-outline-primary`, enlace dado en la solicitud) y **Leer PDF** (`vendor/papiit-pdf/voices_of_mexico_122.pdf`).
* **PDF de la revista:** el original pesaba 12,5 MB (imágenes a 300 ppi). La copia web se hizo con los mismos parámetros que los PDF de Tamazola (150 ppi, JPEG 75, imágenes deduplicadas, linealizada): **5,2 MB**, con las mismas 80 páginas.
* **Aviso registrado:** el editorial de la revista menciona como financiamiento el PAPIIT IG300724 (el proyecto actual), mientras que la solicitud la presenta como resultado del IN303820. Por decisión del usuario, se usó el texto de la solicitud tal cual.

### CSS (solo reglas nuevas, ninguna modificada)
`.papiit-theme-wrapper .pp-head .papiit-ico-proyectos` (y su versión `.is-live`), en la sección de islas: dentro de una cabecera de isla, el icono del Hero se agranda al 135 % de su caja y lleva detrás un halo radial claro. Sin esto se veía pequeño y se fundía con la banda petróleo. Usa el mismo patrón de doble ruta y el animado solo con `.is-live`.

## 3. Archivos
| Archivo | Nota |
| :--- | :--- |
| `assets/vendor/papiit-pdf/mapas_hacia_el_conocimiento_digital.pdf` | **Nuevo**, espejo del servidor; es el PDF recibido, sin cambios |
| `assets/vendor/papiit-pdf/voices_of_mexico_122.pdf` | **Nuevo**, copia web optimizada |
| `design/pdf-originales/voices_of_mexico_122.pdf` | Original de 12,5 MB; fuera de git (`design/**/*.pdf` en `.gitignore`) |
| `src/PAPIIT/coleccionesPAPIIT/publicaciones.html` | Libro publicado y movido; isla nueva. Balance de `<div>` 150/150 |
| `src/PAPIIT/style.css` | 2 reglas nuevas |

**Verificado** en capturas (1600 px): tarjeta del libro, isla nueva y cabecera con el icono.

## 4. Pendiente: subida al servidor
El 4 de diciembre no se pudo subir: el servidor (`132.248.159.9` / `mediateca.iibi.cisan.unam.mx`) no respondía ni por SSH ni por HTTPS (tiempo de espera agotado), aunque internet sí funcionaba. El sitio del CISAN tampoco respondía. Hay que subir:
* `papiit-pdf/` (carpeta nueva, 2 PDF);
* `papiit-hero/icono_proyectos_{activo,reposo}.svg` y `papiit-anim/hero_icono_proyectos_{activo,reposo}.svg` (los usa la cabecera de la isla nueva).

Después de subirlos, pegar en Omeka el `style.css` y `publicaciones.html`. Comprobar con `curl` (HTTP 200) los 2 PDF y los 4 SVG, y que el enlace del CISAN abra.
