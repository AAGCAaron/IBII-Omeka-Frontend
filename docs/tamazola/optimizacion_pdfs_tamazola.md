# OPTIMIZACIÓN DE LOS PDF DEL ARCHIVO DE BIENES COMUNALES (TAMAZOLA)
**Ubicación:** `src/MuseoTamazola/coleccionesTamazola/ArchivoBienesComunales.html` y DigitalOcean Spaces (`omeka-tamazola-media`)
**Proyecto:** Museo y Archivo Digital de San Juan Tamazola, Oaxaca / PAPIIT IG300724
**CMS destino:** Omeka S v4.2.0
**Fecha:** 22 de noviembre de 2026

---

## 1. Resumen
Aun con el visor optimizado (ver `optimizaciones_visor_pdf.md`), los documentos del archivo tardaban en abrirse porque **los PDF mismos eran muy pesados y no estaban preparados para la web**. Se generaron copias optimizadas de los 82 PDF en una carpeta nueva del almacenamiento (`web/`), sin tocar los escaneos maestros, y se ajustó el visor para usarlas.

| Indicador | Antes (`original/`) | Después (`web/`) |
| :--- | ---: | ---: |
| Peso total de los 82 PDF | 1 525 MB | **255 MB** (−83 %) |
| PDF más pesado | 196.4 MB | **34.8 MB** |
| PDF linealizados («Fast Web View») | 0 de 82 | **82 de 82** |
| Apertura de un documento de 6 páginas (medida en navegador) | 30.8 s | **4.6 s** |

---

## 2. Diagnóstico

### A. Escaneos a resolución de impresión
Los manuscritos son escaneos de Acrobat 9 a **300 ppi**: cada página es una imagen de unos 5 800 × 4 300 píxeles (25 megapíxeles, 2–3 MB por página). En pantalla el visor los muestra a 1 500–2 000 píxeles de ancho, así que más del 80 % de esos datos nunca se ve.

### B. Imagen repetida en cada página de las transcripciones
Las transcripciones (exportadas desde Word) incluyen la misma imagen de 1 240 × 1 240 px **copiada una vez por página**. Un documento de 35 páginas cargaba esa imagen 35 veces (9.8 MB en total).

### C. Ningún PDF estaba linealizado
En un PDF normal el índice (tabla *xref*) está al final y los datos de la página 1 pueden estar en cualquier parte. Aunque PDF.js pide el archivo por partes (peticiones *Range*), tenía que saltar por todo el archivo antes de poder mostrar la primera página. En un PDF **linealizado** la página 1 y su índice van al principio, así que se muestran con las primeras peticiones.

### D. Descarga completa en paralelo dentro del visor
El visor tenía `disableStream: false`. Con esa opción, PDF.js abre **además** una descarga del archivo completo, que competía por el ancho de banda con las partes necesarias para la página 1.

---

## 3. Solución aplicada

### 3.1 Copias optimizadas en `web/` (los originales no se tocan)
```
s3://omeka-tamazola-media/
├── original/   ← escaneos maestros de 300 ppi (los usa Omeka S). NO se modifican.
└── web/        ← copias optimizadas para el visor, con el MISMO nombre de archivo
```
Decisiones del usuario: **150 ppi** de resolución y **carpeta nueva `web/`**, para conservar intactos los maestros como respaldo archivístico.

Cada copia se generó con Ghostscript con estos parámetros:
* **Imágenes reducidas a 150 ppi** (interpolación bicúbica) y JPEG de calidad 75. En la comparación visual al doble del tamaño del visor, la diferencia con el original es prácticamente imperceptible.
* **Imágenes repetidas guardadas una sola vez** (`-dDetectDuplicateImages`). En las transcripciones esto da reducciones de más del 90 % (por ejemplo, de 9.8 MB a 0.5 MB).
* **Linealización** (`-dFastWebView`): la página 1 queda en los primeros cientos de KB del archivo.
* **Control de calidad:** el script comprueba que la copia tenga el mismo número de páginas y pese menos. Si no, sube el original sin cambios. En los 82 casos la copia optimizada fue válida.
* Las copias son públicas y llevan `Cache-Control: public, max-age=31536000`, así que el navegador no las vuelve a descargar en visitas posteriores.

### 3.2 Script reutilizable
`tools/optimizar_pdfs_tamazola.sh` automatiza todo el proceso:
1. Lee las URL de `Archivo_LinksPDFs.csv`.
2. Descarga cada PDF de `original/`.
3. Lo optimiza con Ghostscript.
4. Lo sube a `web/` con `s3cmd`.
5. Genera un informe CSV.

Es reanudable: si se interrumpe, al volver a ejecutarlo con el mismo directorio de trabajo omite los ya procesados.

