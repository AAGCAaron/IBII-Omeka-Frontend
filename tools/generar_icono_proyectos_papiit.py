#!/usr/bin/env python3
"""
Genera el icono de la sección «Proyectos anteriores» de PAPIIT (proyecto
IN303820, «Redes transnacionales de transmisión de conocimiento en las
industrias culturales de América del Norte»), con el estilo de los cuatro
iconos de diseño del Hero (assets/vendor/papiit-hero/).

Motivo: globo con la silueta de América del Norte y 3 nodos (Canadá, EUA,
México), unido por líneas de red a 4 iconos culturales: claqueta (cine), nota
musical (música), libro abierto (editorial) y televisión (medios).

Reglas de estilo copiadas de los iconos del Hero:
  * el triángulo es EL MISMO trazado que el de los demás (se lee de
    icono_publicaciones_activo.svg / _reposo.svg, no se redibuja);
  * activo: viewBox 520 x 520, tres tonos del color de la sección + blanco,
    trazos gruesos en el tono oscuro, el motivo se sale del triángulo;
  * reposo: viewBox 605.25 x 605.25 (se ve más pequeño), motivo compacto
    dentro del triángulo, en líneas blancas.

Las piezas que anima tools/generar_iconos_animados_papiit.py llevan id:
  #pp-red (líneas de red), #pp-nodos, #pp-cult-1..4 (iconos culturales).

Los SVG generados NO se editan a mano: se cambia este script y se regenera.

Uso:
  python3 tools/generar_icono_proyectos_papiit.py            # escribe en papiit-hero/
  python3 tools/generar_icono_proyectos_papiit.py --bocetos DIR   # variantes A y B en DIR
"""
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "assets/vendor/papiit-hero"

# Tonos de la sección (verde azulado de la paleta 2026)
OSCURO = "#00504B"
BASE = "#00837B"
CLARO = "#3FBFB3"
BLANCO = "#FFFFFF"

# Transformación que lleva el triángulo del activo al del reposo
# (medida sobre icono_publicaciones_*: escala 0.6813, desplazamiento -24.40, -7.49).
REPOSO_T = (0.6813, -24.40, -7.49)
ESCALA_ACTIVO = 0.9

# Contorno de América del Norte (lon, lat) simplificado a mano, proyectado en
# vista ortográfica centrada en (LON0, LAT0): así la silueta es la real y se
# reconoce (Alaska, bahía de Hudson, Florida, golfo de México, Baja California).
LON0, LAT0 = -100.0, 45.0
# Acercamiento: el continente ocupa casi todo el globo (radio máximo ≈ 88 de 100).
ZOOM = 1.35
CONTORNO = [
    (-165, 62), (-162, 70), (-156, 71.3), (-141, 69.7), (-128, 70.2), (-115, 68), (-100, 68),
    (-94, 71), (-85, 69), (-82, 66), (-87, 64), (-93, 61), (-94, 58.8), (-90, 57), (-85, 55.3),
    (-82, 53), (-79.5, 51.5), (-79, 54.5), (-77, 58), (-78, 62.5), (-73, 62), (-70, 61), (-65, 60),
    (-61, 56), (-56, 52), (-60, 47.5), (-66, 44.5), (-70, 43.5), (-70.5, 41.5), (-74, 40.5),
    (-76, 37), (-75.5, 35.3), (-79, 33), (-81, 31), (-80.5, 28), (-80, 25.5), (-81.5, 25.5),
    (-82.5, 27.5), (-83.5, 29.5), (-86, 30.3), (-89, 30.2), (-90, 29), (-94, 29.7), (-97, 27.8),
    (-97.5, 25), (-97.8, 22), (-96, 19), (-94.5, 18.2), (-91.5, 18.5), (-90.5, 21), (-87, 21.5),
    (-88, 18.5), (-88.5, 16), (-84, 15.5), (-83.2, 14.5), (-83.5, 11), (-81.5, 8.8), (-83.5, 8.4),
    (-86, 11), (-88, 13.3), (-92, 14.5), (-95, 16), (-98, 16.5), (-101, 17.5), (-105.5, 20.5),
    (-105.5, 23), (-109, 25.5), (-112.5, 29.5), (-114.8, 31.8), (-113, 29), (-110, 24.2),
    (-109.5, 23), (-112, 24.8), (-114, 28), (-116.5, 31.6), (-117.2, 32.7), (-120.6, 34.5),
    (-122.5, 37.8), (-124.2, 40.4), (-124, 46), (-124.7, 48.4), (-127.5, 50.5), (-130.5, 54.5),
    (-134, 57.5), (-137.5, 58.8), (-141, 60), (-146, 61), (-150, 59.5), (-154, 57.5), (-158, 56),
    (-163, 54.8), (-160, 58.5), (-162, 60),
]
GROENLANDIA = [
    (-73, 78), (-60, 82), (-35, 83.5), (-20, 80), (-20, 75), (-22, 70), (-32, 68), (-40, 65),
    (-43, 60), (-48, 61), (-51, 64), (-53, 67), (-55, 71), (-58, 75.5),
]
# Nodos (lon, lat): Canadá, EUA, México
NODOS_GEO = [(-112, 57), (-92, 39), (-102, 22.5)]


