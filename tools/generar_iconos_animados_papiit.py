#!/usr/bin/env python3
"""
Genera versiones ANIMADAS de los iconos de diseño de PAPIIT, sin redibujarlos.

Lee los SVG originales (que se conservan como versión estática) de
  assets/vendor/papiit-hero/        iconos de sección (activo y reposo)
  assets/vendor/papiit-difusion/    cajas y portadas de Difusión
  assets/vendor/papiit-publicaciones/ cajas y portadas de Publicaciones
y escribe en assets/vendor/papiit-anim/ copias con la animación DENTRO del SVG
(<style> con @keyframes): funciona como background-image, sin JavaScript, y
respeta prefers-reduced-motion.

Iconos del Hero: se envuelven grupos concretos del arte de Illustrator
(libro, globo, nodos, engrane, personas en órbita). Para girar alrededor de un
centro común se añade al envoltorio un círculo invisible centrado: con
transform-box: fill-box el centro de giro es el de ese círculo.
Iconos simples (Difusión/Publicaciones): se envuelve todo el dibujo con un
movimiento propio de cada icono (girar, latir, balancearse...).

Uso: python3 tools/generar_iconos_animados_papiit.py [--solo proyectos]
"""
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "assets/vendor"
OUT = ROOT / "papiit-anim"

# ---------------------------------------------------------------- animaciones
KEYFRAMES = """
.pa{transform-box:fill-box;transform-origin:center}
.pa-float{animation:pa-float 4.5s ease-in-out infinite}
@keyframes pa-float{0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-3%) rotate(-3deg)}}
.pa-bob{animation:pa-bob 3.6s ease-in-out infinite}
@keyframes pa-bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-4%)}}
.pa-pulse{animation:pa-pulse 2.8s ease-in-out infinite}
@keyframes pa-pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.1)}}
.pa-breathe{animation:pa-breathe 3.2s ease-in-out infinite}
@keyframes pa-breathe{0%,100%{transform:scale(1)}50%{transform:scale(1.07)}}
.pa-blink{animation:pa-blink 2.4s ease-in-out infinite}
.pa-d1{animation-delay:.4s}.pa-d2{animation-delay:.8s}
@keyframes pa-blink{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.35;transform:scale(1.6)}}
.pa-spin{animation:pa-spin 22s linear infinite}
.pa-spin-slow{animation:pa-spin 40s linear infinite}
.pa-spin-rev{animation:pa-spin 30s linear infinite reverse}
@keyframes pa-spin{to{transform:rotate(360deg)}}
.pa-flip{animation:pa-flip 3.6s cubic-bezier(.6,0,.4,1) infinite}
@keyframes pa-flip{0%,55%{transform:rotate(0)}75%,100%{transform:rotate(180deg)}}
.pa-globe{animation:pa-globe 4s ease-in-out infinite}
@keyframes pa-globe{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.82)}}
.pa-beat{animation:pa-beat 2.2s ease-in-out infinite}
@keyframes pa-beat{0%,40%,100%{transform:scale(1)}20%{transform:scale(1.12)}30%{transform:scale(.97)}}
.pa-swing{animation:pa-swing 3.4s ease-in-out infinite;transform-origin:50% 0}
@keyframes pa-swing{0%,100%{transform:rotate(0)}25%{transform:rotate(4deg)}75%{transform:rotate(-4deg)}}
.pa-tilt{animation:pa-tilt 4s ease-in-out infinite}
@keyframes pa-tilt{0%,100%{transform:rotate(0)}50%{transform:rotate(-6deg) translateY(-2%)}}
.pa-bounce{animation:pa-bounce 2.6s cubic-bezier(.3,0,.3,1) infinite}
@keyframes pa-bounce{0%,60%,100%{transform:translateY(0)}30%{transform:translateY(-8%)}45%{transform:translateY(0) scaleY(.94)}}
@media (prefers-reduced-motion: reduce){*{animation:none!important}}
"""

ELEM = re.compile(r'<g\b[^>]*>|</g>|<(?:path|circle|polygon|rect|ellipse|line|polyline)\b[^>]*/>')


