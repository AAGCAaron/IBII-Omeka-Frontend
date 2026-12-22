# Instrucciones para asistentes de IA

Reglas para cualquier asistente de IA que trabaje en este repositorio. **El conocimiento técnico no está aquí, sino en [`docs/`](docs/README.md).** Antes de tocar nada, lee este archivo, [`docs/README.md`](docs/README.md), [`docs/omeka-s.md`](docs/omeka-s.md), el documento del tema en el que vas a trabajar y [`docs/decisiones.md`](docs/decisiones.md).

## 1. Proyecto en una línea

HTML, CSS y Vanilla JS del sitio PAPIIT IG300724 en Omeka S (tema Lively), que el usuario **pega a mano** en el panel; los recursos se instalan por SSH en `/application/asset/vendor/` del servidor de la Mediateca. Ver [`README.md`](README.md) y [`docs/arquitectura.md`](docs/arquitectura.md).

## 2. Cómo trabajar con el usuario

* Responder siempre en **español**.
* **Commits:** solo cuando el usuario los pida en ese momento, sin línea `Co-Authored-By`. Formato y ámbitos en [`CONTRIBUTING.md`](CONTRIBUTING.md#commits). Nunca hacer push ni crear ramas por iniciativa propia.
* **Diseño:** el Hero, los sub-héroes y los iconos de diseño no se rediseñan. Para cualquier decisión de diseño (colores, jerarquías, qué mostrar, animaciones), preguntar antes con 2–3 opciones y una recomendación.
* **Decisiones ya tomadas** ([`docs/decisiones.md`](docs/decisiones.md)): no volver a proponerlas.
* **Verificar** cada cambio visual en el navegador (capturas; ver [`docs/verificacion.md`](docs/verificacion.md)) y contar con honestidad lo que falle o no se haya probado.
* **No inventar contenido**: solo textos y enlaces que ya están en las páginas o que da el usuario.
* No redactar ni ofrecer correos salvo que se pidan. No mencionar en la documentación a personas del equipo de diseño.

## 3. Documentación

* Se documenta **por tema**: editar el documento de `docs/` que corresponda, añadir una entrada en «Sin publicar» de [`CHANGELOG.md`](CHANGELOG.md) y, si aplica, actualizar [`docs/decisiones.md`](docs/decisiones.md), [`docs/pendientes.md`](docs/pendientes.md) y el inventario de [`docs/despliegue.md`](docs/despliegue.md#inventario-del-servidor).
* **No crear documentos por sesión ni por cambio.** `docs/historia/` es de solo consulta. Convenciones en [`CONTRIBUTING.md`](CONTRIBUTING.md#documentación).

## 4. Reglas técnicas imprescindibles

Resumen; el detalle está en [`docs/omeka-s.md`](docs/omeka-s.md) y [`docs/rendimiento.md`](docs/rendimiento.md).

* Todo dentro de `.papiit-theme-wrapper`, y todo selector con ese prefijo.
* HTML Purifier: sin `<svg>`, sin `style="…"`, `&zwj;` en etiquetas vacías, `<div>` en lugar de `<header>`/`<footer>`, `.stretched-link` en lugar de bloques dentro de `<a>`.
* Sin anclas `#id`; sin JavaScript de Bootstrap.
* `url()` con doble ruta: servidor (`/application/asset/vendor/…`) + local (`../../assets/vendor/…`).
* Enlaces absolutos con `https://mediateca.iibi.cisan.unam.mx`.
* Iconos **estáticos por defecto**, animados solo con `.is-live`. Nada infinito, sin `filter` en iconos animados, sin `animation-timeline: view()`.
* Estilos nuevos en su sección de `style.css`, no al final.
* No editar a mano los SVG generados: cambiar el generador de `tools/` y regenerar.
* Tras transformar HTML con scripts, comprobar el balance de `<div>`.

## 5. Seguridad y límites

* **Credenciales:** nunca pedir, escribir, mostrar ni guardar contraseñas, llaves privadas ni tokens. No leer `~/.s3cfg` ni `~/.ssh/id_*`.
* **Servidor de Omeka (`132.248.159.9`, usuario `omekaadmin`, por llave):**
  * la IA solo sube a carpetas temporales de `~/` con `rsync`, compara SHA-256 y comprueba con `curl`;
  * el paso con `sudo` a `vendor/` lo ejecuta **el usuario**;
  * **no modificar ni borrar** archivos existentes de Omeka sin confirmación;
  * no tocar `vendor/tamazola-ui/` ni `vendor/pdfjs/`.
* **Nada de PAPIIT va a DigitalOcean** (Droplet ni Spaces): es la infraestructura de Tamazola.
* Tamazola vive en otro repositorio (`Frontend-Tamazola`): no se trabaja aquí.
