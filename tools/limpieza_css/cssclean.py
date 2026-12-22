"""Analizador/limpiador de CSS: elimina selectores con clases que no usa ningún HTML del sitio.
Uso: python3 cssclean.py <css> <out_css|-> <html...>
"""
import re, sys
from pathlib import Path

# Clases que añade el JavaScript (no aparecen en el HTML). Las tres primeras las pone
# el script de rendimiento de cada página: sin ellas se borrarían sus reglas.
JS_CLASSES = {'is-live', 'is-visible', 'papiit-js', 'show', 'modal-open', 'modal-backdrop', 'fade', 'd-none', 'btn-dark', 'text-white-50', 'disabled',
              'btn-info', 'text-dark', 'btn-light', 'btn-warning', 'btn-version-toggle', 'text-white', 'shadow-sm', 'btn'}


def used_classes(htmls):
    cls = set(JS_CLASSES)
    for h in htmls:
        t = Path(h).read_text(encoding='utf-8')
        for m in re.finditer(r'class\s*=\s*"([^"]*)"', t, re.S):
            cls.update(m.group(1).split())
        for m in re.finditer(r"className\s*=\s*'([^']*)'", t):
            cls.update(m.group(1).split())
    return cls


# ---------------------------------------------------------------- parser
def parse(css, i=0, end=None):
    """Devuelve lista de nodos: ('comment',txt) | ('rule',sel,body) | ('at',prelude,children|None,raw) | ('ws',txt)"""
    end = len(css) if end is None else end
    nodes = []
    while i < end:
        if css.startswith('/*', i):
            j = css.index('*/', i) + 2
            nodes.append(('comment', css[i:j])); i = j; continue
        if css[i].isspace():
            j = i
            while j < end and css[j].isspace():
                j += 1
            nodes.append(('ws', css[i:j])); i = j; continue
        # leer preludio hasta { o ;
        j = i; depth = 0
        while j < end:
            c = css[j]
            if css.startswith('/*', j):
                j = css.index('*/', j) + 2; continue
            if c in '"\'':
                j = css.index(c, j + 1) + 1; continue
            if c == '(':
                depth += 1
            elif c == ')':
                depth -= 1
            elif depth == 0 and c in '{;':
                break
            j += 1
        prelude = css[i:j]
        if j >= end or css[j] == ';':
            nodes.append(('stmt', prelude + (';' if j < end else ''))); i = j + 1; continue
        # bloque: buscar cierre balanceado
        k = j + 1; d = 1
        while d:
            if css.startswith('/*', k):
                k = css.index('*/', k) + 2; continue
            if css[k] in '"\'':
                k = css.index(css[k], k + 1) + 1; continue
            if css[k] == '{':
                d += 1
            elif css[k] == '}':
                d -= 1
            k += 1
        body = css[j + 1:k - 1]
        p = prelude.strip()
        if p.startswith('@'):
            name = p.split()[0].lower()
            if name in ('@media', '@supports', '@layer', '@container'):
                nodes.append(('at', prelude, parse(css, j + 1, k - 1), None))
            else:  # @font-face, @keyframes...
                nodes.append(('at', prelude, None, body))
        else:
            nodes.append(('rule', prelude, body))
        i = k
    return nodes


def split_top(sel):
    out, depth, cur = [], 0, ''
    for c in sel:
        if c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
        if c == ',' and depth == 0:
            out.append(cur); cur = ''
        else:
            cur += c
    out.append(cur)
    return out


def required_classes(sel):
    """Clases obligatorias: las que no están dentro de :is()/:where()/:not()/:has()."""
    s = re.sub(r'/\*.*?\*/', '', sel, flags=re.S)
    # quitar contenido de pseudo-funciones opcionales
    while True:
        m = re.search(r':(is|where|not|has)\(', s)
        if not m:
            break
        k = m.end(); d = 1
        while d:
            d += {'(': 1, ')': -1}.get(s[k], 0); k += 1
        inner = s[m.end():k - 1]
        repl = ''
        if m.group(1) in ('is', 'where'):
            # al menos una alternativa debe existir: se evalúa aparte
            repl = f'§IS[{inner}]§'
        s = s[:m.start()] + repl + s[k:]
    groups = re.findall(r'§IS\[(.*?)\]§', s)
    s = re.sub(r'§IS\[.*?\]§', '', s)
    return set(re.findall(r'\.([A-Za-z_][\w-]*)', s)), groups


