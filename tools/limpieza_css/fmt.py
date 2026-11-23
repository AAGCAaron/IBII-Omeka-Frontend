"""Formatea el CSS de forma uniforme, elimina comentarios huérfanos, cabeceras vacías y variables sin uso.
Uso: python3 fmt.py <css> <html...>"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from cssclean import parse, split_top
from dedupe import split_decls

css_path, *htmls = sys.argv[1:]
css = Path(css_path).read_text(encoding='utf-8')
html_text = ''.join(Path(h).read_text(encoding='utf-8') for h in htmls)

# --- variables usadas (en CSS y HTML) ---
used_vars = set(re.findall(r'var\(\s*(--[\w-]+)', css + html_text))
removed_vars = []

IND = '  '


def fmt_decls(body, level):
    out = []
    for d in split_decls(body):
        comments = re.findall(r'/\*.*?\*/', d, flags=re.S)
        decl = re.sub(r'/\*.*?\*/', '', d, flags=re.S).strip()
        # comentario que precede a la declaración (en su propia línea en el original)
        lead = d.split(decl)[0] if decl and decl in d else d
        pre = re.findall(r'/\*.*?\*/', lead, flags=re.S)
        post = [c for c in comments if c not in pre]
        for c in pre:
            out.append(IND * level + c.strip())
        if decl:
            if ':' in decl:
                prop, val = decl.split(':', 1)
                prop = prop.strip()
                if prop.startswith('--') and prop not in used_vars:
                    removed_vars.append(prop); continue
                val = re.sub(r'\s*\n\s*', '\n' + IND * (level + 1), val.strip())
                out.append(f'{IND * level}{prop}: {val};')
            else:
                out.append(IND * level + decl + ';')
        for c in post:
            out.append(IND * level + c.strip())
    return out


def fmt_sel(sel, level):
    parts = [re.sub(r'\s+', ' ', p.strip()) for p in split_top(sel)]
    return (',\n' + IND * level).join(parts)


def significant(nodes):
    return [n for n in nodes if n[0] != 'ws']


def fmt_nodes(nodes, level=0):
    nodes = significant(nodes)
    # Cabeceras de sección: comentarios con «====» (se eliminan si no hay reglas hasta la siguiente)
    is_header = lambda n: n[0] == 'comment' and '=====' in n[1]
    out = []
    for i, n in enumerate(nodes):
        if n[0] == 'comment':
            nxt = nodes[i + 1] if i + 1 < len(nodes) else None
            if is_header(n):
                j = i + 1; has = False
                while j < len(nodes) and not is_header(nodes[j]):
                    if nodes[j][0] in ('rule', 'at', 'stmt'): has = True; break
                    j += 1
                if not has: continue
                out.append('\n' + IND * level + n[1].strip())
            else:
                if nxt is None or nxt[0] == 'comment':
                    continue  # comentario huérfano
                out.append(IND * level + n[1].strip())
        elif n[0] == 'stmt':
            out.append(IND * level + re.sub(r'\s+', ' ', n[1].strip()))
        elif n[0] == 'rule':
            body = fmt_decls(n[2], level + 1)
            if not body: continue
            out.append(IND * level + fmt_sel(n[1], level) + ' {\n' + '\n'.join(body) + '\n' + IND * level + '}\n')
        elif n[0] == 'at':
            pre = re.sub(r'\s+', ' ', n[1].strip())
            name = pre.split()[0].lower()
            if n[2] is not None:
                inner = fmt_nodes(n[2], level + 1)
                if not inner.strip(): continue
                out.append(IND * level + pre + ' {\n' + inner.rstrip() + '\n' + IND * level + '}\n')
            elif name == '@keyframes':
                inner = fmt_nodes(parse(n[3]), level + 1)
                out.append(IND * level + pre + ' {\n' + inner.rstrip() + '\n' + IND * level + '}\n')
            else:  # @font-face
                body = fmt_decls(n[3], level + 1)
                out.append(IND * level + pre + ' {\n' + '\n'.join(body) + '\n' + IND * level + '}\n')
    res = '\n'.join(out)
    return res


result = fmt_nodes(parse(css)).strip() + '\n'
# keyframes: pasos compactos en una línea cuando son cortos
result = re.sub(r'\n{3,}', '\n\n', result)
Path(css_path).write_text(result, encoding='utf-8')
print(f'{css_path}: líneas {css.count(chr(10))} -> {result.count(chr(10))}; variables sin uso eliminadas: {", ".join(sorted(set(removed_vars))) or "-"}')
