#!/usr/bin/env python3
"""
Genera los iconos propios de PAPIIT para cabeceras de isla y portadas
(los iconos de los HERO son de diseño y NO se generan aquí).

Marco «triángulo enriquecido»: el MISMO trazado del triángulo de los iconos del
Hero (icono_publicaciones_reposo.svg) en el color de la sección, con:
  - degradado de volumen, hexágonos tenues dentro (patrón PAPIIT),
  - filete interior blanco, y un destello que lo recorre cada pocos segundos,
  - motivo detallado en blanco con VARIAS piezas animadas por dentro.

Salida en assets/vendor/papiit-ui/:
  icono_<motivo>_<tono>.svg          versión animada
  icono_<motivo>_<tono>_estatico.svg sin animación: la que se pinta por defecto.
El script de cada página pone .is-live unos 4 s al aparecer el icono en pantalla
y al pasar el cursor o tocar; sólo entonces el CSS usa la versión animada.
(Un SVG animado como imagen se regenera en cada fotograma: muchos a la vez
traban el desplazamiento.)
Todas las duraciones son calc(Ns * var(--k)): --k = 1 (normal) o 1.8 (suave).
Respeta prefers-reduced-motion. Para cambiar un icono, editar MOTIVOS y
regenerar: el HTML y el CSS no cambian.

Uso: python3 tools/generar_iconos_papiit.py
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets/vendor/papiit-ui"

TRIANGULO = ("M221.28,228.36L196.82,10.78c-0.57-5.11-6.46-7.68-10.6-4.63L10.02,136.12"
             "c-4.14,3.05-3.42,9.44,1.29,11.49l200.66,87.61C216.68,237.28,221.85,233.47,221.28,228.36z")
VIEWBOX = "-14 -4 250 250"
CX, CY = 143, 125          # centro del círculo inscrito del triángulo (r = 66)
ESCALA_MOTIVO = 1.2

TONOS = {
    "petroleo": "#013E4C", "difusion": "#00546C", "dorado": "#B08900", "vino": "#91230D",
    "naranja": "#D3530F", "verdeazul": "#00837B", "rojo": "#D32F2F", "amarillo": "#C9B800",
    "codigo": "#EA5B0C",  # naranja del código IG300724 (Posdoctorantes)
}


def D(seg):
    """Duración/retardo escalable por --k."""
    return f"calc({seg}s * var(--k))"


BASE_CSS = f"""
.ln{{fill:none;stroke:#fff;stroke-width:6;stroke-linecap:round;stroke-linejoin:round}}
.lf{{fill:none;stroke:#fff;stroke-width:4;stroke-linecap:round;stroke-linejoin:round}}
.fl{{fill:#fff}}
.sf{{fill:#fff;fill-opacity:.22}}
.an{{transform-box:fill-box;transform-origin:center}}
.brillo{{animation:brillo {D(7)} ease-in-out infinite}}
@keyframes brillo{{0%,62%{{transform:translateX(-260px)}}82%,100%{{transform:translateX(260px)}}}}
.chispa{{animation:chispa {D(2.6)} ease-in-out infinite}}
@keyframes chispa{{0%,100%{{opacity:0;transform:scale(.3) rotate(0)}}50%{{opacity:1;transform:scale(1) rotate(45deg)}}}}
@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}
"""


def chispa(x, y, r=5, delay=0):
    """Pequeña estrella de cuatro puntas que destella."""
    d = f"M{x},{y-r}L{x+r*0.3},{y-r*0.3}L{x+r},{y}L{x+r*0.3},{y+r*0.3}L{x},{y+r}L{x-r*0.3},{y+r*0.3}L{x-r},{y}L{x-r*0.3},{y-r*0.3}Z"
    return f'<path class="fl an chispa" style="animation-delay:{D(delay)}" d="{d}"/>'


def engrane(cx, cy, r, dientes, cls):
    """Trazado de un engrane (contorno con dientes) centrado en cx,cy."""
    pts = []
    for i in range(dientes * 2):
        a0 = math.pi * 2 * i / (dientes * 2)
        a1 = math.pi * 2 * (i + 1) / (dientes * 2)
        rr = r + 6 if i % 2 == 0 else r
        pts.append((cx + rr * math.cos(a0), cy + rr * math.sin(a0)))
        pts.append((cx + rr * math.cos(a1), cy + rr * math.sin(a1)))
    d = "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"
    return (f'<g class="an {cls}"><path class="sf" d="{d}"/><path class="lf" d="{d}"/>'
            f'<circle class="lf" cx="{cx}" cy="{cy}" r="{r*0.38:.1f}"/></g>')


# Motivos en coordenadas locales centradas en (0,0); radio útil ~44.
MOTIVOS = {
    # Libro abierto: renglones que se escriben, página que pasa y chispas
    "libro": (f"""
<path class="sf" d="M0-22c-12-8-28-10-42-6v56c14-4 30-2 42 6 12-8 28-10 42-6v-56c-14-4-30-2-42 6z"/>
<path class="ln" d="M0-22c-12-8-28-10-42-6v56c14-4 30-2 42 6 12-8 28-10 42-6v-56c-14-4-30-2-42 6z"/>
<path class="ln" d="M0-22v56"/>
<path class="lf esc e1" d="M-32-10h22"/><path class="lf esc e2" d="M-32 2h22"/><path class="lf esc e3" d="M-32 14h16"/>
<g class="an pag"><path class="ln" d="M0-22c10-7 22-9 34-7v48c-12-2-24 0-34 7z" stroke-width="4"/></g>
{chispa(30, -36, 6, 0)}{chispa(-36, -38, 4, 1.1)}
""", f"""
.esc{{stroke-dasharray:24;animation:esc {D(4.8)} ease-in-out infinite}}.e2{{animation-delay:{D(.35)}}}.e3{{animation-delay:{D(.7)}}}
@keyframes esc{{0%{{stroke-dashoffset:24}}30%,80%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:-24}}}}
.pag{{transform-origin:0% 50%;animation:pag {D(4.8)} ease-in-out infinite}}
@keyframes pag{{0%,50%{{transform:scaleX(1)}}70%{{transform:scaleX(-1)}}72%,100%{{transform:scaleX(-1);opacity:0}}}}
"""),
    # Cuaderno: anillas, renglones que se resaltan y separador que baja
    "capitulo": (f"""
<rect class="sf" x="-30" y="-40" width="62" height="80" rx="6"/>
<rect class="ln" x="-30" y="-40" width="62" height="80" rx="6"/>
<circle class="fl an an1" cx="-30" cy="-24" r="4.5"/><circle class="fl an an1 a2" cx="-30" cy="-6" r="4.5"/>
<circle class="fl an an1 a3" cx="-30" cy="12" r="4.5"/><circle class="fl an an1 a4" cx="-30" cy="30" r="4.5"/>
<path class="lf ren r1" d="M-16-16h30"/><path class="lf ren r2" d="M-16-2h34"/><path class="lf ren r3" d="M-16 12h26"/><path class="lf ren r4" d="M-16 26h30"/>
<path class="fl an sep" d="M14-46h14v30l-7-6-7 6z"/>
""", f"""
.an1{{animation:an1 {D(2.4)} ease-in-out infinite}}.a2{{animation-delay:{D(.2)}}}.a3{{animation-delay:{D(.4)}}}.a4{{animation-delay:{D(.6)}}}
@keyframes an1{{0%,100%{{transform:scale(1)}}40%{{transform:scale(1.5)}}}}
.ren{{animation:ren {D(3.2)} ease-in-out infinite}}.r2{{animation-delay:{D(.4)}}}.r3{{animation-delay:{D(.8)}}}.r4{{animation-delay:{D(1.2)}}}
@keyframes ren{{0%,100%{{opacity:.45}}30%{{opacity:1}}}}
.sep{{animation:sep {D(3.2)} ease-in-out infinite}}
@keyframes sep{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(8px)}}}}
"""),
    # Artículo: documento que se escribe y sello de verificación que late
    "articulo": (f"""
<path class="sf" d="M-28-40h36l20 20v60h-56z"/>
<path class="ln" d="M-28-40h36l20 20v60h-56z"/><path class="ln" d="M8-40v20h20"/>
<path class="lf esc e1" d="M-18-14h32"/><path class="lf esc e2" d="M-18-2h32"/><path class="lf esc e3" d="M-18 10h24"/><path class="lf esc e4" d="M-18 22h16"/>
<g class="an sello"><circle class="fl" cx="22" cy="30" r="13"/><path d="M16 30l4 4 8-8" fill="none" stroke="#00837B" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>
""", f"""
.esc{{stroke-dasharray:34;animation:esc {D(4.6)} ease-in-out infinite}}.e2{{animation-delay:{D(.3)}}}.e3{{animation-delay:{D(.6)}}}.e4{{animation-delay:{D(.9)}}}
@keyframes esc{{0%{{stroke-dashoffset:34}}30%,80%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:-34}}}}
.sello{{animation:sello {D(4.6)} ease-in-out infinite}}
@keyframes sello{{0%,55%{{transform:scale(0);opacity:0}}65%{{transform:scale(1.25);opacity:1}}72%,92%{{transform:scale(1);opacity:1}}100%{{transform:scale(0);opacity:0}}}}
"""),
    # Reloj de arena: la arena cae (arriba se vacía, abajo se llena) y luego gira
    "reloj": (f"""
