"""Elimina declaraciones sobrescritas por una regla posterior con el MISMO selector y contexto."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from cssclean import parse, emit, split_top


def split_decls(body):
    out, cur, depth, q = [], '', 0, None
    for c in body:
        if q:
            cur += c
            if c == q: q = None
            continue
        if c in '"\'': q = c
        elif c == '(': depth += 1
        elif c == ')': depth -= 1
        if c == ';' and depth == 0:
            out.append(cur); cur = ''
        else:
            cur += c
    if cur.strip(): out.append(cur)
    return out


def prop_of(decl):
    d = re.sub(r'/\*.*?\*/', '', decl, flags=re.S).strip()
    if ':' not in d: return None, False
    p = d.split(':', 1)[0].strip().lower()
    return p, '!important' in d.replace(' ', '')


def norm(sel):
    return ','.join(re.sub(r'\s+', ' ', s.strip()) for s in split_top(re.sub(r'/\*.*?\*/', '', sel, flags=re.S)))


def collect(nodes, ctx, table):
    for idx, n in enumerate(nodes):
        if n[0] == 'rule':
            table.setdefault((ctx, norm(n[1])), []).append((nodes, idx))
        elif n[0] == 'at' and n[2] is not None:
            collect(n[2], ctx + (re.sub(r'\s+', ' ', n[1].strip()),), table)


def run(path):
    css = Path(path).read_text(encoding='utf-8')
    nodes = parse(css); table = {}
    collect(nodes, (), table)
    removed = 0; dup_groups = 0
    for key, occ in table.items():
        if len(occ) < 2: continue
        dup_groups += 1
        # recorrer de la última a la primera, recordando propiedades ya fijadas
        later = {}  # prop -> important?
        for nodes_ref, idx in reversed(occ):
            n = nodes_ref[idx]
            decls = split_decls(n[2]); keep = []
            for d in decls:
                p, imp = prop_of(d)
                if p and p in later and (later[p] or not imp):
                    removed += 1; continue
                keep.append(d)
                if p and (p not in later or imp): later[p] = later.get(p, False) or imp
            body = ';'.join(keep)
            if keep and not body.rstrip().endswith(';') and re.search(r'\S', keep[-1]): body += ';\n'
            nodes_ref[idx] = ('rule', n[1], body) if any(prop_of(k)[0] for k in keep) else ('deleted',)
    def prune(ns):
        out = []
        for n in ns:
            if n[0] == 'deleted': continue
            if n[0] == 'at' and n[2] is not None:
                ch = prune(n[2])
                if not any(c[0] in ('rule', 'at') for c in ch): continue
                n = ('at', n[1], ch, None)
            out.append(n)
        return out
    result = re.sub(r'\n{3,}', '\n\n', emit(prune(nodes)))
    Path(path).write_text(result, encoding='utf-8')
    print(f'{path}: {dup_groups} selectores repetidos, {removed} declaraciones sobrescritas eliminadas; líneas {css.count(chr(10))} -> {result.count(chr(10))}')


if __name__ == '__main__':
    for p in sys.argv[1:]:
        run(p)
