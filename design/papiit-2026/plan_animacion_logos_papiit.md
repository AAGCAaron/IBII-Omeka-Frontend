# PLAN TÉCNICO Y ESPECIFICACIÓN: VECTORIZACIÓN, LOGOS Y ANIMACIÓN HERO (PAPIIT)

**Ubicación de insumos:** `/home/agc_aaron/Omeka_IBII/IBII-Omeka-Frontend/Iconos/diseño_multitec/diseño_multitec/`  
**Documento maestro analizado:** `Final_el completo.pdf` (5 páginas / mesas de trabajo en Adobe Illustrator)  
**Proyecto:** PAPIIT IG300724 "Comunidades digitales emergentes de creación de conocimiento" (UNAM / IIBI / CISAN)  
**Destino de maquetación:** Portal Home PAPIIT en Omeka S v4.2.0  
**Fecha de elaboración:** Noviembre 2026  

---

## 1. Resumen Ejecutivo del Documento Maestro (`Final_el completo.pdf`)

El archivo `Final_el completo.pdf` no es un documento estático común, sino un **storyboard interactivo de 5 estados (mesas de trabajo de 1984.25 x 1417.32 pt)** exportado desde Adobe Illustrator 25.4. Define el comportamiento visual del **Hero Banner Principal** del proyecto PAPIIT.

Cada una de las 5 páginas representa una etapa clave de navegación o animación entre el bloque superior descriptivo y las 4 columnas de navegación inferior:

| Página en PDF | Rol / Estado de Interacción | Elemento Destacado | Comportamiento Visual |
| :---: | :--- | :--- | :--- |
| **Página 1** | **Estado Neutral / Reposo (Overview)** | Visión general del Hero | Cabezal institucional + Caja de descripción central + 4 tarjetas inferiores en reposo. |
| **Página 2** | **Estado Activo 1: Publicaciones** | Tarjeta 1 (Columna Izquierda) | Se activa el color dorado/ámbar (`#B08900`), se despliega la pestaña indicadora hacia la tarjeta y se ilumina el icono del libro abierto. |
| **Página 3** | **Estado Activo 2: Difusión y Divulgación** | Tarjeta 2 (Columna 2) | Se activa el color cian/turquesa (`#00546C`), se traslada la pestaña hacia el megáfono con ondas/nodos interactivos. |
| **Página 4** | **Estado Activo 3: Responsables del Proyecto** | Tarjeta 3 (Columna 3) | Se activa el color vino/borgoña (`#91230D`), se conecta la pestaña con el icono de los coordinadores institucionales. |
| **Página 5** | **Estado Activo 4: Participantes del Proyecto** | Tarjeta 4 (Columna Derecha) | Se activa el color terracota/naranja (`#D3530F`), se conecta la pestaña con el icono de la red comunitaria de colaboradores. |

---

## 2. Auditoría Detallada de los Archivos SVG en el Directorio

Tras analizar el contenido de los archivos vectoriales presentes en la carpeta `diseño_multitec`, se clasifican según su función en la interfaz:

```
Iconos/diseño_multitec/diseño_multitec/
├── 1. CABEZALES Y MARCO INSTITUCIONAL
│   ├── cinta_cabezalazul.svg              (Banderola superior azul oscuro con cortes y sombras)
│   ├── cabezal_antoniofont.svg            (Texto en curvas con fuente Antonio Bold)
│   ├── logos_institucionales.svg          (Escudos vectoriales UNAM / dependencias en dorado #B38F26)
│   └── proyecto_papiit.svg                (Logo PAPIIT IG300724 en naranja y vino)
│
├── 2. CONTENEDORES Y CONECTORES DE NAVEGACIÓN
│   ├── cuadro_texto_azul_Mesa de trabajo 1.svg  (Caja central celeste #84C2CC con texto SIEMPRE en azul petróleo #013E4C)
│   ├── cuadros_de_texto_Mesa de trabajo 1.svg   (Pestaña / apuntador triangular en azul petróleo #013E4C)
│   └── cuadros_de_texto_Mesa de trabajo 1 copia.svg (Pestaña de prueba en gris #706F6F - DESCARTADA para producción)
│
├── 3. FONDOS ATMOSFÉRICOS
│   ├── fondo_degradado3_formatos_Mesa de trabajo 1.svg (Lienzo panorámico con malla de gradientes 1984x1417)
│   └── fondo_degradado3_formatos-03.svg  (Variante de gradiente cuadrada 1135x1137)
│
└── 4. ICONOS DE SECCIÓN (ESTADO SELECCIONADO)
    ├── publicaciones_icono_front_iconoseleccionado_Mesa de trabajo 1.svg (Libro abierto en dorado #B08900)
    ├── dif_div_icono_front_iconoseleccionado.svg          (Megáfono / red en cian #00546C / #00A6C2)
    ├── responsables_icono_front_iconoseleccionado.svg     (Perfiles directivos en vino #91230D / #BC2E18)
    └── participantes_icono_front_iconoseleccionado.svg    (Red humana de nodos en terracota #D3530F / #EF7A4E)
```

