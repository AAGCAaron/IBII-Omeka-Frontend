# Manual de Mantenimiento: Limpieza y Depuración de Archivos PDF en Omeka

**Fecha de ejecución:** Noviembre 2026  
**Servidor:** Servidor Omeka (`catya-servidor-prod`)  
**Usuario del sistema:** `omekaadmin`  
**Ruta del proyecto Omeka:** `/var/www/omeka`  
**Directorio de archivos multimedia:** `/var/www/omeka/files`  

---

## 1. Objetivo del Mantenimiento

El objetivo de esta intervención fue liberar espacio en disco en el servidor de producción mediante la eliminación física masiva de todos los documentos en formato **PDF** dentro de la plataforma Omeka, conservando intactas las miniaturas e imágenes asociadas a los registros de la biblioteca digital.

---

## 2. Diagnóstico y Localización de la Ruta de Omeka

Al intentar ubicar la carpeta estándar `/var/www/html/omeka`, el sistema devolvió un error de ruta inexistente:

```bash
omekaadmin@omekaadmin:~$ find /var/www/html/omeka -type f -iname "*.pdf"
find: ‘/var/www/html/omeka’: No such file or directory
```

Mediante el rastreo de carpetas del sistema se identificó la ruta real de instalación de Omeka:

```bash
omekaadmin@omekaadmin:~$ sudo find / -type d -name "files" 2>/dev/null | grep omeka
/var/www/omeka/files
```

* **Ruta confirmada:** `/var/www/omeka/files`

---

## 3. Procedimiento de Borrado Masivo de Archivos PDF

Para proceder con la eliminación segura de los documentos PDF de todas las subcarpetas de Omeka (`original`, `fullsize`, `square_thumbnails`, etc.), se utilizó la herramienta `find` combinada con el parámetro `-delete`:

### 3.1 Comando de Búsqueda y Verificación Previa

```bash
sudo find /var/www/omeka/files -type f -iname "*.pdf"
```

### 3.2 Comando de Eliminación Ejecutado

```bash
sudo find /var/www/omeka/files -type f -iname "*.pdf" -delete
```

> **Nota:** El parámetro `-iname "*.pdf"` asegura la coincidencia insensible a mayúsculas o minúsculas (elimina tanto `.pdf` como `.PDF`).

---

## 4. Auditoría y Verificación Posterior

Tras concluir el borrado, se ejecutaron pruebas de verificación de integridad y recuento de archivos restantes en el directorio de Omeka:

### 4.1 Confirmación de Borrado de PDFs

```bash
omekaadmin@omekaadmin:~$ sudo find /var/www/omeka/files -type f -iname "*.pdf"
omekaadmin@omekaadmin:~$
```
* **Resultado:** 0 archivos `.pdf` encontrados (eliminación confirmada al 100%).

### 4.2 Verificación del Tamaño en Disco

```bash
omekaadmin@omekaadmin:~$ sudo du -sh /var/www/omeka/files
72M     /var/www/omeka/files
```
* **Resultado:** El peso total de la carpeta de almacenamiento se redujo a **72 MB**.

### 4.3 Desglose de Archivos Multimedia Restantes

Se realizó el conteo por extensiones de archivo supervivientes en `/var/www/omeka/files`:

```bash
omekaadmin@omekaadmin:~$ sudo find /var/www/omeka/files -type f | sed -n 's/..*\.//p' | sort | uniq -c
      2 gif
      1 html
    378 jpg
      7 png
```

#### Resumen del Almacenamiento Actual:

| Tipo de Archivo | Extensión | Cantidad | Función en Omeka |
| :--- | :--- | :--- | :--- |
| **Imágenes JPG** | `.jpg` | 378 | Miniaturas (*thumbnails*) y vistas previas |
| **Imágenes PNG** | `.png` | 7 | Elementos gráficos y logotipos |
| **Imágenes GIF** | `.gif` | 2 | Recursos gráficos interactivos |
| **Documentos HTML**| `.html` | 1 | Plantilla o índice de archivo |
| **TOTAL** | | **388 archivos** | **72 MB ocupados en disco** |

---

## 5. Impacto y Recomendaciones de Administración

1. **Liberación de Almacenamiento:** Se eliminó la totalidad del peso de los documentos pesados en formato PDF.
2. **Conservación de Vistas Previas:** Las 378 imágenes `.jpg` garantizan que las fichas del catálogo de Omeka mantengan su aspecto visual en el portal web.
3. **Referencias en Base de Datos:** Los registros bibliográficos existentes en Omeka conservarán la ficha descriptiva, pero el enlace directo de descarga del archivo PDF arrojará un error `404 Not Found` al haber sido borrados físicamente del servidor.