def proyectar(lon, lat):
    """Proyección ortográfica a un globo de radio 100 (y hacia abajo, como SVG)."""
    l, f = math.radians(lon - LON0), math.radians(lat)
    f0 = math.radians(LAT0)
    x = math.cos(f) * math.sin(l)
    y = math.cos(f0) * math.sin(f) - math.sin(f0) * math.cos(f) * math.cos(l)
    return 100 * ZOOM * x, -100 * ZOOM * y


def silueta(puntos):
    pts = [proyectar(*p) for p in puntos]
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"


CONTINENTE = silueta(CONTORNO)  # Groenlandia queda fuera del globo con el acercamiento
NODOS = [proyectar(*p) for p in NODOS_GEO]


def leer_triangulo(nombre):
    """Devuelve (viewBox, path del triángulo) de un icono existente del Hero."""
    svg = (ROOT / nombre).read_text(encoding="utf-8")
    vb = re.search(r'viewBox="([^"]+)"', svg).group(1)
    d = re.search(r'<path class="st0" d="([^"]+)"', svg).group(1)
    return vb, d


# ---------------------------------------------------------------- iconos culturales
# Cada uno dibujado en una caja de ±34 unidades alrededor de (0, 0).
def claqueta(rel, trazo, w, simple=False):
    franjas = "" if simple else (
        f'<path d="M-20,-22 L-12,-22 L-17,-8 L-25,-8 Z M-2,-22 L6,-22 L1,-8 L-7,-8 Z M16,-22 L24,-22 L19,-8 L11,-8 Z" fill="{rel}"/>'
    )
    return (
        f'<rect x="-30" y="-6" width="60" height="38" rx="5" fill="{rel}" stroke="{trazo}" stroke-width="{w}" stroke-linejoin="round"/>'
        f'<g transform="rotate(-16 -30 -8)">'
        f'<rect x="-30" y="-22" width="60" height="14" rx="3" fill="{trazo}" stroke="{trazo}" stroke-width="{w * 0.6:.1f}" stroke-linejoin="round"/>'
        + franjas +
        f'</g>'
        + ("" if simple else f'<path d="M-30,6 L30,6" stroke="{trazo}" stroke-width="{w * 0.6:.1f}"/>')
    )


def nota(rel, trazo, w, simple=False):
    return (
        f'<path d="M-12,-24 L24,-32 L24,-20 L-12,-12 Z" fill="{trazo}" stroke="{trazo}" stroke-width="{w * 0.5:.1f}" stroke-linejoin="round"/>'
        f'<path d="M-12,-18 L-12,20 M24,-26 L24,13" stroke="{trazo}" stroke-width="{w}" stroke-linecap="round"/>'
        f'<ellipse cx="-20" cy="22" rx="12" ry="9" transform="rotate(-20 -20 22)" fill="{rel}" stroke="{trazo}" stroke-width="{w}"/>'
        f'<ellipse cx="16" cy="15" rx="12" ry="9" transform="rotate(-20 16 15)" fill="{rel}" stroke="{trazo}" stroke-width="{w}"/>'
    )


def libro(rel, trazo, w, simple=False):
    lineas = "" if simple else (
        f'<path d="M-26,-8 C-18,-11 -11,-10 -7,-6 M-26,2 C-18,-1 -11,0 -7,4 '
        f'M26,-8 C18,-11 11,-10 7,-6 M26,2 C18,-1 11,0 7,4" fill="none" stroke="{trazo}" stroke-width="{w * 0.5:.1f}" stroke-linecap="round"/>'
    )
    return (
        f'<path d="M0,-12 C-10,-22 -26,-22 -34,-16 L-34,22 C-26,16 -10,16 0,26 '
        f'C10,16 26,16 34,22 L34,-16 C26,-22 10,-22 0,-12 Z" fill="{rel}" stroke="{trazo}" stroke-width="{w}" stroke-linejoin="round"/>'
        f'<path d="M0,-12 L0,24" stroke="{trazo}" stroke-width="{w * 0.7:.1f}"/>'
        + lineas
    )