<g class="an gira">
<path class="ln" d="M-24-42h48M-24 42h48"/>
<path class="sf" d="M-18-42c0 22 16 28 18 42 2-14 18-20 18-42z"/>
<path class="ln" d="M-18-42c0 22 18 26 18 42s-18 20-18 42M18-42c0 22-18 26-18 42s18 20 18 42"/>
<path class="fl an arriba" d="M-12-30h24c-2 12-10 18-12 26-2-8-10-14-12-26z"/>
<path class="fl an abajo" d="M-14 36c4-12 24-12 28 0z"/>
<path class="lf chorro" d="M0 0v30" stroke-width="3"/>
</g>
""", f"""
.gira{{animation:gira {D(5)} cubic-bezier(.6,0,.4,1) infinite}}
@keyframes gira{{0%,78%{{transform:rotate(0)}}95%,100%{{transform:rotate(180deg)}}}}
.arriba{{transform-origin:50% 100%;animation:arriba {D(5)} linear infinite}}
@keyframes arriba{{0%{{transform:scaleY(1)}}75%,100%{{transform:scaleY(.08)}}}}
.abajo{{transform-origin:50% 100%;animation:abajo {D(5)} linear infinite}}
@keyframes abajo{{0%{{transform:scaleY(.1)}}75%,100%{{transform:scaleY(1)}}}}
.chorro{{stroke-dasharray:4 6;animation:chorro {D(.6)} linear infinite}}
@keyframes chorro{{to{{stroke-dashoffset:-20}}}}
"""),
    # En compilación: documento en proceso, engrane que gira y puntos de progreso
    "herramientas": (f"""
