# Actualización de Responsables y Participantes — Sitio PAPIIT

> **Documento histórico (solo consulta).** Registro de una sesión de trabajo anterior a la reorganización de la documentación (2026-12-18). Las rutas, nombres de archivo y pendientes que menciona pueden haber cambiado: el estado actual está en [`docs/`](../README.md).

**Periodo de trabajo:** del 21 al 22 de noviembre de 2026
**Proyecto:** PAPIIT IG300724 «Comunidades digitales emergentes de creación de conocimiento» (UNAM / IIBI / CISAN)
**Páginas:** `src/PAPIIT/coleccionesPAPIIT/participantes.html` y `src/PAPIIT/coleccionesPAPIIT/responsables.html`
**Documento anterior:** [`actualizacion Iconos.md`](actualizacion%20Iconos.md), que cubre el rediseño de iconos, los Hero y las primeras instalaciones en el servidor (hasta la sección 14). **Ese documento ya no se actualiza: los cambios nuevos se registran aquí.**

### Resumen

| Tema | Qué se hizo | Estado |
| :--- | :--- | :--- |
| Participantes | 19 personas nuevas y directorio agrupado por cargo (sección 1) | Código listo |
| Fotos de responsables | Optimización de 10.5 MB a 54 KB (sección 2) | **Instaladas y verificadas en el servidor** |
| Responsables | Tarjetas de perfil con semblanza, sin caja de icono (sección 3) | Código listo |
| Iconos de Publicaciones | Instalación de `vendor/papiit-publicaciones/`, pendiente desde la sección 14 de `actualizacion Iconos.md` (sección 4) | **Instalados y verificados en el servidor** |

## 1. Rediseño del directorio de Participantes

Se agregaron **19 personas nuevas** a partir de la lista que dio el usuario y se reorganizó la página por **cargo o situación, de mayor a menor nivel**. En total hay **28 integrantes**. Las dos personas de la lista que ya eran responsables (Alejandro Mercado Celis y Graciela Martínez-Zalce) no se duplicaron.

| Nivel | Grupo | Integrantes | Presentación |
| :---: | :--- | :---: | :--- |
| 1 | Responsables del proyecto | 3 | Tarjetas destacadas con foto. Georgina Torres Vargas aparece marcada como *Responsable del grupo* |
| 2 | Investigadores (IIBI, CISAN y UAS) | 11 | Tarjeta con iniciales. Incluye a una investigadora posdoctorante |
| 3 | Profesores (Tec de Monterrey, FFyL y FCPyS) | 5 | Tarjeta con iniciales |
| 4 | Técnicos académicos | 1 | Tarjeta con iniciales |
| 5 | Estudiantes | 8 | Subgrupos «Posgrado» (4) y «Licenciatura» (4). Las graduadas llevan la nota «Graduada» |

**Decisiones tomadas con el usuario:**
- Son **tres responsables** (Torres Vargas, Martínez-Zalce y Mercado Celis), igual que en la página de Responsables.
- Oscar Andriel Sánchez Corona se corrigió a **«Estudiante de posgrado»**.
- Solo los **3 responsables llevan foto** (las mismas imágenes de la página de Responsables); los demás llevan sus iniciales.

**Otros criterios:**
- Cada grupo tiene un color de la paleta de diseño y un icono de Bootstrap en su caja (premio, lupa, pizarrón, engrane y birrete), con el mismo estilo de isla que Publicaciones y Difusión.
- El orden dentro de cada grupo es alfabético por primer apellido.
- No se inventaron títulos académicos: solo se conservan los que ya existían.
- Las siglas de la lista se escribieron completas (por ejemplo, «Facultad de Ciencias Políticas y Sociales, UNAM»).
- Se quitaron los estilos en línea de las tarjetas anteriores; todo usa clases de `style.css`.

**A confirmar con el usuario:** en la lista no aparece el cargo de Salvador Enrique Vazquez Moctezuma (FFyL), así que figura como «Académico» en el grupo de Profesores.

---

## 2. Optimización de las fotos de los responsables

**Problema:** en Participantes, la foto de Alejandro Mercado tardaba mucho en cargar. El archivo original era un **PNG de 10.5 MB y 2316×3088 px**, mientras que en la página se muestra en un círculo de solo 140 px.

**Solución:** las 3 fotos de los responsables se recortaron en cuadrado, centradas en el rostro, y se guardaron como JPG progresivo optimizado. Se les quitaron los metadatos y se usó calidad 82–85.

