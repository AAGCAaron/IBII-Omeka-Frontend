#!/usr/bin/env python3
"""
Genera los iconos SVG animados del rediseño de Tamazola (assets/vendor/tamazola-ui/).

Cada icono = marco escalonado (greca) del color del tono + motivo en línea blanca.
Se generan dos versiones:
  icono_<nombre>.svg          animación continua suave (CSS dentro del SVG)
  icono_<nombre>_estatico.svg mismo dibujo sin animación (portadas de tarjetas;
                              en hover el CSS cambia a la versión animada)
Las animaciones respetan prefers-reduced-motion dentro del propio SVG.

Uso: python3 tools/generar_iconos_tamazola.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets/vendor/tamazola-ui"

TONOS = {
    "grana": "#9B1B30",
    "maiz": "#C68A12",   # maíz un punto más oscuro para que el blanco contraste
    "agave": "#4F6F52",
    "barro": "#3B2416",
}


def marco(c0=14, c1=186, s=13):
    """Cuadrado con esquinas escalonadas en dos pasos (eco de la greca)."""
    a, b = c0, c1
    pts = [
        (a + 2 * s, a), (b - 2 * s, a), (b - 2 * s, a + s), (b - s, a + s), (b - s, a + 2 * s), (b, a + 2 * s),
        (b, b - 2 * s), (b - s, b - 2 * s), (b - s, b - s), (b - 2 * s, b - s), (b - 2 * s, b),
        (a + 2 * s, b), (a + 2 * s, b - s), (a + s, b - s), (a + s, b - 2 * s), (a, b - 2 * s),
        (a, a + 2 * s), (a + s, a + 2 * s), (a + s, a + s), (a + 2 * s, a + s),
    ]
    return " ".join(f"{x},{y}" for x, y in pts)


BASE_CSS = """
.ln{fill:none;stroke:#fff;stroke-width:6;stroke-linecap:round;stroke-linejoin:round}
.fl{fill:#fff}
.sf{fill:#fff;opacity:.22}
.an{transform-box:fill-box;transform-origin:center}
@media (prefers-reduced-motion: reduce){*{animation:none!important}}
"""

# --- Motivos: (dibujo, css de animación) ---------------------------------
MOTIVOS = {
    # Legajo de documentos con lazo y sello
    "archivo": ("""
<g class="an hoja"><path class="ln" d="M62 58h64l14 14v66H62z"/><path class="ln" d="M126 58v14h14"/></g>
<path class="ln" d="M76 90h46M76 104h46M76 118h30"/>
<path class="ln" d="M52 74v74h74"/>
<circle class="fl an sello" cx="128" cy="134" r="13"/>
<path d="M122 134l4 4 8-8" fill="none" stroke="#3B2416" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
""", """
.hoja{animation:hoja 4s ease-in-out infinite}
@keyframes hoja{0%,60%,100%{transform:translateY(0)}75%{transform:translateY(-7px)}}
.sello{animation:sello 4s ease-in-out infinite}
@keyframes sello{0%,70%,100%{transform:scale(1)}82%{transform:scale(1.18)}}
"""),
    # Vasija con banda de greca que brilla
    "museo": ("""
<g class="an vasija">
<path class="ln" d="M80 52h40M84 52c0 12-24 20-24 50 0 26 18 44 40 44s40-18 40-44c0-30-24-38-24-50"/>
<path class="ln banda" d="M64 96h72"/>
<path class="ln" d="M70 112h8v-8h8v8h8v-8h8v8h8v-8h8v8h8" stroke-width="4"/>
<path class="ln" d="M90 150h20" />
</g>
""", """
.vasija{animation:mece 5s ease-in-out infinite}
@keyframes mece{0%,100%{transform:rotate(0)}25%{transform:rotate(-3deg)}75%{transform:rotate(3deg)}}
.banda{stroke-dasharray:18 120;animation:brilla 2.8s linear infinite}
@keyframes brilla{from{stroke-dashoffset:138}to{stroke-dashoffset:0}}
"""),
    # Título primordial: libro/códice abierto con renglones que se escriben
    "fundacionales": ("""
<path class="ln" d="M100 66c-14-10-32-12-46-8v78c14-4 32-2 46 8 14-10 32-12 46-8V58c-14-4-32-2-46 8z"/>
<path class="ln" d="M100 66v78"/>
<path class="ln escribe e1" d="M64 80h24"/><path class="ln escribe e2" d="M64 96h24"/><path class="ln escribe e3" d="M64 112h18"/>
<path class="ln escribe e1" d="M112 80h24"/><path class="ln escribe e2" d="M112 96h24"/><path class="ln escribe e3" d="M112 112h18"/>
""", """
.escribe{stroke-dasharray:26;animation:escribe 4.5s ease-in-out infinite}
.e2{animation-delay:.35s}.e3{animation-delay:.7s}
@keyframes escribe{0%{stroke-dashoffset:26}30%,80%{stroke-dashoffset:0}100%{stroke-dashoffset:-26}}
"""),
    # Territorio: cerros, lindero punteado en movimiento y mojoneras
    "territorio": ("""
<path class="ln" d="M48 132l30-40 20 24 16-20 38 36"/>
<path class="ln lindero" d="M50 150c24-14 52 6 100-10" stroke-width="5"/>
<path class="fl an moj m1" d="M66 140l7-12 7 12z"/>
<path class="fl an moj m2" d="M126 138l7-12 7 12z"/>
<circle class="fl an sol" cx="136" cy="66" r="9"/>
""", """
.lindero{stroke-dasharray:4 11;animation:lindero 1.6s linear infinite}
@keyframes lindero{to{stroke-dashoffset:-30}}
.moj{animation:moj 3s ease-in-out infinite}.m2{animation-delay:1.5s}
@keyframes moj{0%,70%,100%{transform:translateY(0)}80%{transform:translateY(-6px)}}
.sol{animation:sol 4s ease-in-out infinite}
@keyframes sol{0%,100%{transform:scale(1);opacity:1}50%{transform:scale(1.25);opacity:.75}}
"""),
    # Época contemporánea: actas apiladas y un sello que estampa
    "contemporanea": ("""
<path class="ln" d="M64 66h66v72"/>
<path class="ln" d="M52 80h66v70H52z"/>
<path class="ln" d="M64 100h26M64 114h42M64 128h34"/>
<g class="an estampa"><path class="ln" d="M150 44v18"/><path class="ln" d="M138 62h24v10h-24z"/></g>
<circle class="an tinta" cx="150" cy="96" r="11" fill="none" stroke="#fff" stroke-width="4"/>
""", """
.estampa{animation:estampa 3.2s ease-in-out infinite}
@keyframes estampa{0%,40%,100%{transform:translateY(0)}55%,65%{transform:translateY(22px)}}
.tinta{opacity:0;animation:tinta 3.2s ease-in-out infinite}
@keyframes tinta{0%,55%{opacity:0;transform:scale(.6)}62%{opacity:1;transform:scale(1)}92%{opacity:1}100%{opacity:0}}
"""),
    # Memoria oral: vírgulas de la palabra (volutas del habla mixteca)
    "memoria-oral": ("""
<path class="ln" d="M58 140c0-30 14-54 40-58"/>
<path class="ln" d="M58 140h18"/>
<g class="an v v1"><path class="ln" d="M98 82c18-4 30 6 28 18-2 10-14 12-18 4-3-6 4-10 8-6"/></g>
<g class="an v v2"><path class="ln" d="M112 66c14-12 34-8 38 6 3 10-6 16-12 10-4-5 1-10 6-7"/></g>
<g class="an v v3"><path class="ln" d="M118 118c16 0 26 10 22 20-3 8-13 8-15 1-1-5 5-8 8-4"/></g>
""", """
.v{animation:habla 3.6s ease-in-out infinite}.v2{animation-delay:.4s}.v3{animation-delay:.8s}
@keyframes habla{0%,100%{transform:scale(.85);opacity:.55}40%{transform:scale(1.08);opacity:1}}
"""),
    # Música: nota con ondas de sonido
    "musica": ("""
<path class="ln" d="M78 136V70l40-10v62"/>
<ellipse class="fl" cx="70" cy="136" rx="12" ry="9"/>
<ellipse class="fl" cx="110" cy="122" rx="12" ry="9"/>
<path class="ln an onda o1" d="M134 84c8 8 8 24 0 32"/>
<path class="ln an onda o2" d="M146 74c14 14 14 38 0 52"/>
""", """
.onda{animation:onda 2.4s ease-out infinite}.o2{animation-delay:.4s}
@keyframes onda{0%{opacity:0;transform:translateX(-6px)}35%{opacity:1}100%{opacity:0;transform:translateX(6px)}}
"""),
    # Tradiciones: sol ceremonial / flor con rayos que giran
    "tradiciones": ("""
<g class="an rayos">
<path class="ln" d="M100 44v16M100 140v16M44 100h16M140 100h16M60 60l11 11M129 129l11 11M140 60l-11 11M71 129l-11 11"/>
</g>
<circle class="ln" cx="100" cy="100" r="26"/>
<path class="ln an petalo" d="M100 84l8 16-8 16-8-16z"/>
""", """
.rayos{animation:gira 14s linear infinite}
@keyframes gira{to{transform:rotate(360deg)}}
.petalo{animation:late 2.6s ease-in-out infinite}
@keyframes late{0%,100%{transform:scale(1)}50%{transform:scale(1.2)}}
"""),
}


def svg(nombre, tono, animado=True):
    dibujo, css = MOTIVOS[nombre]
    color = TONOS[tono]
    estilo = BASE_CSS + (css if animado else "")
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">'
        f"<style>{estilo}</style>"
        f'<polygon points="{marco()}" fill="{color}"/>'
        f'<polygon points="{marco(24, 176, 11)}" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="2"/>'
        f"{dibujo}</svg>"
    )


# Emblema del Hero: anillo de greca que gira lentamente con un rombo escalonado al centro
def emblema():
    import math
    pasos = []
    n = 24
    for i in range(n):
        ang = 360 / n * i
        pasos.append(
            f'<rect x="96" y="18" width="8" height="8" transform="rotate({ang:.1f} 100 100) rotate(45 100 22)" fill="#D9A21B" fill-opacity="{0.9 if i % 2 == 0 else 0.45}"/>'
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><style>'
        ".anillo{transform-box:view-box;transform-origin:100px 100px;animation:gira 40s linear infinite}"
        ".centro{transform-box:view-box;transform-origin:100px 100px;animation:late 5s ease-in-out infinite}"
        "@keyframes gira{to{transform:rotate(360deg)}}"
        "@keyframes late{0%,100%{transform:scale(1)}50%{transform:scale(1.06)}}"
        "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"
        "</style>"
        '<circle cx="100" cy="100" r="92" fill="none" stroke="#D9A21B" stroke-opacity=".35" stroke-width="2"/>'
        f'<g class="anillo">{"".join(pasos)}</g>'
        '<circle cx="100" cy="100" r="62" fill="none" stroke="#D9A21B" stroke-opacity=".55" stroke-width="2" stroke-dasharray="3 7"/>'
        f'<g class="centro"><polygon points="{marco(58, 142, 10)}" fill="#9B1B30" transform="rotate(45 100 100)"/>'
        '<path d="M78 112h10v-10h10v-10h10v10h10v10h10" fill="none" stroke="#F5EDE0" stroke-width="5" '
        'stroke-linecap="square" transform="translate(-6 0)"/></g>'
        "</svg>"
    )


# Asignación de cada icono a su tono por defecto
ICONOS = {
    "archivo": "grana",
    "museo": "agave",
    "fundacionales": "grana",
    "territorio": "maiz",
    "contemporanea": "agave",
    "memoria-oral": "grana",
    "musica": "maiz",
    "tradiciones": "agave",
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for nombre, tono in ICONOS.items():
        (OUT / f"icono_{nombre}.svg").write_text(svg(nombre, tono, True), encoding="utf-8")
        (OUT / f"icono_{nombre}_estatico.svg").write_text(svg(nombre, tono, False), encoding="utf-8")
    (OUT / "emblema_tamazola.svg").write_text(emblema(), encoding="utf-8")
    print("Iconos generados en", OUT)