def children(t, a, b):
    """Hijos directos (inicio, fin) del contenido t[a:b]."""
    out, depth, st = [], 0, None
    for m in ELEM.finditer(t, a, b):
        tok = m.group()
        if tok.startswith('</g'):
            depth -= 1
            if depth == 0:
                out.append((st, m.end()))
        elif tok.startswith('<g'):
            if depth == 0:
                st = m.start()
            depth += 1
        elif depth == 0:
            out.append((m.start(), m.end()))
    return out


def inner(t, span):
    """Rango del contenido interno de un <g>...</g>."""
    a, b = span
    return t.index('>', a) + 1, b - 4


def descend(t, span):
    """Baja por envoltorios <g> que sólo tienen un hijo <g>."""
    while True:
        a, b = inner(t, span)
        ks = children(t, a, b)
        if len(ks) == 1 and t.startswith('<g', ks[0][0]):
            span = ks[0]
        else:
            return span, ks


def bbox_center(head, frags):
    """Centro (en unidades del viewBox) del dibujo de los fragmentos."""
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', head).group(1).split()]
    n = 2000
    svg = re.sub(r'<svg ', f'<svg width="{n}" height="{n}" ', head, count=1) + ''.join(frags) + '</svg>'
    with tempfile.NamedTemporaryFile('w', suffix='.svg', delete=False) as f:
        f.write(svg)
    w, h, x, y = subprocess.run(
        ['magick', '-background', 'none', f.name, '-trim', '-format', '%w %h %X %Y', 'info:'],
        capture_output=True, text=True, check=True).stdout.split()
    cx = (int(x.replace('+', '')) + int(w) / 2) / n * vb[2] + vb[0]
    cy = (int(y.replace('+', '')) + int(h) / 2) / n * vb[3] + vb[1]
    return cx, cy


def rebuild(t, ks, ops, head):
    """Reconstruye la lista de hijos aplicando envoltorios animados.
    ops: lista de (indices, clases, centro) ; centro = None | 'bbox' | índice de referencia."""
    member = {}
    for k, (idx, _, _) in enumerate(ops):
        for i in idx:
            member[i] = k
    out, done = [], set()
    for i, (a, b) in enumerate(ks):
        if i not in member:
            out.append(t[a:b])
            continue
        k = member[i]
        if k in done:
            continue
        done.add(k)
        idx, cls, centro = ops[k]
        frags = [t[ks[j][0]:ks[j][1]] for j in idx]
        extra = ''
        if centro is not None:
            ref = frags if centro == 'bbox' else [t[ks[centro][0]:ks[centro][1]]]
            cx, cy = bbox_center(head, ref)
            extra = f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="300" fill="none" stroke="none"/>'
        out.append(f'<g class="pa {cls}">{extra}{"".join(frags)}</g>')
    return ''.join(out)


def with_style(t):
    if '</style>' in t:
        return t.replace('</style>', KEYFRAMES + '</style>', 1)
    i = t.index('>', t.index('<svg')) + 1
    return t[:i] + f'<style>{KEYFRAMES}</style>' + t[i:]


# ------------------------------------------------------------ iconos del Hero
# Por archivo: lista de (ruta de contenedor, ops). La ruta parte del último grupo
# raíz (el visible) e indica índices de hijos a los que bajar.
HERO = {
    "icono_publicaciones_activo": [([], [([1], 'pa-float', None)])],
    "icono_publicaciones_reposo": [([], [([1], 'pa-float', None)])],
    "icono_difusion_activo": [
        ([], [([1], 'pa-pulse', None)]),
        ([2], [([0], 'pa-breathe', None), ([1], 'pa-blink', None), ([2], 'pa-blink pa-d1', None), ([3], 'pa-blink pa-d2', None)]),
    ],
    "icono_difusion_reposo": [([], [([1], 'pa-pulse', None), ([2], 'pa-breathe', None)])],
    "icono_responsables_activo": [([], [([1, 2, 8, 9], 'pa-bob', None), ([3, 4, 5, 6, 7], 'pa-spin', 'bbox')])],
    "icono_responsables_reposo": [([], [([1], 'pa-breathe', None)])],
    "icono_participantes_activo": [([], [([1, 3, 4, 5, 6, 7], 'pa-spin', 2), ([9], 'pa-spin-rev', 2), ([2], 'pa-pulse', None), ([8], 'pa-pulse', None)])],
    "icono_participantes_reposo": [
        ([1], [([0, 2, 3, 4, 5, 6], 'pa-spin-slow', 1), ([1], 'pa-pulse', None)]),
        ([2], [([0], 'pa-pulse', None), ([1], 'pa-spin-rev', 0)]),
    ],
}