| Foto | Antes | Después | Reducción |
| :--- | :--- | :--- | :---: |
| Alejandro Mercado Celis | PNG 2316×3088, **10.5 MB** | JPG 480×480, **54 KB** | 99.5 % |
| Graciela Martínez-Zalce | JPG 990×556, 184 KB | JPG 480×480, 53 KB | 71 % |
| Georgina Araceli Torres Vargas | PNG 290×329, 189 KB | JPG 290×290, 23 KB | 88 % |

- **Tamaño:** 480 px es más de 3 veces el tamaño en pantalla (140 px), así que las fotos se siguen viendo nítidas en pantallas de alta resolución.
- **Recorte:** se revisó con una simulación del círculo final. En el caso de Graciela se desplazó el recorte hacia su rostro, que no está al centro de la foto original.
- **Ubicación:** `assets/vendor/papiit-fotos/`, que se instala en `/var/www/omeka/application/asset/vendor/papiit-fotos/`.
- **Uso:** `participantes.html` y `responsables.html` ahora apuntan a `https://mediateca.iibi.cisan.unam.mx/application/asset/vendor/papiit-fotos/...`.
- **Originales:** se conservan en `assets/img/responsables/`.

---

## 3. Rediseño de la página de Responsables

Se aplicó el mismo estilo de tarjeta de perfil que en los responsables de Participantes:

- **Foto:** circular, sobre la franja gris `#EDEDED` con la esquina triangular de color. Usa las fotos optimizadas de la sección 2.
- **Datos:** el nombre, la insignia (Coordinador / Investigadora) y la institución en el color de la sección.
- **Semblanza:** el texto que ya existía, separado por una línea fina.
- **Color:** vino `#91230D`, el de Responsables, en la tarjeta, la insignia y el filete del título.
- **Encabezado:** «Investigadores» centrado, con el texto de introducción original.
- **Sin caja de icono junto al título:** a diferencia de Publicaciones, Difusión y Participantes, aquí no se puso porque, según el usuario, no combinaba con esta página.
- **Limpieza:** se quitaron los estilos en línea anteriores (incluido el `var(--bg-soft-primary)` del contenedor, que el HTML Purifier borra).

No cambiaron los textos ni el orden de las personas.

---

## 4. Instalación en el servidor (22 de noviembre de 2026)

Se instalaron dos carpetas con el procedimiento habitual (sección 10.2 de `actualizacion Iconos.md`):
1. Subida a `~/`.
2. Verificación SHA-256.
3. `sudo cp` y `chown www-data`, ejecutados por el responsable.
4. Limpieza de las copias temporales.

### 4.1 `vendor/papiit-fotos/` (fotos de los responsables)

| Archivo | Respuesta | Tipo | Peso |
| :--- | :---: | :--- | ---: |
| `responsable_alejandro_mercado.jpg` | 200 | `image/jpeg` | 54 KB |
| `responsable_graciela_martinez_zalce.jpg` | 200 | `image/jpeg` | 53 KB |
| `responsable_georgina_torres.jpg` | 200 | `image/jpeg` | 23 KB |

- Los 3 archivos instalados son idénticos a los locales (SHA-256).
- Se borró la copia temporal `~/papiit-fotos`.

### 4.2 `vendor/papiit-publicaciones/` (iconos de Publicaciones)

Quedaba pendiente desde la sección 14 de `actualizacion Iconos.md`.

| Archivo | Respuesta | Tipo |
| :--- | :---: | :--- |
| `seccion_libros.svg` | 200 | `image/svg+xml` |
| `seccion_capitulos.svg` | 200 | `image/svg+xml` |
| `tarjeta_libro.svg` | 200 | `image/svg+xml` |
| `tarjeta_libro_dictamen.svg` | 200 | `image/svg+xml` |
| `tarjeta_capitulo.svg` | 200 | `image/svg+xml` |

- Los 5 archivos instalados son idénticos a los locales (SHA-256).
- Se borró la copia temporal `~/papiit-publicaciones`.

### 4.3 Estado del servidor al 22 de noviembre de 2026

| Carpeta en `/var/www/omeka/application/asset/vendor/` | Archivos | Contenido |
| :--- | ---: | :--- |
| `papiit-hero/` | 13 | Iconos del Hero, logos y fuentes |
| `pdfjs/` | 171 | Visor PDF |
| `papiit-difusion/` | 15 | Iconos de Difusión y Divulgación |
| `papiit-publicaciones/` | 5 | Iconos de Publicaciones |
| `papiit-fotos/` | 3 | Fotos de los responsables |

No quedan copias temporales en la carpeta personal de `omekaadmin`.