<path class="sf" d="M-34-40h34l16 16v40h-50z"/>
<path class="ln" d="M-34-40h34l16 16v40h-50z"/><path class="ln" d="M0-40v16h16"/>
<path class="lf" d="M-24-16h24M-24-4h18"/>
<circle class="fl an pt p1" cx="-22" cy="9" r="3.5"/><circle class="fl an pt p2" cx="-11" cy="9" r="3.5"/><circle class="fl an pt p3" cx="0" cy="9" r="3.5"/>
{engrane(22, 22, 15, 9, 'eg')}
""", f"""
.eg{{animation:eg {D(6)} linear infinite}}
@keyframes eg{{to{{transform:rotate(360deg)}}}}
.pt{{animation:pt {D(1.5)} ease-in-out infinite}}.p2{{animation-delay:{D(.25)}}}.p3{{animation-delay:{D(.5)}}}
@keyframes pt{{0%,100%{{opacity:.3;transform:scale(.8)}}40%{{opacity:1;transform:scale(1.25)}}}}
"""),
    # Globo: meridiano que gira, satélite en órbita y paralelos
    "globo": (f"""
<circle class="sf" cx="0" cy="0" r="34"/>
<circle class="ln" cx="0" cy="0" r="34"/>
<g class="an mer"><ellipse class="lf" cx="0" cy="0" rx="14" ry="34"/></g>
<path class="lf" d="M-34 0h68M-29-17h58M-29 17h58"/>
<g class="orb"><ellipse class="lf" cx="0" cy="0" rx="46" ry="14" stroke-opacity=".6" transform="rotate(-25)"/>
<circle class="fl sat" cx="44" cy="-19" r="6"/></g>
""", f"""
.mer{{animation:mer {D(3.6)} ease-in-out infinite}}
@keyframes mer{{0%,100%{{transform:scaleX(1)}}50%{{transform:scaleX(-1)}}}}
.orb{{transform-box:view-box;transform-origin:{CX}px {CY}px}}
.sat{{transform-box:view-box;transform-origin:{CX}px {CY}px;animation:sat {D(5)} linear infinite}}
@keyframes sat{{to{{transform:rotate(360deg)}}}}
"""),
    # Bitácora/blog: pluma que escribe una línea y cursor que parpadea
    "blog": (f"""