def animar_hero(nombre):
    t = (ROOT / "papiit-hero" / f"{nombre}.svg").read_text(encoding="utf-8")
    head = t[:t.index('</style>') + 8]
    roots = children(t, len(head), len(t))
    visible = roots[-1]
    # Se procesan de la ruta más profunda a la más superficial para no invalidar índices
    for ruta, ops in sorted(HERO[nombre], key=lambda r: -len(r[0])):
        span, ks = descend(t, visible)
        for k in ruta:
            span, ks = descend(t, ks[k])
        a, b = inner(t, span)
        nuevo = rebuild(t, ks, ops, head)
        t = t[:ks[0][0]] + nuevo + t[ks[-1][1]:]
        roots = children(t, len(head), len(t))
        visible = roots[-1]
    return with_style(t)


# ------------------------------------------------------- iconos simples
SIMPLE = {
    # Difusión
    ("papiit-difusion", "seccion_sitios_web"): "pa-globe",
    ("papiit-difusion", "seccion_ponencias"): "pa-beat",
    ("papiit-difusion", "seccion_presentaciones"): "pa-swing",
    ("papiit-difusion", "seccion_podcast"): "pa-bob",
    ("papiit-difusion", "seccion_glosarios"): "pa-tilt",
    ("papiit-difusion", "seccion_bibliografias"): "pa-tilt",
    ("papiit-difusion", "tarjeta_sitio_web"): "pa-globe",
    ("papiit-difusion", "tarjeta_medium"): "pa-pulse",
    ("papiit-difusion", "tarjeta_video"): "pa-beat",
    ("papiit-difusion", "tarjeta_presentacion"): "pa-swing",
    ("papiit-difusion", "tarjeta_spotify"): "pa-beat",
    ("papiit-difusion", "tarjeta_youtube"): "pa-beat",
    ("papiit-difusion", "tarjeta_glosario"): "pa-tilt",
    ("papiit-difusion", "tarjeta_zotero"): "pa-bounce",
    ("papiit-difusion", "tarjeta_en_prensa"): "pa-flip",
    # Publicaciones
    ("papiit-publicaciones", "seccion_libros"): "pa-tilt",
    ("papiit-publicaciones", "seccion_capitulos"): "pa-tilt",
    ("papiit-publicaciones", "tarjeta_libro"): "pa-tilt",
    ("papiit-publicaciones", "tarjeta_libro_dictamen"): "pa-flip",
    ("papiit-publicaciones", "tarjeta_capitulo"): "pa-tilt",
}


def animar_simple(carpeta, nombre, clase):
    t = (ROOT / carpeta / f"{nombre}.svg").read_text(encoding="utf-8")
    ini = t.index('>', t.index('<svg')) + 1
    if '</style>' in t:
        ini = t.index('</style>') + 8
    fin = t.rindex('</svg>')
    t = t[:ini] + f'<g class="pa {clase}">' + t[ini:fin] + '</g>' + t[fin:]
    return with_style(t)


