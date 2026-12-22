# Separación del sitio de Tamazola · 11 de diciembre de 2026

> **Documento histórico (solo consulta).** Registro de una sesión de trabajo anterior a la reorganización de la documentación (2026-12-18). Las rutas, nombres de archivo y pendientes que menciona pueden haber cambiado: el estado actual está en [`docs/`](../README.md).

## Objetivo
Dejar este repositorio solo con el sitio PAPIIT y sacar el sitio del Museo Comunitario y Archivo de Bienes Comunales de San Juan Tamazola a un repositorio propio, que se publicará como sitio estático en un servidor de DigitalOcean.

## Decisiones del usuario
| Tema | Decisión |
| :--- | :--- |
| Plataforma del sitio nuevo | Sitio estático con **Vite**; librerías (Bootstrap, Bootstrap Icons, PDF.js) desde npm |
| Servidor | **Droplet de DigitalOcean con Nginx** y HTTPS (Let's Encrypt); despliegue con GitHub Actions por SSH/rsync |
| Historial | Se conserva con **`git filter-repo`** sobre un clon desechable |
| Borrado en este repo | **Después** de que el repo nuevo funcione en producción; es el último paso del procedimiento |

## Lo que se hizo en esta sesión
1. **Prompt de separación** `prompt_separar_tamazola.md` en la raíz, **ignorado por git** (`.gitignore`). Contiene, por fases:
   - reglas para el asistente (sin commits ni credenciales, `original/` de Spaces intocable);
   - inventario exacto de lo que se migra, incluidas las rutas antiguas del historial (`MuseoTamazola/`, `Tests/…Tamazola…`, `colecciones Tamazola/`);
   - el comando de `git filter-repo` y sus comprobaciones;
   - estructura del repo nuevo (`index.html` y páginas en carpetas, `src/styles`, `src/js`, `public/`, `tools/`, `docs/`, `deploy/nginx/`), `package.json`, `vite.config.js` multipágina y migración del visor PDF a `pdfjs-dist`;
   - lista para quitar los parches de Omeka (Purifier, `&zwj;`, *full-bleed*, doble ruta `url()`, enlaces `/s/museo-Tamazola/page/…`);
   - workflows `ci.yml` y `deploy.yml` (despliegue atómico en `releases/` + enlace `current`), secretos, Dependabot y protección de `main`;
   - preparación del Droplet (usuario `deploy`, cortafuegos, Nginx con caché y cabeceras de seguridad, certbot) y CORS de Spaces;
   - verificación, convivencia con la URL antigua de Omeka y limpieza final de este repo.
2. **`README.md`** reescrito solo para PAPIIT, con una nota de que Tamazola se migra y qué carpetas quedan aquí de forma temporal.
3. **`tools/optimizar_pdf_papiit.sh`**: PAPIIT usaba los parámetros del script de PDF de Tamazola para `papiit-pdf/`; ahora tiene su propia herramienta, solo local (sin Spaces). Probada con el libro «Mapas»: 2,3 → 1,8 MB, 128 páginas.
4. **`agents.md`** sin el contexto de Tamazola: la sección 6 queda como aviso (DigitalOcean es solo de Tamazola; no editar sus archivos aquí) y el contexto técnico anterior se puede consultar en el commit `6da3c39`.

## Lo que no se tocó
- Ningún archivo de Tamazola se borró ni se modificó (`src/MuseoTamazola/`, `assets/vendor/tamazola-ui/`, `assets/vendor/pdfjs/`, `docs/tamazola/`, `tools/*tamazola*`).
- Los documentos de sesiones anteriores de `docs/papiit/` que mencionan Tamazola se quedan como están.
- Nada se subió a servidores ni a GitHub.

## Pendiente
- Ejecutar `prompt_separar_tamazola.md` (antes, el usuario decide el nombre del repo, el dominio y la versión de `pdfjs-dist`).
- Al terminar la migración: borrar de aquí los archivos de Tamazola, quitar `tamazola-theme-wrapper` de `tools/limpieza_css/cssclean.py` y sacar del índice `tools/limpieza_css/__pycache__/`.