<rect class="sf" x="-38" y="-36" width="64" height="72" rx="6"/>
<rect class="ln" x="-38" y="-36" width="64" height="72" rx="6"/>
<path class="lf" d="M-28-22h40M-28-10h30"/>
<path class="lf linea" d="M-28 4h36"/>
<rect class="fl cursor" x="10" y="-2" width="3" height="12"/>
<g class="an pluma"><path class="ln" d="M14 34l4-14 22-22 10 10-22 22z"/><path class="lf" d="M32-8l10 10"/></g>
""", f"""
.linea{{stroke-dasharray:36;animation:linea {D(3.4)} ease-in-out infinite}}
@keyframes linea{{0%{{stroke-dashoffset:36}}45%,85%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:36}}}}
.cursor{{animation:cursor {D(1)} steps(1) infinite}}
@keyframes cursor{{50%{{opacity:0}}}}
.pluma{{animation:pluma {D(3.4)} ease-in-out infinite}}
@keyframes pluma{{0%,100%{{transform:translate(0,0) rotate(0)}}45%{{transform:translate(-10px,-4px) rotate(-8deg)}}}}
"""),
    # Video: pantalla, play que late, barra de progreso y ondas de sonido
    "play": (f"""
<rect class="sf" x="-40" y="-30" width="74" height="54" rx="12"/>
<rect class="ln" x="-40" y="-30" width="74" height="54" rx="12"/>
<path class="fl an pb" d="M-12-15v26l22-13z"/>
<path class="lf" d="M-32 36h58" stroke-opacity=".45"/>
<path class="lf prog" d="M-32 36h58"/>
<path class="lf an on o1" d="M40-10a14 14 0 0 1 0 16"/><path class="lf an on o2" d="M46-16a22 22 0 0 1 0 28"/>
""", f"""
.pb{{animation:pb {D(2.2)} ease-in-out infinite}}
@keyframes pb{{0%,40%,100%{{transform:scale(1)}}20%{{transform:scale(1.25)}}}}
.prog{{stroke-dasharray:58;animation:prog {D(4)} linear infinite}}
@keyframes prog{{from{{stroke-dashoffset:58}}to{{stroke-dashoffset:0}}}}
.on{{animation:on {D(1.6)} ease-out infinite}}.o2{{animation-delay:{D(.3)}}}
@keyframes on{{0%{{opacity:0}}40%{{opacity:1}}100%{{opacity:0}}}}
"""),
    # Película: perforaciones que corren y fotograma con play
    "pelicula": (f"""
<rect class="sf" x="-40" y="-32" width="80" height="64" rx="6"/>
<rect class="ln" x="-40" y="-32" width="80" height="64" rx="6"/>
<path class="lf cin" d="M-40-22h80M-40 22h80" stroke-width="5" stroke-dasharray="6 7"/>
<path class="fl an pb" d="M-9-11v22l19-11z"/>
""", f"""
.cin{{animation:cin {D(1.1)} linear infinite}}
@keyframes cin{{to{{stroke-dashoffset:-26}}}}
.pb{{animation:pb {D(2.2)} ease-in-out infinite}}
@keyframes pb{{0%,40%,100%{{transform:scale(1)}}20%{{transform:scale(1.25)}}}}
"""),
    # Presentación: caballete con barras que crecen y línea de tendencia
    "caballete": (f"""
