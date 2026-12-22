# Cómo contribuir

## Flujo de trabajo

```mermaid
flowchart LR
  A[Leer el documento del tema] --> B[Editar src/ o tools/]
  B --> C[Revisar en local]
  C --> D[Documentar]
  D --> E[Commit]
  E --> F[Instalar recursos y pegar en Omeka]
  F --> G[Fecha en el CHANGELOG]
```

1. Leer [`docs/omeka-s.md`](docs/omeka-s.md) y el documento del tema que se va a tocar (índice en [`docs/README.md`](docs/README.md)). Revisar [`docs/decisiones.md`](docs/decisiones.md) para no proponer algo ya descartado.
2. Hacer el cambio:
   * **HTML:** en la página de `src/PAPIIT/`, dentro del wrapper.
   * **CSS:** en la sección de `style.css` que corresponde (índice al inicio del archivo), con el prefijo `.papiit-theme-wrapper`.
   * **Iconos:** en el generador de `tools/`, y regenerar. Nunca editar a mano los SVG generados.
3. **Revisarlo en el navegador** con `python3 -m http.server 8000`, en escritorio y celular, con ratón y teclado. Lista completa en [`docs/verificacion.md`](docs/verificacion.md). Si es un cambio visual, que el responsable lo revise antes de documentarlo.
4. Actualizar la documentación (ver abajo).
5. Hacer el commit.
6. Publicar: primero los recursos por SSH y después el HTML/CSS en Omeka ([`docs/despliegue.md`](docs/despliegue.md)).
7. Cambiar «Sin publicar» por la fecha en el [`CHANGELOG.md`](CHANGELOG.md).

## Documentación

La documentación se organiza **por tema** y no por fecha:

| Qué cambió | Dónde se documenta |
| :--- | :--- |
| Cómo funciona algo | El documento de su tema en `docs/`. Se **edita** lo que ya está escrito; no se añade un documento nuevo |
| Qué cambió y cuándo | [`CHANGELOG.md`](CHANGELOG.md), en «Sin publicar» |
| Una decisión del usuario o del equipo | [`docs/decisiones.md`](docs/decisiones.md), con su fecha |
| Algo que queda por hacer | [`docs/pendientes.md`](docs/pendientes.md). Al terminarlo, se borra de ahí |
| Algo instalado o retirado del servidor | El inventario de [`docs/despliegue.md`](docs/despliegue.md#inventario-del-servidor) |

**No se crean documentos por sesión ni por cambio.** Solo se crea un documento nuevo en `docs/` si aparece un tema que no cabe en ninguno de los existentes, y entonces se añade al índice de [`docs/README.md`](docs/README.md). `docs/historia/` no se edita.

### Convenciones para los documentos

* **Nombres:** en minúsculas, sin acentos ni `ñ`, con palabras separadas por guiones (`rendimiento.md`, no `Documento_Final_v2.md`). En `docs/historia/`, con la fecha delante (`2026-12-04-publicaciones-relacionadas.md`).
* **Fechas** en formato `AAAA-MM-DD` en tablas y en el changelog.
* **Contenido:** en español, escrito para alguien que llega nuevo al proyecto, con rutas de archivo reales entre comillas invertidas. Se describe lo que **hay**; la historia va en el changelog o en `docs/historia/`.
* Diagramas en [Mermaid](https://mermaid.js.org/) (GitHub y VS Code los muestran).
* No se ponen contraseñas, llaves ni tokens, ni datos personales que no sean ya públicos en el sitio. No se menciona a personas del equipo de diseño.

## Commits

Se usa [Conventional Commits](https://www.conventionalcommits.org/es/v1.0.0/): `tipo(ámbito): descripción`, en español, en imperativo y sin punto final. Cada commit es un cambio con sentido propio. Los movimientos de archivos (`refactor`) van en un commit distinto de los cambios de contenido, para que git conserve los renombrados.

| Tipo | Para qué | Ejemplo |
| :--- | :--- | :--- |
| `feat` | Funcionalidad o contenido nuevo | `feat(publicaciones): añadir la isla «Publicaciones relacionadas»` |
| `fix` | Corrección de un error | `fix(estilos): recuperar el foco de las tarjetas del hub` |
| `style` | Solo el aspecto visual | `style(participantes): ajustar el espaciado de las tarjetas` |
| `refactor` | Reorganizar sin cambiar lo que se ve | `refactor(repo): mover los originales de fotos a design/` |
| `perf` | Rendimiento | `perf(iconos): animar solo al aparecer y al tocar` |
| `docs` | Documentación | `docs(despliegue): actualizar el inventario del servidor` |
| `chore` | Mantenimiento, herramientas, servidor | `chore(tools): quitar los iconos sin uso del generador` |
| `revert` | Deshacer un commit anterior | `revert: «style(hero): …»` |

**Ámbitos:** `inicio`, `publicaciones`, `difusion`, `responsables`, `participantes`, `proyectos`, `hero`, `estilos`, `iconos`, `fuentes`, `fotos`, `pdf`, `rendimiento`, `tools`, `servidor`, `docs`, `repo`.

La plantilla [`.gitmessage`](.gitmessage) recuerda los tipos al escribir `git commit` sin `-m`. Se activa una vez por clon:

```bash
git config commit.template .gitmessage
```

## Reglas que no se pueden saltar

* Las reglas de HTML Purifier y del tema Lively ([`docs/omeka-s.md`](docs/omeka-s.md)).
* Nada de PAPIIT se sube a DigitalOcean.
* No modificar ni borrar archivos existentes del servidor de Omeka sin confirmación del responsable.
* No se inventa contenido: los textos salen de las páginas o los da el equipo.
* No se editan a mano los archivos generados (`papiit-ui/`, `papiit-anim/`, `papiit-hero/icono_proyectos_*`).
* El Hero, los sub-héroes y los iconos de diseño no se rediseñan sin acuerdo del usuario.
