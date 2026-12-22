# Pendientes

Trabajo pendiente, ordenado por prioridad. **Al terminar una tarea, se borra de aquí** y se registra en [`CHANGELOG.md`](../CHANGELOG.md).

## 1. Publicar lo que ya está listo en el repositorio

El repositorio va por delante del sitio publicado. Hay que instalar los recursos **antes** de pegar el contenido que los usa ([`despliegue.md`](despliegue.md)).

**1.1 Recursos en el servidor**

| Archivo(s) | Destino en `vendor/` | Nota |
| :--- | :--- | :--- |
| `responsable_graciela_martinez_zalce_2026.jpg` | `papiit-fotos/` | No se pudo subir el 2026-11-26 (permiso de SSH denegado) |
| `icono_diploma_codigo{,_estatico}.svg` | `papiit-ui/` | Ya están en `~/papiit-ui/` del servidor (44 archivos, SHA-256 verificado); falta el `sudo cp` |
| `mapas_hacia_el_conocimiento_digital.pdf`, `voices_of_mexico_122.pdf` | `papiit-pdf/` (carpeta nueva) | El 2026-12-04 el servidor no respondía |
| `icono_proyectos_{activo,reposo}.svg` | `papiit-hero/` | Los usa la isla «Publicaciones relacionadas» |
| `hero_icono_proyectos_{activo,reposo}.svg` | `papiit-anim/` | Ídem |

**1.2 Contenido en Omeka** (después de 1.1)

* `style.css` (Posdoctorantes, botones «Escuchar en», reglas de «Proyectos anteriores» y «Publicaciones relacionadas»).
* `responsables.html` (cargos, Mercado-Celis, foto nueva).
* `participantes.html` (sin grados, Posdoctorantes, cambios de integrantes, Mercado-Celis primero, foto nueva).
* `publicaciones.html` (libros, *Mapas* publicado, «Publicaciones relacionadas»).
* `productosDeDifusionYDivulgacion.html` (5 episodios del podcast con «Escuchar en», bibliografía retirada).

**1.3 Limpieza del servidor**

* Borrar las carpetas temporales `~/papiit-anim`, `~/papiit-hero-reposo`, `~/papiit-ui` y `~/tamazola-ui` de `omekaadmin`, tras comprobar con `curl` que lo instalado responde.

## 2. Sección «Proyectos anteriores»

Esperando la aprobación de la página de prueba y el contenido del IN303820. Fases 4 a 7 en [`proyectos-anteriores.md`](proyectos-anteriores.md).

## 3. Preguntas abiertas al usuario

* En `responsables.html` la isla se titula «Investigadores», aunque las insignias dicen «Responsable / Responsable asociada». ¿Se cambia a «Responsables del proyecto»?
* ¿Se borran **del servidor** `vendor/papiit-difusion/`, `vendor/papiit-publicaciones/` y la foto antigua `papiit-fotos/responsable_graciela_martinez_zalce.jpg`? Ya no se usan ni están en el repositorio.
* Cuando Tamazola deje de usar Omeka: ¿se borran del servidor `vendor/tamazola-ui/` y `vendor/pdfjs/`?
* ¿Se quitan del CSS las reglas de los iconos sin uso `pp-ico-herramientas_verdeazul` y `pp-ico-reloj_vino`?

## 4. Mejoras técnicas opcionales

* Quitar los `style="…"` que quedan en los wrappers de las páginas y en una isla del Home (`style="scroll-margin-top: 100px;"`). El de `publicaciones.html` usa `var(--bg-soft-primary)`, que HTML Purifier borra; no se nota porque el fondo lo pone la sección 10 de `style.css`. Tras quitarlo, retirar `--bg-soft-primary` de la sección 1.