<path class="ln" d="M0-46v8M-20 18l-14 30M20 18l14 30M0 18v22"/>
<rect class="sf" x="-40" y="-38" width="80" height="56" rx="4"/>
<rect class="ln" x="-40" y="-38" width="80" height="56" rx="4"/>
<rect class="fl an bar b1" x="-28" y="-6" width="10" height="16"/>
<rect class="fl an bar b2" x="-12" y="-16" width="10" height="26"/>
<rect class="fl an bar b3" x="4" y="-24" width="10" height="34" fill-opacity=".9"/>
<path class="lf tend" d="M-26-14l14-10 14 4 16-16"/>
""", f"""
.bar{{transform-origin:50% 100%;animation:bar {D(3.2)} ease-in-out infinite}}.b2{{animation-delay:{D(.25)}}}.b3{{animation-delay:{D(.5)}}}
@keyframes bar{{0%,100%{{transform:scaleY(.35)}}45%,70%{{transform:scaleY(1)}}}}
.tend{{stroke-dasharray:60;animation:tend {D(3.2)} ease-in-out infinite}}
@keyframes tend{{0%,20%{{stroke-dashoffset:60}}60%,90%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:60}}}}
"""),
    # Podcast: micrófono con rejilla, ondas a ambos lados y nivel de audio
    "microfono": (f"""
<rect class="sf" x="-13" y="-44" width="26" height="46" rx="13"/>
<rect class="ln" x="-13" y="-44" width="26" height="46" rx="13"/>
<path class="lf" d="M-7-30h14M-7-20h14M-7-10h14" stroke-width="3"/>
<path class="ln" d="M-24-8a24 24 0 0 0 48 0M0 16v16M-14 32h28"/>
<path class="lf an on o1" d="M-32-28a34 34 0 0 0 0 30"/><path class="lf an on o2" d="M-42-34a46 46 0 0 0 0 42"/>
<path class="lf an on o1" d="M32-28a34 34 0 0 1 0 30"/><path class="lf an on o2" d="M42-34a46 46 0 0 1 0 42"/>
""", f"""
.on{{animation:on {D(2)} ease-out infinite}}.o2{{animation-delay:{D(.35)}}}
@keyframes on{{0%{{opacity:0;transform:scale(.85)}}40%{{opacity:1}}100%{{opacity:0;transform:scale(1.12)}}}}
"""),
    # Audio (Spotify): ecualizador con barras a distinto ritmo y audífonos
    "ondas": (f"""
<path class="ln" d="M-40 8v-8a40 40 0 0 1 80 0v8"/>
<rect class="sf" x="-46" y="4" width="14" height="26" rx="5"/><rect class="ln" x="-46" y="4" width="14" height="26" rx="5"/>
<rect class="sf" x="32" y="4" width="14" height="26" rx="5"/><rect class="ln" x="32" y="4" width="14" height="26" rx="5"/>
<path class="lf an eq q1" d="M-18 26v-24"/><path class="lf an eq q2" d="M-8 26v-34"/><path class="lf an eq q3" d="M2 26v-18"/>
<path class="lf an eq q4" d="M12 26v-28"/><path class="lf an eq q5" d="M22 26v-14"/>
""", f"""
.eq{{transform-origin:50% 100%;animation:eq {D(1.1)} ease-in-out infinite}}
.q2{{animation-delay:{D(.15)}}}.q3{{animation-delay:{D(.4)}}}.q4{{animation-delay:{D(.25)}}}.q5{{animation-delay:{D(.55)}}}
@keyframes eq{{0%,100%{{transform:scaleY(1)}}50%{{transform:scaleY(.35)}}}}
"""),
    # Glosario: letras que aparecen una a una, subrayado y palomita
    "abc": (f"""
<g class="an le l1"><path class="ln" d="M-42 10l12-32 12 32M-37-2h14"/></g>
<g class="an le l2"><path class="ln" d="M-10-22v32h9a9 9 0 0 0 0-18h-9"/></g>
<g class="an le l3"><path class="ln" d="M30-6a10 10 0 1 0 0 14"/></g>
<path class="lf sub" d="M-42 22h76"/>
<path class="ln an ck" d="M10 34l9 9 20-22"/>
""", f"""
.le{{animation:le {D(4)} ease-in-out infinite}}.l2{{animation-delay:{D(.3)}}}.l3{{animation-delay:{D(.6)}}}
@keyframes le{{0%,100%{{opacity:.25;transform:translateY(5px)}}20%,80%{{opacity:1;transform:translateY(0)}}}}
.sub{{stroke-dasharray:76;animation:sub {D(4)} ease-in-out infinite}}
@keyframes sub{{0%,25%{{stroke-dashoffset:76}}50%,90%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:76}}}}
.ck{{stroke-dasharray:46;animation:ck {D(4)} ease-in-out infinite}}
@keyframes ck{{0%,50%{{stroke-dashoffset:46}}65%,90%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:46}}}}
"""),
    # Bibliografía: lista con palomitas que se marcan y barra de selección
    "lista": (f"""
