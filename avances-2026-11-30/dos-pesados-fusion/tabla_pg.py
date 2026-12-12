"""Arma la tabla de RESULTADO.md §7.4 a partir de cubre_pg5.log, cubre_pg7.log, cubre_pg11.log, cubre_pg13.log
y cubre_pg_soloD.log. Imprime una fila por (q, M, modo)."""
import os, re, ast
AQUI = os.path.dirname(os.path.abspath(__file__))


def bloques(ruta):
    if not os.path.exists(ruta):
        return []
    out, cab, dat = [], None, {}
    for linea in open(ruta):
        linea = linea.rstrip('\n')
        m = re.match(r'q=(\d+) M=(\d+) NT=(\d+)\s*(\[solo D\])?', linea)
        if m:
            if cab:
                out.append((cab, dat))
            cab, dat = (int(m.group(1)), int(m.group(2)), 'solo D' if m.group(4) else 'D + PLE'), {}
            continue
        if cab and linea.startswith('   '):
            txt = linea.strip()
            k, v = txt.rsplit(' ', 1)
            try:
                k = ast.literal_eval(k)
            except (ValueError, SyntaxError):
                pass
            dat[k] = int(v)
    if cab:
        out.append((cab, dat))
    return out


if __name__ == '__main__':
    filas = []
    for f in ('cubre_pg5.log', 'cubre_pg7.log', 'cubre_pg11.log', 'cubre_pg13.log', 'cubre_pg_soloD.log'):
        filas += bloques(os.path.join(AQUI, f))
    print('| `q` | `M` | cadenas | parejas | MT | MA umbral 1 | F umbral 1 | MT, MA o F | pilas verificadas MA / F | solo anidamiento |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    for (q, M, modo), d in sorted(filas):
        par = d.get('parejas', 0)
        mt = sum(v for k, v in d.items() if isinstance(k, tuple) and len(k) == 3 and not k[0].startswith('MT no'))
        ma = d.get(('MA', 'pareja con umbral 1'), 0)
        fu = d.get(('F', 'pareja con umbral 1'), 0)
        tot = d.get('pareja certificada para todo peso (MT, MA o F)', 0)
        vma = d.get(('MA', 'verificador: ok'), 0)
        vf = d.get(('F', 'verificador: ok'), 0)
        malos = sum(v for k, v in d.items() if isinstance(k, tuple) and len(k) == 2 and ('FALLA' in k[1] or (k[1].startswith('verificador') and k[1] != 'verificador: ok')))
        sol = d.get(('MA', 'solo anidamiento (n > NMAX)'), 0) + d.get(('F', 'solo anidamiento (n > NMAX)'), 0)
        nombre = 'completo' if M >= q * q + q + 1 else str(M)
        print(f'| {q} | {nombre} | {modo} | {par} | {mt} | {ma} | {fu} | {tot} | {vma} / {vf}{" (" + str(malos) + " malas)" if malos else ""} | {sol} |')
