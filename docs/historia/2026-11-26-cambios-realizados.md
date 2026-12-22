# Actualización PAPIIT · Cambios solicitados del 26 de noviembre de 2026

> **Documento histórico (solo consulta).** Registro de una sesión de trabajo anterior a la reorganización de la documentación (2026-12-18). Las rutas, nombres de archivo y pendientes que menciona pueden haber cambiado: el estado actual está en [`docs/`](../README.md).

Atención de la solicitud `docs/papiit/cambiosSolicitados_26Nov.md`: lo que se pidió, lo que se hizo y lo que falta para publicarlo.

---

## 1. Nombre de Alejandro Mercado-Celis
**Pedido:** unificar los apellidos como «Alejandro Mercado-Celis» en Responsables y Participantes.

**Hecho:**
* `responsables.html`: «Dr. Alejandro Mercado» → **«Dr. Alejandro Mercado-Celis»** (nombre y `alt` de la foto).
* `participantes.html`: «Alejandro Mercado Celis» → **«Alejandro Mercado-Celis»** (nombre y `alt`).
* Por decisión del usuario el cambio se limita a esas dos páginas: en Publicaciones («Autor: Alejandro Mercado Celis») y en Difusión («Ponente: Alejandro Mercado Celis») se conserva como estaba.

## 2. Podcast en Apple Podcasts
**Pedido:** añadir el enlace de Apple Podcasts a cada episodio.

**Hecho:** en `productosDeDifusionYDivulgacion.html` los episodios 1 a 4 llevan ahora el botón **Apple Podcasts** (`btn-outline-apple-podcasts` + `bi-apple`, `position-relative z-2`), igual que el episodio 5, que ya lo tenía. El orden de botones es Spotify → Apple Podcasts → YouTube (este último solo en el episodio 2).

## 3. Tsanda Nieto Bernal
**Pedido:** pasarla a estudiantes de posgrado; es estudiante de maestría del Posgrado en Historia del Arte, UNAM.

**Hecho:** su tarjeta pasó del subgrupo «Licenciatura» a **«Posgrado»** (después de Beatriz Juárez Santamaría, por orden alfabético de apellido), con el cargo **«Estudiante de maestría»** y la institución **«Posgrado en Historia del Arte, UNAM»**. El contador del grupo sigue en 7 integrantes.

## 4. Fotografía de Graciela Martínez-Zalce
**Pedido:** sustituir su fotografía en Responsables y Participantes por la que se adjuntó.

**Hecho:**
* Original recibido: `assets/img/responsables/Graciela_Martinez_Zalce_Sanchez.jpeg` (924 × 1280, vertical).
* Versión web: `assets/vendor/papiit-fotos/responsable_graciela_martinez_zalce_2026.jpg`, recorte cuadrado de 680 × 680 desde x = 100, y = 0, con el mismo encuadre que las otras dos fotos: cabeza, hombros y parte del pecho. Está reducido a **480 × 480**, en JPEG progresivo con calidad 82 y sin metadatos: **64 KB**. El recorte deja fuera a la persona pixelada del borde derecho; su mano, en la esquina inferior izquierda, queda fuera del círculo con el que se muestra la foto.
* Se usó **un nombre nuevo** (`_2026`) para que ningún navegador siga mostrando la foto anterior guardada en caché. Las dos páginas ya apuntan al archivo nuevo. La foto anterior (`responsable_graciela_martinez_zalce.jpg`) queda sin uso, pero no se borró.

## 5. Publicaciones · Libros
**Pedido y hecho** (`publicaciones.html`):