<rect class="sf an sel" x="-44" y="-34" width="88" height="20" rx="4"/>
<path class="ln ck c1" d="M-38-24l5 5 9-10"/><path class="ln ck c2" d="M-38 0l5 5 9-10"/><path class="ln ck c3" d="M-38 24l5 5 9-10"/>
<path class="ln" d="M-14-24h50M-14 0h42M-14 24h46"/>
""", f"""
.ck{{stroke-dasharray:20;animation:ck {D(3.6)} ease-in-out infinite}}.c2{{animation-delay:{D(.5)}}}.c3{{animation-delay:{D(1)}}}
@keyframes ck{{0%{{stroke-dashoffset:20}}20%,80%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:20}}}}
.sel{{animation:sel {D(3.6)} ease-in-out infinite}}
@keyframes sel{{0%,10%{{transform:translateY(0)}}35%,45%{{transform:translateY(24px)}}70%,80%{{transform:translateY(48px)}}100%{{transform:translateY(0)}}}}
"""),
    # Zotero/referencias: caja con tapa que se levanta y fichas que asoman
    "caja": (f"""
<path class="fl an ficha f1" d="M-20-14h14v-18h-14z" fill-opacity=".85"/>
<path class="fl an ficha f2" d="M-4-14h14v-24h-14z"/>
<path class="fl an ficha f3" d="M12-14h14v-16h-14z" fill-opacity=".85"/>
<path class="sf" d="M-34-12v42h68v-42z"/><path class="ln" d="M-34-12v42h68v-42M-12 4h24"/>
<g class="an tapa"><rect class="ln" x="-40" y="-22" width="80" height="14" rx="3"/></g>
""", f"""
.tapa{{transform-origin:0% 100%;animation:tapa {D(3.4)} ease-in-out infinite}}
@keyframes tapa{{0%,15%,85%,100%{{transform:rotate(0)}}35%,65%{{transform:rotate(-16deg) translateY(-6px)}}}}
.ficha{{animation:ficha {D(3.4)} ease-in-out infinite;opacity:0}}.f2{{animation-delay:{D(.15)}}}.f3{{animation-delay:{D(.3)}}}
@keyframes ficha{{0%,20%{{opacity:0;transform:translateY(14px)}}40%,62%{{opacity:1;transform:translateY(0)}}80%,100%{{opacity:0;transform:translateY(14px)}}}}
"""),
    # Investigación: lupa que recorre un documento, con destello en la lente
    "lupa": (f"""
<path class="lf" d="M-40-30h44M-40-16h52M-40-2h36M-40 12h48M-40 26h30" stroke-opacity=".55"/>
<g class="an lp"><circle class="sf" cx="0" cy="-4" r="20"/><circle class="ln" cx="0" cy="-4" r="20"/>
<path class="ln" d="M15 11l20 20" stroke-width="9"/><path class="lf brl" d="M-10-12a12 12 0 0 1 10-6"/></g>
""", f"""
.lp{{animation:lp {D(4.4)} ease-in-out infinite}}
@keyframes lp{{0%,100%{{transform:translate(-8px,-6px)}}33%{{transform:translate(10px,4px)}}66%{{transform:translate(-4px,14px)}}}}
.brl{{animation:brl {D(2.2)} ease-in-out infinite}}
@keyframes brl{{0%,100%{{opacity:.3}}50%{{opacity:1}}}}
"""),
    # Docencia: pizarrón donde se escriben fórmulas y gis que se mueve
    "pizarron": (f"""