### Características Técnicas de los SVG Encontrados:
1. **Tipografías incrustadas y curvas:** El título institucional fue trazado con la tipografía **Antonio Bold** (`antonio.bold.ttf`), mientras que el bloque de texto descriptivo se basa en **Roboto** (`Roboto-Regular.ttf`, `Roboto-Medium.ttf`).
2. **Paleta Cromática Rigurosa:**
   - **Azul Petróleo / Base Institucional:** `#013E4C`
   - **Celeste Fondo de Texto:** `#84C2CC`
   - **Dorado / Publicaciones:** `#B08900`, `#F9BA0D`, `#725915`
   - **Cian / Difusión:** `#00546C`, `#00A6C2`, `#00242C`
   - **Vino / Responsables:** `#91230D`, `#BC2E18`, `#5B150B`
   - **Terracota / Participantes:** `#D3530F`, `#EF7A4E`, `#9A3915`
   - **Dorado Escudos:** `#B38F26`

---

## 3. Arquitectura del Componente: Cómo Trasladar el Diseño a Código

Para cumplir con las **reglas estrictas de Omeka S y `agents.md`** (prohibición de estilos inline repetitivos, sanitización de etiquetas `<svg>` directas por *HTML Purifier*, y compatibilidad responsive), la implementación debe estructurarse en 4 capas:

### Capa 1: Estructura HTML Semántica (Inyección limpia sin tags `<html>` ni `<body>`)
- Un contenedor principal `<div class="papiit-hero-interactive">` con `position: relative`.
- **Zona Superior (Header):** Cintillo con logos laterales y el título central `<h1>` tipografiado con CSS webfont (*Antonio Bold*).
- **Zona Media (Text Block):** Caja contenedora central con esquinas estilizadas mediante CSS semántico y el texto institucional.
- **Zona Conectora (Interactive Pointers):** Un elemento indicador dinámico (`.papiit-tab-indicator`) que se traslada horizontalmente (`transform: translateX(...)`) posicionándose sobre la tarjeta que se encuentre activa.
- **Zona Inferior (Nav Cards Grid):** Cuadrícula simétrica de 4 tarjetas (`col-12 col-md-6 col-lg-3`), cada una vinculada a su subpágina correspondiente.

### Capa 2: Manejo de Vectores y SVGs (Regla Omeka S)
Debido a que el *HTML Purifier* de Omeka S puede mutilar etiquetas `<svg>` en línea:
- Los iconos y logos deben exportarse/cargarse como archivos `.svg` limpios alojados localmente en `/application/asset/vendor/papiit-icons/` (o vía `<img>` semánticos con `alt` descriptivo y clases responsive).
- Las texturas de fondo y ribbons se aplican mediante clases CSS en `style.css` usando `background-image: url(...)`.

### Capa 3: Sistema de Animación y Transición (CSS Transitions + Keyframes)
- **Transición de la Pestaña Apuntadora:**
  Al cambiar de tarjeta activa, el triángulo conector realiza un deslizamiento suave con curva de aceleración física:
  ```css
  .papiit-tab-indicator {
    transition: transform 0.4s cubic-bezier(0.25, 1, 0.5, 1), background-color 0.3s ease;
  }
  ```
- **Micro-animaciones de las Tarjetas:**
  - En reposo: elevación normal (`transform: translateY(0)`), icono en tono monocromático o suave.
  - Al interactuar (`:hover` o `.is-active`): elevación sutil (`transform: translateY(-6px)`), iluminación del borde superior temático y transición cromática del icono.

### Capa 4: Controlador JavaScript Autónomo (Vanilla JS)
- Sin dependencias de jQuery ni librerías pesadas.
- Soporte táctil en dispositivos móviles (swipes o toques) y soporte de accesibilidad por teclado (`focus`, `tabindex`).
- Modo híbrido: rotación automática opcional (autoplay con pausa al poner el cursor encima) o interacción 100% manual por hover/clic.

---

## 4. Decisiones Técnicas Confirmadas (Definición de Requerimientos)

