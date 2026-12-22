# IBII-Omeka-Frontend · Sitio PAPIIT

Frontend del sitio del proyecto **PAPIIT IG300724 «Comunidades digitales emergentes de creación de conocimiento»** (UNAM · IIBI · CISAN), publicado en la Mediateca del IIBI con Omeka S.

* **Publicado:** https://mediateca.iibi.cisan.unam.mx/s/papiit/
* **Tecnología:** HTML, CSS y Vanilla JS que se pegan en Omeka S v4.2.0 (tema Lively), con Bootstrap 5.3.8 y Bootstrap Icons 1.13. Sin proceso de compilación.
* **Recursos** (iconos, fuentes, fotos y PDF): se instalan en `/application/asset/vendor/` del servidor de Omeka.

| Página | URL | Archivo |
| :--- | :--- | :--- |
| Inicio | `/s/papiit/` | `src/PAPIIT/papiit.html` |
| Publicaciones | `/s/papiit/page/publicaciones` | `src/PAPIIT/coleccionesPAPIIT/publicaciones.html` |
| Difusión y divulgación | `/s/papiit/page/ProductosDeDifusionYDivulgacion` | `src/PAPIIT/coleccionesPAPIIT/productosDeDifusionYDivulgacion.html` |
| Responsables | `/s/papiit/page/responsables` | `src/PAPIIT/coleccionesPAPIIT/responsables.html` |
| Participantes | `/s/papiit/page/participantes` | `src/PAPIIT/coleccionesPAPIIT/participantes.html` |
| Proyectos anteriores *(en prueba)* | — | `src/PAPIIT/coleccionesPAPIIT/test/proyectos-anteriores.html` |

El CSS de todas las páginas es `src/PAPIIT/style.css`.

> El sitio del Museo y Archivo de San Juan Tamazola, que antes vivía aquí, está en su propio repositorio (`Frontend-Tamazola`) desde diciembre de 2026.

## Requisitos

* Un navegador y **Python 3** (para el servidor local).
* Solo para las herramientas de `tools/`: ImageMagick 7, Ghostscript 10 y poppler. Ver [`docs/herramientas.md`](docs/herramientas.md).

## Inicio rápido

```bash
python3 -m http.server 8000
# http://localhost:8000/src/PAPIIT/papiit.html
```

> No abras los `.html` con doble clic: con `file://` el navegador bloquea las fuentes.

**Publicar:** el CSS se pega en el **CSS Editor** del sitio y cada HTML en el bloque de su página, **sin** los bloques marcados «BORRAR PARA PRODUCCIÓN». Los recursos nuevos se instalan antes por SSH. Ver [`docs/despliegue.md`](docs/despliegue.md).

## Estructura

```text
src/PAPIIT/          HTML y CSS que se pegan en Omeka S
assets/vendor/       Espejo de los recursos del servidor (papiit-hero, papiit-anim, papiit-ui, papiit-fotos, papiit-pdf)
design/              Insumos originales de diseño (no se publican)
docs/                Documentación técnica por tema
tools/               Generadores de iconos, optimización de PDF y limpieza de CSS
```

Detalle en [`docs/arquitectura.md`](docs/arquitectura.md).

## Tareas frecuentes

| Quiero… | Ver |
| :--- | :--- |
| Cambiar un texto, un enlace o una tarjeta | El HTML de la página y [`docs/componentes.md`](docs/componentes.md). Después, pegarlo en Omeka |
| Saber por qué algo se ve bien en local y roto en Omeka | [`docs/omeka-s.md`](docs/omeka-s.md) (HTML Purifier, Lively, anclas) |
| Cambiar colores o tipografías | [`docs/diseno.md`](docs/diseno.md) |
| Cambiar o añadir un icono | [`docs/diseno.md`](docs/diseno.md#iconos) y [`docs/herramientas.md`](docs/herramientas.md): se generan con scripts, no se editan a mano |
| Añadir una foto o un PDF | [`docs/despliegue.md`](docs/despliegue.md) |
| Añadir una página | [`docs/arquitectura.md`](docs/arquitectura.md#cómo-añadir-una-página) |
| Instalar recursos en el servidor | [`docs/despliegue.md`](docs/despliegue.md#2-recursos-assetsvendorpapiit-) |
| Comprobar un cambio antes de publicarlo | [`docs/verificacion.md`](docs/verificacion.md) |
| Saber qué falta por hacer | [`docs/pendientes.md`](docs/pendientes.md) |

## Reglas básicas

* Todo el HTML va dentro de `<div class="container-fluid px-0 papiit-theme-wrapper">` y todo el CSS lleva ese prefijo.
* Sin `style="…"`, sin `<svg>` en el HTML y con `&zwj;` dentro de las etiquetas vacías (HTML Purifier).
* Enlaces absolutos con `https://mediateca.iibi.cisan.unam.mx`, nunca con la IP.
* No inventar contenido: solo textos y enlaces que ya están en las páginas o que entrega el equipo.
* Los iconos se pintan estáticos y solo se animan al aparecer y al tocarlos ([`docs/rendimiento.md`](docs/rendimiento.md)).

## Documentación

| | |
| :--- | :--- |
| [`docs/`](docs/README.md) | Documentación técnica por tema |
| [`CHANGELOG.md`](CHANGELOG.md) | Qué cambió y cuándo |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Flujo de trabajo, commits y cómo mantener la documentación |
| [`agents.md`](agents.md) | Reglas para asistentes de IA |

## Licencias

Las fuentes Roboto se distribuyen con la Apache License 2.0 (`assets/vendor/papiit-hero/LICENSE-Roboto.txt`). Bootstrap y Bootstrap Icons, con licencia MIT.