WRAPPERS = ('papiit-theme-wrapper',)


def selector_alive(sel, used):
    # Sólo se evalúa lo que vive dentro de nuestro contenedor; lo que apunta al tema
    # de Omeka (nav.sub-menu, #content, html:has(...), .main-banner) se conserva siempre.
    req, groups = required_classes(sel)
    if not any(w in req for w in WRAPPERS):
        return True
    if not req <= used:
        return False
    for g in groups:
        if not any(required_classes(alt)[0] <= used for alt in split_top(g)):
            return False
    return True


def clean(nodes, used, stats):
    out = []
    for n in nodes:
        if n[0] == 'rule':
            sels = split_top(n[1])
            alive = [s for s in sels if selector_alive(s, used)]
            stats['sel_total'] += len(sels); stats['sel_removed'] += len(sels) - len(alive)
            if not alive:
                stats['rules_removed'] += 1
                stats['removed'].append(n[1].strip()[:110])
                continue
            if len(alive) != len(sels):
                n = ('rule', ',\n'.join(a.strip() for a in alive) + ' ', n[2])
            out.append(n)
        elif n[0] == 'at' and n[2] is not None:
            ch = clean(n[2], used, stats)
            if any(c[0] in ('rule', 'at') for c in ch):
                out.append(('at', n[1], ch, None))
            else:
                stats['rules_removed'] += 0
        else:
            out.append(n)
    return out


def drop_unused_keyframes(nodes, css_text, stats):
    refs = set()
    for m in re.finditer(r'animation(?:-name)?\s*:\s*([^;}]+)', css_text):
        refs.update(re.findall(r'[A-Za-z_][\w-]*', m.group(1)))
    out = []
    for n in nodes:
        if n[0] == 'at' and n[1].strip().lower().startswith('@keyframes'):
            name = n[1].split()[1]
            if name not in refs:
                stats['kf_removed'].append(name); continue
        if n[0] == 'at' and n[2] is not None:
            n = ('at', n[1], drop_unused_keyframes(n[2], css_text, stats), None)
        out.append(n)
    return out


def emit(nodes):
    s = ''
    for n in nodes:
        if n[0] in ('comment', 'ws', 'stmt'):
            s += n[1]
        elif n[0] == 'rule':
            s += n[1] + '{' + n[2] + '}'
        elif n[0] == 'at':
            s += n[1] + '{' + (emit(n[2]) if n[2] is not None else n[3]) + '}'
    return s


def tidy(text):
    # quitar comentarios huérfanos seguidos sólo de espacios y otro comentario de sección, y saltos excesivos
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text


if __name__ == '__main__':
    css_path, out_path, *htmls = sys.argv[1:]
    css = Path(css_path).read_text(encoding='utf-8')
    used = used_classes(htmls)
    stats = {'sel_total': 0, 'sel_removed': 0, 'rules_removed': 0, 'removed': [], 'kf_removed': []}
    nodes = clean(parse(css), used, stats)
    tmp = emit(nodes)
    nodes = drop_unused_keyframes(nodes, tmp, stats)
    result = tidy(emit(nodes))
    print(f"selectores: {stats['sel_total']}  eliminados: {stats['sel_removed']}  reglas eliminadas: {stats['rules_removed']}")
    print('keyframes sin uso eliminados:', ', '.join(stats['kf_removed']) or '-')
    if out_path != '-':
        Path(out_path).write_text(result, encoding='utf-8')
        print('líneas:', css.count('\n'), '->', result.count('\n'))
    else:
        print('\n'.join(stats['removed']))