```bash
tools/optimizar_pdfs_tamazola.sh /ruta/de/trabajo
```
Requisitos: `curl`, `gs` (Ghostscript 10 o superior), `pdfinfo` y `s3cmd` configurado con acceso al bucket. **Cuando se agregue un PDF nuevo** al archivo, hay que subirlo a `original/` y volver a ejecutar el script antes de enlazarlo en la página.

El informe de esta ejecución está en `docs/tamazola/informe_optimizacion_pdfs.csv`: tamaño antes y después, páginas, linealización y tiempo por archivo.

### 3.3 Cambios en el visor (`ArchivoBienesComunales.html`)
1. **Enlaces a `web/`:** los 244 atributos `data-pdf-url`, `data-pdf-orig` y `data-pdf-trans` apuntan ahora a `/web/`. Además, `normalizePdfUrl()` convierte cualquier enlace a `/original/` en `/web/`.
2. **Respaldo automático a `original/`:** si la copia de `web/` no existe o falla, el visor reintenta con el escaneo maestro. Spaces responde **403** (no 404) cuando un archivo no existe; este respaldo evita que la página muestre el error «El servidor respondió con código 403», como ocurrió mientras las copias todavía se estaban subiendo.
3. **Configuración de PDF.js:**
   ```javascript
   rangeChunkSize: 262144, // bloques de 256 KB (antes 64 KB): menos viajes de red por página
   disableAutoFetch: true, // solo se descargan las páginas que se muestran
   disableStream: true,    // sin descarga completa en paralelo (antes false)
   disableRange: false     // peticiones Range activadas
   ```
4. **Precarga de la página siguiente:** mientras se lee una página, el visor descarga en segundo plano los datos de la siguiente, para que «Siguiente» se muestre de inmediato.
5. **Lienzo limitado a densidad 2×:** en pantallas de densidad 3× el lienzo llegaba a unos 5 000 px de ancho y tardaba en pintarse; a 2× se ve nítido y se dibuja más rápido.

El CSV `Archivo_LinksPDFs.csv` **no se modificó**: sigue apuntando a `original/`, porque es el registro de los documentos maestros.

---

## 4. Resultados

### 4.1 Peso por tipo de documento (ejemplos reales del informe)
| Documento | Páginas | Original | Web | Reducción |
| :--- | ---: | ---: | ---: | ---: |
| `a2ed35d5…` (manuscrito más pesado) | 58 | 196.4 MB | 34.8 MB | 82 % |
| `aa854202…` (manuscrito 1567) | 35 | 94.2 MB | 16.2 MB | 83 % |
| `36d5823e…` (manuscrito mediano) | 6 | 17.6 MB | 3.1 MB | 82 % |
| `3e925937…` (transcripción) | 35 | 9.8 MB | 0.5 MB | 95 % |

### 4.2 Tiempo de apertura
Medido en Firefox controlado por Marionette, abriendo el mismo documento de 6 páginas desde la página del archivo, hasta que la página 1 aparece en pantalla:

| Fuente | Tiempo hasta ver la página 1 |
| :--- | ---: |
| `original/` (300 ppi, sin linealizar) | 30.8 s |
| `web/` (150 ppi, linealizado) | **4.6 s** |

Los tiempos se midieron desde la red del equipo de desarrollo mientras el lote seguía subiendo archivos, así que en condiciones normales deberían ser algo menores.

### 4.3 Verificación
* Las 82 copias responden **HTTP 206** a peticiones por rangos desde `https://omeka-tamazola-media.sfo3.digitaloceanspaces.com/web/`.
* Las 82 conservan el número de páginas del original.
* Las 82 están linealizadas.

---

## 5. Archivos intervenidos
1. `src/MuseoTamazola/coleccionesTamazola/ArchivoBienesComunales.html`: enlaces a `web/`, respaldo a `original/`, configuración de PDF.js, precarga de la página siguiente y límite de densidad del lienzo.
2. `tools/optimizar_pdfs_tamazola.sh`: script de optimización y subida (nuevo).
3. `docs/tamazola/informe_optimizacion_pdfs.csv`: informe de la ejecución (nuevo).
4. DigitalOcean Spaces: carpeta nueva `web/` con 82 PDF (255 MB). `original/` sin cambios.

## 6. Despliegue
1. Copias en `web/`: **ya subidas y verificadas**.
2. Pegar en el bloque HTML de la página del archivo en Omeka S el `ArchivoBienesComunales.html` actualizado, sin el bloque `BORRAR PARA PRODUCCIÓN`.

## 7. Posibles mejoras futuras
* **CDN de DigitalOcean:** activar el CDN del bucket en el panel de Spaces (`omeka-tamazola-media.sfo3.cdn.digitaloceanspaces.com`) acercaría los archivos a los usuarios en México. Sería solo cambiar el dominio de los enlaces de `web/`.
* **Zoom paleográfico de alta resolución:** si se necesita estudiar el trazo con mucho aumento, se podría añadir un botón «Ver en alta resolución» que abra el maestro de `original/` dentro del mismo visor.