# ------------------------------------------- icono «Proyectos anteriores»
# Lo dibuja tools/generar_icono_proyectos_papiit.py con id en las piezas:
#   #pp-red (líneas de red), #pp-nodos (círculos de los 3 países), #pp-cult-1..4.
# Movimiento «pulsos por la red»: un destello recorre cada línea desde el icono
# cultural hasta su nodo del globo; el nodo late al recibirlo y los iconos
# culturales flotan. Sin animar, el dibujo es idéntico al estático: el destello
# empieza fuera de la línea (dashoffset 10 con patrón 10/200 y pathLength 100).
PROYECTOS_CSS = """
.pp-flujo path{stroke-dasharray:10 200;stroke-dashoffset:10;animation:pp-flujo 2s cubic-bezier(.45,0,.55,1) infinite}
.pp-flujo path:nth-child(2){animation-delay:.5s}
.pp-flujo path:nth-child(3){animation-delay:1s}
.pp-flujo path:nth-child(4){animation-delay:1.5s}
@keyframes pp-flujo{0%{stroke-dashoffset:10}70%,100%{stroke-dashoffset:-100}}
#pp-nodos circle{transform-box:fill-box;transform-origin:center;animation:pp-nodo 2s ease-out infinite}
#pp-nodos circle:nth-child(1){animation-delay:.4s}
#pp-nodos circle:nth-child(2){animation-delay:.9s}
#pp-nodos circle:nth-child(3){animation-delay:1.4s}
@keyframes pp-nodo{0%,60%,100%{transform:scale(1)}75%{transform:scale(1.35)}}
.pa-d3{animation-delay:1.2s}
"""
# Color y grosor relativo del destello: blanco sobre las líneas oscuras del activo,
# tono oscuro sobre las líneas blancas del reposo (el claro casi no se veía).
PROYECTOS_FLUJO = {"icono_proyectos_activo": ("#FFFFFF", 1.5), "icono_proyectos_reposo": ("#00504B", 1.6)}


def animar_proyectos(nombre):
    t = (ROOT / "papiit-hero" / f"{nombre}.svg").read_text(encoding="utf-8")
    color, factor = PROYECTOS_FLUJO[nombre]
    # Iconos culturales: flotan con retardos distintos
    for i, d in zip(range(1, 5), ("", " pa-d1", " pa-d2", " pa-d3")):
        t = t.replace(f'<g id="pp-cult-{i}">', f'<g id="pp-cult-{i}" class="pa pa-bob{d}">', 1)
    # Destellos: copia de la red encima de ella, con trazo claro y discontinuo
    m = re.search(r'<g id="pp-red"([^>]*)>(.*?)</g>', t)
    attrs = m.group(1)
    ancho = float(re.search(r'stroke-width="([\d.]+)"', attrs).group(1)) * factor
    attrs = re.sub(r'stroke="[^"]+"', f'stroke="{color}"', attrs)
    attrs = re.sub(r'stroke-width="[^"]+"', f'stroke-width="{ancho:.1f}"', attrs)
    rutas = m.group(2).replace('<path ', '<path pathLength="100" ')
    flujo = f'<g class="pp-flujo"{attrs}>{rutas}</g>'
    t = t[:m.end()] + flujo + t[m.end():]
    t = t.replace('</style>', KEYFRAMES + PROYECTOS_CSS + '</style>', 1)
    return t


PROYECTOS = ["icono_proyectos_activo", "icono_proyectos_reposo"]

PREFIJO = {"papiit-hero": "hero", "papiit-difusion": "dif", "papiit-publicaciones": "pub"}

if __name__ == "__main__":
    import sys
    OUT.mkdir(parents=True, exist_ok=True)
    for nombre in PROYECTOS:
        (OUT / f"hero_{nombre}.svg").write_text(animar_proyectos(nombre), encoding="utf-8")
    if sys.argv[1:] == ["--solo", "proyectos"]:
        # Solo el icono nuevo; no toca los animados ya instalados.
        print("Icono «Proyectos anteriores» animado generado en", OUT)
        sys.exit(0)
    for nombre in HERO:
        (OUT / f"hero_{nombre}.svg").write_text(animar_hero(nombre), encoding="utf-8")
    for (carpeta, nombre), clase in SIMPLE.items():
        (OUT / f"{PREFIJO[carpeta]}_{nombre}.svg").write_text(animar_simple(carpeta, nombre, clase), encoding="utf-8")
    print("Iconos animados generados en", OUT)
