# IBII-Omeka-Frontend

Frontend (HTML + CSS) de los sitios del **IIBI / CISAN – UNAM** publicados en **Omeka S v4.2.0** con el tema **Lively**:

| Sitio | URL pública | Código |
| :--- | :--- | :--- |
| PAPIIT IG300724 «Comunidades digitales emergentes de creación de conocimiento» | `https://mediateca.iibi.cisan.unam.mx/s/papiit/` | `src/PAPIIT/` |
| Museo Comunitario y Archivo de Bienes Comunales de San Juan Tamazola | `https://mediateca.iibi.cisan.unam.mx/s/museo-Tamazola/` | `src/MuseoTamazola/` |

> **¿Eres una IA o vas a desarrollar aquí?** Lee primero [`agents.md`](agents.md): reglas de diseño, restricciones de Omeka S (HTML Purifier, sin `<svg>`, sin JS de Bootstrap, ancho del tema Lively…) y el procedimiento de despliegue.

---

## Estructura del repositorio

```text
IBII-Omeka-Frontend/
├── README.md                     # Presentación del repositorio y guía rápida
├── agents.md                     # Contexto técnico para asistentes de IA (reglas, quirks de Omeka, despliegue)
├── .gitignore
│
├── src/                          # Código que se pega en Omeka S (HTML de páginas + CSS de cada sitio)
│   ├── PAPIIT/                   # Sitio /s/papiit/
│   │   ├── papiit.html           #   Home (Hero interactivo + hub de secciones)
│   │   ├── style.css             #   CSS del sitio PAPIIT (se pega en el CSS Editor)
│   │   └── coleccionesPAPIIT/    #   Subpáginas
│   │       ├── publicaciones.html
│   │       ├── productosDeDifusionYDivulgacion.html
│   │       ├── responsables.html
│   │       └── participantes.html
│   └── MuseoTamazola/            # Sitio /s/museo-Tamazola/
│       ├── museoTamazola.html    #   Home del museo
│       ├── style.css             #   CSS del sitio Tamazola
│       └── coleccionesTamazola/  #   Subpáginas y datos
│           ├── ArchivoBienesComunales.html   # Incluye el visor PDF (PDF.js en canvas)
│           ├── museoDigitalComunitario.html
│           └── Archivo_LinksPDFs.csv         # Metadatos y enlaces de los PDF del archivo
│
├── assets/                       # Recursos estáticos para desarrollo local
│   ├── vendor/                   #   ESPEJO de /application/asset/vendor/ del servidor
│   │   ├── bootstrap-5.3.8-dist/
│   │   ├── bootstrap-icons-1.13.1/
│   │   ├── pdfjs/                #   Instalado en el servidor (vendor/pdfjs/)
│   │   ├── papiit-hero/          #   Iconos, logos y fuentes PAPIIT 2026 (instalado en vendor/papiit-hero/)
│   │   ├── papiit-difusion/      #   Iconos de subsecciones de Difusión (instalado en vendor/papiit-difusion/)
│   │   ├── papiit-publicaciones/ #   Iconos de las islas de Publicaciones (instalado)
│   │   └── papiit-fotos/         #   Fotos optimizadas de los responsables (instalado)
│   └── img/                      #   Imágenes de referencia (fotos de responsables, capturas del Hero anterior)
│
├── design/                       # Insumos originales de diseño (NO se publican tal cual)
│   ├── papiit-2026/              #   PDF maestro, SVG de Illustrator, fuentes y plan de animación
│   └── iconos-extras/            #   Iconos y paleta de Difusión entregados por diseño (origen de papiit-difusion/)
│
├── docs/                         # Documentación
│   ├── papiit/
│   │   ├── actualizacion Iconos.md                       # Entregable: iconos, Hero 2026 y despliegue al servidor
│   │   ├── actualizacion_responsables_participantes.md  # Entregable: directorio de Participantes, Responsables y fotos
│   │   ├── correo_rediseno_papiit.md                     # Correo de avance del rediseño
│   │   └── Omeka_colecciones.md                          # FUENTE DE VERDAD de textos y enlaces oficiales
│   └── tamazola/
│       └── optimizaciones_visor_pdf.md  # Documentación técnica del visor PDF
│
└── tools/
    └── legacy/                   # Scripts de un solo uso ya aplicados (rutas d:/OMEKAS obsoletas)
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
1. **CSS:** copia el contenido completo de `src/<Sitio>/style.css` en el **CSS Editor** del sitio, desde el panel de administración de Omeka S.
2. **HTML:** en cada página, pega el archivo correspondiente **sin** el bloque marcado `BORRAR PARA PRODUCCIÓN` (`<!DOCTYPE>`, `<head>`, `<body>` y el `<script>` final).
3. **Recursos (SVG, fuentes, librerías):** se instalan en `/var/www/omeka/application/asset/vendor/<carpeta>/` por SSH. El procedimiento paso a paso está en la sección «Despliegue en el Servidor» de [`agents.md`](agents.md). Ya están instalados `papiit-hero/`, `pdfjs/`, `papiit-difusion/`, `papiit-publicaciones/` y `papiit-fotos/`.

### Reglas básicas (resumen)
- Todo el HTML va dentro de `<div class="container-fluid px-0 papiit-theme-wrapper">` (o `.tamazola-theme-wrapper`).
- Nada de estilos en línea repetitivos: los estilos van como clases en `style.css`.
- No usar `<svg>` en el HTML: las imágenes vectoriales se cargan como `background-image` desde el CSS.
- Las etiquetas vacías llevan `&zwj;` dentro, porque si no, HTML Purifier las borra.
- Los textos y enlaces oficiales salen de [`docs/papiit/Omeka_colecciones.md`](docs/papiit/Omeka_colecciones.md); no inventar contenido.
- Los enlaces absolutos usan el dominio `https://mediateca.iibi.cisan.unam.mx` y no la IP.

---

## Documentación
- [`docs/papiit/actualizacion Iconos.md`](docs/papiit/actualizacion%20Iconos.md): rediseño de iconos y Hero de PAPIIT (2026) y su despliegue en el servidor.
- [`docs/papiit/actualizacion_responsables_participantes.md`](docs/papiit/actualizacion_responsables_participantes.md): directorio de Participantes, página de Responsables y optimización de fotos.
- [`docs/tamazola/optimizaciones_visor_pdf.md`](docs/tamazola/optimizaciones_visor_pdf.md): visor PDF del Archivo de Bienes Comunales.