def television(rel, trazo, w, pantalla, simple=False):
    return (
        f'<path d="M-14,-32 L0,-18 L14,-32" fill="none" stroke="{trazo}" stroke-width="{w * 0.7:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<rect x="-32" y="-18" width="64" height="44" rx="8" fill="{rel}" stroke="{trazo}" stroke-width="{w}" stroke-linejoin="round"/>'
        f'<rect x="-22" y="-9" width="44" height="26" rx="4" fill="{pantalla}"/>'
        + ("" if simple else f'<path d="M-12,26 L-16,34 M12,26 L16,34" stroke="{trazo}" stroke-width="{w * 0.7:.1f}" stroke-linecap="round"/>')
    )


# ---------------------------------------------------------------- composición
def curva(p, q, comba):
    """Curva cuadrática de p a q, combada hacia un lado (fracción de la distancia)."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    cx, cy = mx - dy * comba, my + dx * comba
    return f"M{p[0]:.1f},{p[1]:.1f} Q{cx:.1f},{cy:.1f} {q[0]:.1f},{q[1]:.1f}"


def borde(c, hacia, r):
    """Punto a distancia r del centro c en dirección a 'hacia' (para que la línea
    arranque en el borde del icono cultural, no en su centro)."""
    dx, dy = hacia[0] - c[0], hacia[1] - c[1]
    d = math.hypot(dx, dy)
    return (c[0] + dx / d * r, c[1] + dy / d * r)


def motivo(L, modo):
    """Dibuja globo + red + iconos culturales. L = disposición; modo = 'activo'|'reposo'."""
    gx, gy, gr = L["globo"]
    s = gr / 100.0
    nodos = [(gx + x * s, gy + y * s) for x, y in NODOS]
    act = modo == "activo"
    w = L["trazo"]
    trazo = OSCURO if act else BLANCO
    rel_icono = CLARO if act else BASE
    pantalla = BLANCO if act else CLARO

    out = []
    # Sombra del globo (solo activo, como la media luna oscura del globo de Difusión)
    if act:
        out.append(f'<circle cx="{gx - gr * 0.07:.1f}" cy="{gy + gr * 0.05:.1f}" r="{gr * 1.06:.1f}" fill="{OSCURO}"/>')
    # Globo
    out.append(f'<circle cx="{gx}" cy="{gy}" r="{gr}" fill="{CLARO}" stroke="{trazo}" stroke-width="{w}"/>')
    # Continente
    out.append(
        f'<path transform="translate({gx} {gy}) scale({s:.3f})" d="{CONTINENTE}" '
        + (f'fill="{BASE}" stroke="{trazo}" stroke-width="{w * 0.55 / s:.1f}" stroke-linejoin="round"/>' if act
           else f'fill="{BLANCO}"/>')
    )
    # Brillo del globo
    out.append(
        f'<path d="M{gx + gr * 0.42:.1f},{gy - gr * 0.72:.1f} A{gr * 0.84:.1f},{gr * 0.84:.1f} 0 0 1 {gx + gr * 0.80:.1f},{gy - gr * 0.18:.1f}" '
        f'fill="none" stroke="{BLANCO}" stroke-width="{w * 0.8:.1f}" stroke-linecap="round" opacity="0.85"/>'
    )
    # Red: líneas de cada icono cultural a su nodo
    lineas = []
    for (cx, cy), n, comba in zip(L["cult"], L["destino"], L["comba"]):
        q = nodos[n]
        p = borde((cx, cy), q, L["cult_r"] * 1.05)
        lineas.append(f'<path d="{curva(p, q, comba)}"/>')
    out.append(
        f'<g id="pp-red" fill="none" stroke="{trazo}" stroke-width="{w * (0.5 if act else 0.6):.1f}" stroke-linecap="round">'
        + "".join(lineas) + "</g>"
    )
    # Nodos
    out.append(
        f'<g id="pp-nodos" fill="{BLANCO if act else OSCURO}" stroke="{OSCURO if act else BLANCO}" stroke-width="{w * 0.55:.1f}">'
        + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{L["nodo_r"]}"/>' for x, y in nodos)
        + "</g>"
    )
    # Iconos culturales
    dibujos = [
        claqueta(rel_icono, trazo, w, not act),
        nota(rel_icono, trazo, w, not act),
        libro(rel_icono, trazo, w, not act),
        television(rel_icono, trazo, w, pantalla, not act),
    ]
    esc = L["cult_r"] / 34.0
    for i, ((cx, cy), d) in enumerate(zip(L["cult"], dibujos), 1):
        out.append(f'<g id="pp-cult-{i}"><g transform="translate({cx} {cy}) scale({esc:.3f})">{d}</g></g>')
    return "".join(out)


# Disposiciones (coordenadas del activo; triángulo: izq. (50,215), sup. (318,18), inf. (356,350)).
# Orden de los iconos culturales: claqueta, nota, libro, televisión.
# destino = índice del nodo (0 Canadá, 1 EUA, 2 México).
VARIANTES = {
    # A: iconos repartidos alrededor del globo (arriba-izq., izq., abajo, derecha)
    "A": {
        "activo": dict(globo=(228, 196, 98), cult=[(92, 70), (40, 250), (175, 372), (395, 165)],
                       destino=[0, 1, 2, 1], comba=[-0.18, 0.12, 0.15, -0.12],
                       cult_r=46, nodo_r=11, trazo=11),
        "reposo": dict(globo=(250, 196), cult=[], destino=[], comba=[], cult_r=0, nodo_r=0, trazo=0),
    },
    # B: iconos en arco por encima del globo
    "B": {
        "activo": dict(globo=(232, 222, 98), cult=[(60, 160), (110, 40), (245, 0), (380, 75)],
                       destino=[1, 0, 0, 1], comba=[0.10, 0.10, -0.05, -0.12],
                       cult_r=44, nodo_r=11, trazo=11),
        "reposo": None,
    },
}
# Reposo (motivo compacto dentro del triángulo; mismas coordenadas del activo,
# se reduce con REPOSO_T). Iconos pequeños en las esquinas del triángulo.
REPOSO = {
    # Triángulo casi equilátero (centro ≈ 241,194; inradio ≈ 96): claqueta, nota y
    # libro en las tres esquinas y la televisión en el borde derecho, sobre el globo.
    "A": dict(globo=(236, 196, 52), cult=[(290, 84), (121, 207), (312, 290), (318, 192)],
              destino=[0, 1, 2, 1], comba=[0.0, 0.0, 0.0, 0.0], cult_r=27, nodo_r=8, trazo=10),
    "B": dict(globo=(255, 222, 58), cult=[(140, 190), (215, 120), (290, 78), (318, 160)],
              destino=[1, 0, 0, 1], comba=[0.08, 0.08, 0.0, -0.1], cult_r=25, nodo_r=8, trazo=9),
}
for v in VARIANTES:
    VARIANTES[v]["reposo"] = REPOSO[v]


def svg(viewbox, triangulo, cuerpo):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}">'
        f'<style type="text/css"> .st0{{fill:{BASE};}} </style>'
        f'<g><path class="st0" d="{triangulo}"/></g>{cuerpo}</svg>\n'
    )


def generar(variante, destino_dir, sufijo=""):
    vb_a, tri_a = leer_triangulo("icono_publicaciones_activo.svg")
    vb_r, tri_r = leer_triangulo("icono_publicaciones_reposo.svg")
    k, tx, ty = REPOSO_T
    # El motivo del activo se reduce alrededor del centro del triángulo para que su
    # peso visual iguale al de los otros cuatro iconos del Hero.
    activo = svg(vb_a, tri_a, f'<g transform="translate(241 194) scale({ESCALA_ACTIVO}) translate(-241 -194)">'
                 + motivo(VARIANTES[variante]["activo"], "activo") + "</g>")
    reposo = svg(vb_r, tri_r, f'<g transform="translate({tx} {ty}) scale({k})">'
                 + motivo(VARIANTES[variante]["reposo"], "reposo") + "</g>")
    destino_dir.mkdir(parents=True, exist_ok=True)
    (destino_dir / f"icono_proyectos_activo{sufijo}.svg").write_text(activo, encoding="utf-8")
    (destino_dir / f"icono_proyectos_reposo{sufijo}.svg").write_text(reposo, encoding="utf-8")


VARIANTE_ELEGIDA = "A"

if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--bocetos":
        for v in VARIANTES:
            generar(v, Path(sys.argv[2]), f"_{v}")
    else:
        generar(VARIANTE_ELEGIDA, ROOT)
