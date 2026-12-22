# Despliegue

Cómo llegan los cambios al sitio publicado. Hay dos caminos independientes: **contenido** (HTML y CSS, se pega en el panel de Omeka) y **recursos** (SVG, fuentes, fotos y PDF, se instalan por SSH en el servidor).

> **Orden obligatorio:** primero se instalan los recursos y se comprueba que respondan HTTP 200; después se pega el HTML o el CSS que los usa. Al revés, el sitio muestra iconos o fotos rotos.

## Servidor

| Dato | Valor |
| :--- | :--- |
| Dominio público | `https://mediateca.iibi.cisan.unam.mx` |
| Servidor | `132.248.159.9` (Ubuntu, Apache). La IP **solo** se usa para SSH |
| Usuario SSH | `omekaadmin`, **acceso por llave** |
| Instalación de Omeka S | `/var/www/omeka/` |
| Recursos | `/var/www/omeka/application/asset/vendor/` (dueño `www-data`; `sudo` pide contraseña) |

**Reglas:**

* No modificar ni borrar archivos existentes de Omeka sin confirmación del responsable.
* Nada de PAPIIT se sube a DigitalOcean (ni Spaces ni Droplet): esa infraestructura es del sitio de Tamazola.
* Nunca escribir contraseñas en comandos, scripts ni documentos.

## 1. Contenido (HTML y CSS)

```mermaid
flowchart LR
  A["Editar en src/PAPIIT/"] --> B["Revisar en local<br/>(python3 -m http.server)"]
  B --> C["Copiar el contenido<br/>sin «BORRAR PARA PRODUCCIÓN»"]
  C --> D["Panel de Omeka S"]
  D --> E["CSS Editor<br/>(style.css completo)"]
  D --> F["Bloque HTML de la página"]
  E & F --> G["Revisar el sitio público<br/>(Ctrl+Shift+R)"]
```

1. **CSS:** *Sitios → papiit → CSS Editor*. Sustituir todo el contenido por el de `src/PAPIIT/style.css`.
2. **HTML:** *Sitios → papiit → Páginas → <página> → bloque HTML*. Sustituir el contenido por el del archivo correspondiente **sin** los dos bloques «BORRAR PARA PRODUCCIÓN» (`<!DOCTYPE>`, `<head>`, `<body>` y el `<script>` de Bootstrap final). El `<script>` de rendimiento que está dentro del wrapper **sí** se pega.
3. **Revisión:** recargar sin caché (**Ctrl + Shift + R**) en escritorio y en celular. Comprobar iconos, fuentes, enlaces y que no aparezcan barras horizontales.

| Página en Omeka | Archivo |
| :--- | :--- |
| `/s/papiit/` | `src/PAPIIT/papiit.html` |
| `/s/papiit/page/publicaciones` | `src/PAPIIT/coleccionesPAPIIT/publicaciones.html` |
| `/s/papiit/page/ProductosDeDifusionYDivulgacion` | `src/PAPIIT/coleccionesPAPIIT/productosDeDifusionYDivulgacion.html` |
| `/s/papiit/page/responsables` | `src/PAPIIT/coleccionesPAPIIT/responsables.html` |
| `/s/papiit/page/participantes` | `src/PAPIIT/coleccionesPAPIIT/participantes.html` |

**Revertir:** volver a pegar la versión anterior del archivo desde git (`git show <commit>:src/PAPIIT/style.css`).

## 2. Recursos (`assets/vendor/papiit-*`)

`omekaadmin` no puede escribir en `vendor/` (pertenece a `www-data`), así que la instalación se hace en tres pasos: subida a una carpeta temporal, copia con `sudo` y comprobación.

```mermaid
sequenceDiagram
  participant L as Repositorio local
  participant H as ~/ de omekaadmin
  participant V as vendor/ (www-data)
  participant W as Sitio público
  L->>H: 1. rsync a carpeta temporal
  L->>H: comparar SHA-256 local y remoto
  H->>V: 2. sudo cp + chown www-data (lo ejecuta el responsable)
  L->>W: 3. curl → HTTP 200
  L->>H: borrar la carpeta temporal
```

**Paso 1 — Subida (desarrollo):**

```bash
rsync -a --chmod=D755,F644 assets/vendor/<carpeta>/ omekaadmin@132.248.159.9:<carpeta>/
# Comparar integridad
( cd assets/vendor/<carpeta> && sha256sum * ) | sort
ssh omekaadmin@132.248.159.9 'cd ~/<carpeta> && sha256sum *' | sort
```

Para reemplazar una carpeta que ya existe, añadir `--delete` al `rsync`.

**Paso 2 — Instalación (la persona con permisos de `sudo`):**

```bash
ssh -t omekaadmin@132.248.159.9 'V=/var/www/omeka/application/asset/vendor; sudo cp -r ~/<carpeta> $V/ && sudo chown -R www-data:www-data $V/<carpeta>'
```

Para reemplazar una carpeta completa, antes `sudo rm -rf $V/<carpeta>` (con confirmación).

**Paso 3 — Comprobación y limpieza:**

```bash
curl -sI https://mediateca.iibi.cisan.unam.mx/application/asset/vendor/<carpeta>/<archivo> | head -1   # HTTP/1.1 200
ssh omekaadmin@132.248.159.9 'rm -rf ~/<carpeta>'
```

Si después de publicar no se ve un recurso: recargar sin caché; si sigue igual, comprobar su URL con `curl`. Un **404** indica que falta el paso 2.

### Sustituir un archivo con caché

Los navegadores guardan en caché los recursos. Para **sustituir** una foto u otro archivo que ya se ve en el sitio, se usa un **nombre nuevo** (por ejemplo, sufijo `_2026`) y se actualiza la referencia en el HTML o CSS.

## Inventario del servidor

Estado conocido de `/var/www/omeka/application/asset/vendor/`:

| Carpeta | Contenido | Estado |
| :--- | :--- | :--- |
| `papiit-hero/` | Iconos de diseño del Hero, logos y fuentes TTF | Instalada (16 archivos). **Faltan** `icono_proyectos_{activo,reposo}.svg` |
| `papiit-anim/` | Iconos del Hero animados y fuentes WOFF2 | Instalada. **Faltan** `hero_icono_proyectos_{activo,reposo}.svg` |
| `papiit-ui/` | Iconos de islas y portadas | Instalada (42). **Faltan** los 2 del diploma (`icono_diploma_codigo*.svg`), ya subidos a `~/papiit-ui/` |
| `papiit-fotos/` | Fotos de los responsables | Instalada (3). **Falta** `responsable_graciela_martinez_zalce_2026.jpg` |
| `papiit-pdf/` | PDF propios | **Sin instalar** |
| `papiit-difusion/`, `papiit-publicaciones/` | Iconos antiguos de Difusión y Publicaciones | Instaladas, **sin uso**; ya no están en el repositorio |
| `tamazola-ui/`, `pdfjs/` | Recursos del sitio de Tamazola en Omeka | **No tocar** sin decisión del usuario |

Lo pendiente de instalar está en [`pendientes.md`](pendientes.md). **Al instalar o retirar algo, actualizar esta tabla.**

### PDF propios

Cuando una obra no tiene enlace al Repositorio UNAM, su PDF se sirve desde `vendor/papiit-pdf/`. Si pesa mucho, se prepara una copia web con `tools/optimizar_pdf_papiit.sh` ([`herramientas.md`](herramientas.md)) y el original se guarda en `design/pdf-originales/` (fuera de git).