<rect class="sf" x="-42" y="-34" width="84" height="56" rx="4"/>
<rect class="ln" x="-42" y="-34" width="84" height="56" rx="4"/>
<path class="lf es e1" d="M-30-20l8 10M-22-20l-8 10M-16-15h10M-11-20v10"/>
<path class="lf es e2" d="M-30 0h40"/><path class="lf es e3" d="M-30 10h26"/>
<g class="an gis"><path class="fl" d="M14 4l14-8 4 6-14 8z"/></g>
<path class="ln" d="M-16 22l-8 18M16 22l8 18"/>
""", f"""
.es{{stroke-dasharray:44;animation:es {D(4.2)} ease-in-out infinite}}.e2{{animation-delay:{D(.6)}}}.e3{{animation-delay:{D(1.1)}}}
@keyframes es{{0%{{stroke-dashoffset:44}}35%,85%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:44}}}}
.gis{{animation:gis {D(2.1)} ease-in-out infinite}}
@keyframes gis{{0%,100%{{transform:translate(0,0)}}50%{{transform:translate(-14px,6px)}}}}
"""),
    # Técnicos: dos engranes que engranan en sentidos opuestos
    "engrane": (f"""
{engrane(-12, -8, 20, 10, 'g1')}
{engrane(24, 22, 13, 8, 'g2')}
""", f"""
.g1{{animation:g1 {D(8)} linear infinite}}
.g2{{animation:g2 {D(5.3)} linear infinite}}
@keyframes g1{{to{{transform:rotate(360deg)}}}}
@keyframes g2{{to{{transform:rotate(-360deg)}}}}
"""),
    # Estudiantes: birrete que se inclina, borla que se balancea y chispas
    "birrete": (f"""
<g class="an cap">
<path class="sf" d="M-44-6L0-24 44-6 0 12z"/><path class="ln" d="M-44-6L0-24 44-6 0 12z"/>
<path class="ln" d="M-26 2v18c14 10 38 10 52 0V2"/>
<g class="borla"><path class="lf" d="M36-2v22"/><circle class="fl" cx="36" cy="24" r="5"/></g>
</g>
{chispa(-34, -32, 6, 0)}{chispa(-2, -40, 4, 1.2)}
""", f"""
.cap{{animation:cap {D(3.4)} ease-in-out infinite}}
@keyframes cap{{0%,100%{{transform:translateY(0) rotate(0)}}50%{{transform:translateY(-5px) rotate(-5deg)}}}}
.borla{{transform-box:fill-box;transform-origin:50% 0;animation:borla {D(1.7)} ease-in-out infinite}}
@keyframes borla{{0%,100%{{transform:rotate(14deg)}}50%{{transform:rotate(-14deg)}}}}
"""),
    # Posdoctorantes: diploma con renglones que se escriben, sello que late y cintas
    "diploma": (f"""
<rect class="sf" x="-42" y="-34" width="74" height="50" rx="4"/>
<rect class="ln" x="-42" y="-34" width="74" height="50" rx="4"/>
<path class="lf esc e1" d="M-32-20h44"/><path class="lf esc e2" d="M-32-8h36"/><path class="lf esc e3" d="M-32 4h24"/>
<g class="an cintas"><path class="fl" d="M18 26l-8 20 9-4 5 8 4-22z"/><path class="fl" d="M30 26l8 20-9-4-5 8-4-22z" fill-opacity=".8"/></g>
<g class="an sello"><circle class="fl" cx="24" cy="18" r="14"/>
<path d="M24 9l2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z" fill="#EA5B0C"/></g>
{chispa(-34, -42, 5, 0)}
""", f"""
.esc{{stroke-dasharray:44;animation:esc {D(4.4)} ease-in-out infinite}}.e2{{animation-delay:{D(.35)}}}.e3{{animation-delay:{D(.7)}}}
@keyframes esc{{0%{{stroke-dashoffset:44}}30%,80%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:-44}}}}
.sello{{animation:sello {D(2.4)} ease-in-out infinite}}
@keyframes sello{{0%,100%{{transform:scale(1) rotate(0)}}50%{{transform:scale(1.15) rotate(12deg)}}}}
.cintas{{transform-origin:50% 0;animation:cintas {D(2.4)} ease-in-out infinite}}
@keyframes cintas{{0%,100%{{transform:rotate(-4deg)}}50%{{transform:rotate(4deg)}}}}
"""),
    # Responsables: persona con anillo de liderazgo que gira y estrella que destella
    "persona": (f"""
