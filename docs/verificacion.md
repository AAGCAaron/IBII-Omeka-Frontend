# Verificación

Todo cambio visual se comprueba **en el navegador** antes de darlo por terminado y antes de pegarlo en Omeka. Este documento reúne cómo hacerlo en local.

## Servidor local

```bash
python3 -m http.server 8000      # desde la raíz del repositorio
```

Abrir, por ejemplo, `http://localhost:8000/src/PAPIIT/papiit.html`. No abrir los archivos con doble clic (`file://`): Firefox bloquea las fuentes cargadas desde carpetas superiores.

En local la técnica *full-bleed* no tiene efecto (no existe el contenedor de Lively). Para ver la página como en Omeka hay que pegarla en el sitio.

## Lista de comprobación

- [ ] Escritorio (≥ 1440 px), tableta (~900 px) y celular (~420 px).
- [ ] Hover **y** foco con teclado (Tab) en tarjetas, iconos y botones.
- [ ] El Hero del Home cabe en 1920 × 1080.
- [ ] Sin barra de desplazamiento horizontal.
- [ ] Iconos estáticos en reposo; animados solo al aparecer y al tocar.
- [ ] Balance de `<div>` correcto en los HTML tocados (abajo).
- [ ] Sin `style="…"` nuevos, sin `<svg>`, etiquetas vacías con `&zwj;`.
- [ ] Enlaces con el dominio `https://mediateca.iibi.cisan.unam.mx`.

## Capturas automáticas (Firefox headless)

```bash
firefox --headless --no-remote --profile "$(mktemp -d)" \
  --window-size=1600,2400 --screenshot salida.png http://localhost:8000/src/PAPIIT/papiit.html
```

* **Animaciones de entrada:** al cargar, los elementos `.papiit-enter` aún están en opacidad 0. Para capturas, añadir en una **copia** de la página `<style>*{animation:none!important;transition:none!important}</style>`.
* **Comparar antes y después:** `magick compare -metric AE antes.png despues.png diff.png`. Los iconos animados dan unos pocos cientos de píxeles de ruido entre capturas idénticas.

## Interacción automatizada

Firefox con `--marionette` y un cliente Python mínimo.

* El puntero simulado **no genera `:hover`**: probar con `:focus-within`, enfocando el enlace de la tarjeta.
* `html` tiene `scroll-behavior: smooth`: desplazarse con `behavior: 'instant'` o los saltos se interrumpen.

## Balance de `<div>`

Después de cualquier transformación del HTML (sobre todo con scripts), comprobar que se abren y cierran los mismos `<div>`, contando también los que están partidos en dos líneas:

```bash
for f in src/PAPIIT/papiit.html src/PAPIIT/coleccionesPAPIIT/*.html src/PAPIIT/coleccionesPAPIIT/test/*.html; do
  printf '%s  %s/%s\n' "$f" "$(grep -oE '<div([ >]|$)' "$f" | wc -l)" "$(grep -o '</div>' "$f" | wc -l)"
done
```

Los scripts que reescriben archivos se protegen con `if __name__ == "__main__":`.

## Recursos en el servidor

```bash
curl -sI https://mediateca.iibi.cisan.unam.mx/application/asset/vendor/<carpeta>/<archivo> | head -1
```

Debe responder `HTTP/1.1 200`. Ver [`despliegue.md`](despliegue.md).