| Punto | Obra | Cambio |
| :--- | :--- | :--- |
| 5.1 | *Cartografías del conocimiento digital. Estados del arte sobre comunidades virtuales como entornos de aprendizaje colaborativos* | De «En dictamen» a **«En prensa»**: etiqueta de portada, estatus, insignia y la primera frase de la descripción («Obra en prensa que mapea…») |
| 5.2 | «Libro sobre estudios de caso» | Título cambiado a ***Cartografías del conocimiento digital. Estudios de caso sobre comunidades virtuales como entornos de aprendizaje colaborativos***, estatus **«En dictamen académico»**. Su portada pasa del icono de herramientas («Compilación») al reloj dorado («En dictamen»), y la descripción empieza «Obra en proceso de dictamen que presentará…» |
| 5.3 | ***Mapas hacia el conocimiento digital. Enfoques, soportes, metodologías y estudios para entender la lectura extendida. Una biblio-hemerografía comentada*** | Tarjeta nueva, **«En prensa»**. Como descripción se reutilizó el texto de la bibliografía «Compilación comentada de textos», que se elimina en el punto 6 por tratarse de la misma obra (decisión del usuario) |

**Orden de los libros no publicados** (decisión del usuario, por avance): Estados del arte (en prensa) → Mapas hacia el conocimiento digital (en prensa) → Estudios de caso (en dictamen). Los tres llevan la cinta «En proceso» y el icono de reloj dorado.

## 6. Difusión · Bibliografías
**Pedido:** eliminar la segunda bibliografía, «Compilación comentada de textos (Comunidades digitales emergentes en creación de conocimiento)».

**Hecho:** se quitó la tarjeta. La isla queda con el Grupo de Zotero, centrado.

## 7. Rediseño de los botones del podcast
**Pedido (en la misma sesión):** los botones de YouTube, Spotify y Apple se veían saturados (tres contornos gruesos de colores vivos que además no cabían en una línea).

**Opción elegida por el usuario:** rótulo «Escuchar en» + botones compactos con nombre corto.

**Hecho:**
* HTML (`productosDeDifusionYDivulgacion.html`, 5 episodios): `div.pp-listen` > `span.pp-listen-label` («Escuchar en», con filete celeste) + `div.pp-listen-row` con un `a.btn.btn-sm.pp-listen-btn.pp-brand-{spotify|apple|youtube}` por plataforma (texto «Spotify», «Apple», «YouTube»; el nombre completo va en `title` y `aria-label`). Spotify conserva `.stretched-link`; Apple y YouTube, `position-relative z-2`.
* CSS (`style.css`, junto a los botones de islas): rejilla fija de 3 columnas iguales, así los botones miden lo mismo en todas las tarjetas y caben en una línea incluso en tableta. En reposo son sobrios: fondo blanco, borde celeste (`--pp-borde`), texto petróleo y solo el logo en el color de su marca. Al pasar el cursor o enfocar se rellenan con el color de la marca y el texto queda blanco. Colores (`--brand`): Spotify `#168D40` (verde de marca oscurecido para que el texto blanco tenga contraste AA), Apple `#872EC4`, YouTube `#D32F2F`.
* Se retiró la clase `btn-outline-apple-podcasts`, que ya no se usaba.
* Verificado en capturas a 1600, 900 y 420 px de ancho, y el estado activo forzado.

---

## Verificación
* Capturas de las cuatro páginas (Firefox headless, 1600 px de ancho) revisadas: libros, podcast, bibliografías, directorio de estudiantes y tarjetas de responsables con la foto nueva.
* Balance de `<div>` correcto en las cuatro páginas.
* Iconos que quedan sin uso en el HTML: `pp-ico-herramientas_verdeazul` y `pp-ico-reloj_vino`. Sus reglas de CSS se conservan (no afectan).

## Pendiente para publicar
1. **Instalar la foto en el servidor:** subir `responsable_graciela_martinez_zalce_2026.jpg` a `vendor/papiit-fotos/` (ver la sección 7 de `agents.md`) y comprobar que responda HTTP 200.
2. **Pegar en Omeka** los bloques HTML de `responsables.html`, `participantes.html`, `publicaciones.html` y `productosDeDifusionYDivulgacion.html` (sin el bloque «BORRAR PARA PRODUCCIÓN»). Pegar las páginas de Responsables y Participantes **después** de instalar la foto, o se verá rota.