<circle class="lf an anillo" cx="0" cy="2" r="42" stroke-dasharray="6 9" stroke-opacity=".7"/>
<g class="an ps"><circle class="sf" cx="0" cy="-14" r="14"/><circle class="ln" cx="0" cy="-14" r="14"/>
<path class="sf" d="M-26 34c0-18 12-28 26-28s26 10 26 28z"/><path class="ln" d="M-26 34c0-18 12-28 26-28s26 10 26 28"/></g>
<path class="fl an st" d="M28-40l4 8 9 1-7 6 2 9-8-5-8 5 2-9-7-6 9-1z"/>
""", f"""
.anillo{{animation:anillo {D(14)} linear infinite}}
@keyframes anillo{{to{{transform:rotate(360deg)}}}}
.ps{{animation:ps {D(3.4)} ease-in-out infinite}}
@keyframes ps{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-4px)}}}}
.st{{animation:st {D(2.6)} ease-in-out infinite}}
@keyframes st{{0%,100%{{transform:scale(1) rotate(0)}}50%{{transform:scale(1.3) rotate(25deg)}}}}
"""),
}

ICONOS = [
    ("libro", "dorado"), ("capitulo", "vino"), ("articulo", "verdeazul"),
    ("reloj", "dorado"), ("herramientas", "verdeazul"),
    ("globo", "difusion"), ("blog", "difusion"), ("play", "rojo"), ("pelicula", "naranja"),
    ("caballete", "dorado"), ("microfono", "verdeazul"), ("ondas", "verdeazul"),
    ("abc", "amarillo"), ("lista", "vino"), ("caja", "vino"), ("reloj", "vino"),
    ("persona", "naranja"), ("lupa", "difusion"), ("pizarron", "dorado"),
    ("engrane", "verdeazul"), ("birrete", "vino"), ("diploma", "codigo"),
]

HEX = ("M28 66L0 50L0 16L28 0L56 16L56 50L28 66L28 100"
       "M28 0L28 34L0 50L0 84L28 100L56 84L56 50L28 34")


def svg(motivo, tono, k, animado=True):
    dibujo, css = MOTIVOS[motivo]
    if not animado:
        # Versión estática: misma imagen sin ninguna animación (barata de pintar)
        css = "*{animation:none!important}"
    color = TONOS[tono]
    # El sello del artículo usa el color del tono para la palomita
    dibujo = dibujo.replace('stroke="#00837B"', f'stroke="{color}"')
    filete = f'translate({CX} {CY}) scale(.82) translate({-CX} {-CY})'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VIEWBOX}">'
        f'<style>svg{{--k:{k}}}{BASE_CSS}{css}</style>'
        '<defs>'
        f'<clipPath id="tri"><path d="{TRIANGULO}"/></clipPath>'
        '<linearGradient id="vol" x1="0" y1="0" x2="0.35" y2="1">'
        '<stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/>'
        '<stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient>'
        '<pattern id="hx" width="56" height="100" patternUnits="userSpaceOnUse" patternTransform="scale(.42)">'
        f'<path d="{HEX}" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="3"/></pattern>'
        '<linearGradient id="luz" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".35"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        '</defs>'
        f'<path d="{TRIANGULO}" fill="{color}"/>'
        f'<g clip-path="url(#tri)"><rect x="-14" y="-4" width="250" height="250" fill="url(#hx)"/>'
        '<rect x="-14" y="-4" width="250" height="250" fill="url(#vol)"/>'
        '<g class="brillo"><rect x="40" y="-60" width="46" height="380" fill="url(#luz)" transform="rotate(25 63 130)"/></g></g>'
        f'<path d="{TRIANGULO}" fill="none" stroke="#fff" stroke-opacity=".38" stroke-width="3" transform="{filete}"/>'
        f'<g transform="translate({CX} {CY}) scale({ESCALA_MOTIVO})">{dibujo}</g></svg>'
    )


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for viejo in OUT.glob("*_suave.svg"):
        viejo.unlink()   # versión lenta anterior, ya no se usa
    for motivo, tono in ICONOS:
        base = f"icono_{motivo}_{tono}"
        (OUT / f"{base}.svg").write_text(svg(motivo, tono, 1), encoding="utf-8")
        (OUT / f"{base}_estatico.svg").write_text(svg(motivo, tono, 1, animado=False), encoding="utf-8")
    print(len(ICONOS), "iconos generados en", OUT)