Tras la revisión interactiva, se han formalizado las siguientes directivas de desarrollo:

### 1. Tipo de Animación y Modo de Interacción: **Interactiva por Cursor / Hover (Desktop) y Touch (Mobile)**
* **Estado en Reposo (Default):** Se presenta la **Página 1** del diseño maestro (Hero con visión general y las 4 tarjetas en estado pasivo).
* **Interacción Dinámica:** Al pasar el cursor del mouse (o tocar en pantallas táctiles) sobre cualquiera de las 4 tarjetas, el indicador apuntador superior realiza una transición fluida deslizándose hacia la tarjeta activa (`transform: translateX(...)`), mientras la tarjeta se ilumina con su color y el icono pasa a su estado activo (correspondiente a las **Páginas 2, 3, 4 y 5** del PDF maestro).
* Al retirar el cursor, regresa suavemente al estado de reposo institucional.

### 2. Enrutamiento y Navegación: **Navegación Directa a Subpáginas Oficiales de Omeka S**
Al hacer clic sobre cada tarjeta, el usuario es redirigido directamente a su subpágina correspondiente en Omeka S:
* **Publicaciones:** `/s/papiit/page/publicaciones`
* **Difusión y Divulgación:** `/s/papiit/page/ProductosDeDifusionYDivulgacion`
* **Responsables del Proyecto:** `/s/papiit/page/responsables`
* **Participantes del Proyecto:** `/s/papiit/page/participantes`

### 3. Alojamiento de Fuentes y Vectores: **100% Local en Servidor Omeka S (Sin CDNs)**
* Siguiendo el estándar de estabilidad implementado para PDF.js, los recursos vectoriales optimizados y la fuente **Antonio Bold** (`antonio.bold.ttf`) se instalarán localmente en el servidor bajo:
  `/application/asset/vendor/papiit-hero/`
* Esto asegura funcionamiento autónomo, velocidad de carga instantánea y cero riesgo de rotura por fallos de red externa.

### 4. Adaptabilidad Móvil (Responsive): **Cuadrícula Adaptativa 2x2**
* En pantallas panorámicas de escritorio (Desktop / Laptop): Cuadrícula simétrica horizontal de **4 columnas alineadas** (como en el PDF maestro).
* En tabletas y pantallas móviles estrechas: Las tarjetas se reorganizan simétricamente en una **cuadrícula de 2 filas por 2 columnas (2x2)**, ajustando dinámicamente el indicador superior para mantener la elegancia y coherencia en teléfonos inteligentes.

### 5. Regla Estricta del Texto Central: **Cero Texto en Gris (#013E4C Permanente)**
* **Texto Invariable y Nítido:** El texto descriptivo del cuadro central (`cuadro_texto_azul_Mesa de trabajo 1.svg`) permanece **100% estático, nítido y legible** en su color oficial institucional **azul petróleo (`#013E4C`)** sobre el fondo celeste (`#84C2CC`).
* **Prohibición Total de Gris:** Queda estrictamente prohibido que el texto cambie a gris (`#706F6F`, `#6c757d` o cualquier tono apagado) o que sufra alteraciones cromáticas durante las interacciones. (El archivo `cuadros_de_texto_Mesa de trabajo 1 copia.svg` que contenía gris se descarta formalmente).
* **Alcance Exclusivo de la Animación:** La animación dinámica y los cambios de color aplican **únicamente a los iconos, los bordes de las tarjetas inferiores y el desplazamiento de la pestaña apuntadora**, dejando el bloque de texto institucional intacto y con máximo contraste en todo momento.

---

## 5. Hoja de Ruta de Implementación (Próximos Pasos de Código)

1. **Optimización y Compresión de SVGs:** Limpiar los vectores de Illustrator para reducir drásticamente el peso de `cinta_cabezalazul.svg` y `cabezal_antoniofont.svg` (de 4–6 MB a < 50 KB cada uno mediante vectorización limpia).
2. **Registro de Estilos y `@font-face` en `src/PAPIIT/style.css`:** Declarar las reglas semánticas bajo `.papiit-theme-wrapper`, las transiciones de la pestaña apuntadora y los colores temáticos oficiales.
3. **Maquetación del Hero en `src/PAPIIT/papiit.html`:** Sustituir el GIF anterior por el nuevo Hero interactivo vectorial nativo con semántica Bootstrap 5.
4. **Controlador JavaScript Autónomo (Vanilla JS):** Lógica ultraligera (~40 líneas) para gestionar los eventos de `mouseenter`, `mouseleave`, `focus` y soporte táctil.

