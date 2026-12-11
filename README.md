# IBII-Omeka-Frontend · Sitio PAPIIT

Frontend (HTML + CSS) del sitio del proyecto **PAPIIT IG300724 «Comunidades digitales emergentes de creación de conocimiento»** (UNAM · IIBI · CISAN), publicado en **Omeka S v4.2.0** con el tema **Lively**.

| Sitio | URL pública | Código |
| :--- | :--- | :--- |
| PAPIIT IG300724 | `https://mediateca.iibi.cisan.unam.mx/s/papiit/` | `src/PAPIIT/` |

> **Museo Comunitario y Archivo de Bienes Comunales de San Juan Tamazola:** se está separando a **un repositorio propio** (sitio estático con Vite, desplegado en DigitalOcean). Mientras termina la migración, sus archivos siguen aquí (`src/MuseoTamazola/`, `assets/vendor/tamazola-ui/`, `assets/vendor/pdfjs/`, `docs/tamazola/` y sus scripts de `tools/`), pero **ya no se desarrollan en este repositorio** y se borrarán cuando el repo nuevo esté en producción.

> **¿Eres una IA o vas a desarrollar aquí?** Lee primero [`agents.md`](agents.md): reglas de diseño, restricciones de Omeka S (HTML Purifier, sin `<svg>`, sin JS de Bootstrap, ancho del tema Lively…) y el procedimiento de despliegue.

---

## Estructura del repositorio

```text
IBII-Omeka-Frontend/
├── README.md                     # Presentación del repositorio y guía rápida
├── agents.md                     # Contexto técnico para asistentes de IA (reglas, quirks de Omeka, despliegue)
├── .gitignore
│
├── src/PAPIIT/                   # Código que se pega en Omeka S (sitio /s/papiit/)
│   ├── papiit.html               #   Home (Hero interactivo + hub de secciones)
│   ├── style.css                 #   CSS del sitio (se pega en el CSS Editor)
│   └── coleccionesPAPIIT/        #   Subpáginas
│       ├── publicaciones.html
│       ├── productosDeDifusionYDivulgacion.html
│       ├── responsables.html
│       ├── participantes.html
│       └── test/proyectos-anteriores.html   # Sección nueva, en prueba
│
├── assets/
│   ├── vendor/                   # ESPEJO de /application/asset/vendor/ del servidor de Omeka
│   │   ├── bootstrap-5.3.8-dist/ · bootstrap-icons-1.13.1/
│   │   ├── papiit-hero/          #   Iconos de diseño del Hero, logos y fuentes TTF
│   │   ├── papiit-anim/          #   Iconos del Hero animados + fuentes WOFF2
│   │   ├── papiit-ui/            #   Iconos triángulo de islas y portadas (normal + _estatico)
│   │   ├── papiit-fotos/         #   Fotos optimizadas de los responsables
│   │   ├── papiit-pdf/           #   PDF propios servidos desde Omeka
│   │   └── papiit-difusion/ · papiit-publicaciones/   # Sin uso desde el rediseño de islas (respaldo)
│   └── img/                      # Imágenes de referencia
│
├── design/                       # Insumos originales de diseño (no se publican tal cual)
│   ├── papiit-2026/              #   PDF maestro (fuera de git, >100 MB), SVG de Illustrator, fuentes
│   ├── pdf-originales/           #   Originales de los PDF de papiit-pdf/ (fuera de git)
│   └── iconos-extras/            #   Iconos de Difusión entregados por diseño
│
├── docs/papiit/                  # Entregables de cada sesión de trabajo
│
└── tools/
    ├── generar_iconos_papiit.py            # Iconos de islas y portadas → papiit-ui/
    ├── generar_iconos_animados_papiit.py   # Iconos del Hero animados → papiit-anim/
    ├── generar_icono_proyectos_papiit.py   # Icono de «Proyectos anteriores» → papiit-hero/
    ├── optimizar_pdf_papiit.sh             # Copia web de los PDF propios → papiit-pdf/
    ├── limpieza_css/                       # Limpieza y formato de style.css
    └── legacy/                             # Scripts de un solo uso ya aplicados
```

---

## Cómo trabajar

### Ver las páginas en local
```bash
cd IBII-Omeka-Frontend
python3 -m http.server 8000
# Abrir, por ejemplo: http://localhost:8000/src/PAPIIT/papiit.html
```
Usa un servidor local y no abras los archivos con doble clic (`file://`): Firefox bloquea las fuentes cargadas desde carpetas superiores.

### Publicar cambios en Omeka S
1. **CSS:** copia el contenido completo de `src/PAPIIT/style.css` en el **CSS Editor** del sitio, desde el panel de administración de Omeka S.
2. **HTML:** en cada página, pega el archivo correspondiente **sin** el bloque marcado `BORRAR PARA PRODUCCIÓN` (`<!DOCTYPE>`, `<head>`, `<body>` y el `<script>` de Bootstrap final). El `<script>` de rendimiento que va dentro del contenido **sí** se pega.
3. **Recursos (SVG, fuentes, fotos, PDF):** se instalan en `/var/www/omeka/application/asset/vendor/<carpeta>/` por SSH. El procedimiento paso a paso está en la sección «Despliegue» de [`agents.md`](agents.md).

### Reglas básicas (resumen)
- Todo el HTML va dentro de `<div class="container-fluid px-0 papiit-theme-wrapper">`.
- Nada de estilos en línea repetitivos: los estilos van como clases en `style.css`.
- No usar `<svg>` en el HTML: las imágenes vectoriales se cargan como `background-image` desde el CSS.
- Las etiquetas vacías llevan `&zwj;` dentro, porque si no, HTML Purifier las borra.
- No inventar contenido: solo los textos y enlaces que ya están en las páginas o que entrega el equipo.
- Los enlaces absolutos usan el dominio `https://mediateca.iibi.cisan.unam.mx` y no la IP.
- Los SVG generados no se editan a mano: se cambia el generador de `tools/` y se regenera.

---

## Documentación
Cada sesión de trabajo tiene su propio entregable en [`docs/papiit/`](docs/papiit/); la lista completa y el estado actual están en la sección 10 de [`agents.md`](agents.md). Los más recientes:
- [`actualizacion_publicaciones_relacionadas.md`](docs/papiit/actualizacion_publicaciones_relacionadas.md): libro «Mapas» publicado, rubro «Publicaciones relacionadas» y PDF propios.
- [`actualizacion_proyectos_anteriores.md`](docs/papiit/actualizacion_proyectos_anteriores.md) y [`plan_seccion_proyectos_anteriores.md`](docs/papiit/plan_seccion_proyectos_anteriores.md): icono y página de prueba de la sección «Proyectos anteriores».
- [`actualizacion_cambios_26nov.md`](docs/papiit/actualizacion_cambios_26nov.md): cambios solicitados el 26 de noviembre de 2026.
