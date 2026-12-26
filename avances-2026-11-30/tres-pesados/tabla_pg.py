"""Tabla de cubre_pg_q*.log (y de los reintentos) en formato markdown.

Columnas: q, M, subconjuntos, y para cada clase de terna (colineal, triangulo largo, azar):
PC o F2 con umbral 1 · PC o F2 con umbral 2 o mas · R · sin certificado. Despues: pilas con verificador completo y pilas con solo Lema 4.
Los reintentos (pg_reintento*.log) cuentan aparte: ternas sin certificado que R certifica en la segunda pasada."""
import os, re, glob, ast
from collections import Counter, defaultdict

AQUI = os.path.dirname(os.path.abspath(__file__))


def bloques():
    out = []
    for f in sorted(glob.glob(os.path.join(AQUI, 'cubre_pg_q*.log')), key=lambda s: int(re.findall(r'q(\d+)', s)[0])):
        act = None
        for linea in open(f):
            m = re.match(r'q = (\d+), M = (\S+), subconjuntos = (\d+)', linea)
            if m:
                act = dict(q=int(m.group(1)), M=m.group(2), NT=int(m.group(3)), c=Counter())
                out.append(act)
                continue
            m = re.match(r"\s+(\(.*\)|\S.*?) (\d+)$", linea)
            if act is not None and m:
                clave = m.group(1)
                try:
                    clave = ast.literal_eval(clave)
                except (ValueError, SyntaxError):
                    pass
                act['c'][clave] += int(m.group(2))
    return out


if __name__ == '__main__':
    print('| `q` | `M` | subconj. | colineales | triángulos largos | al azar | verificador | solo Lema 4 |')
    print('|---|---|---|---|---|---|---|---|')
    for b in bloques():
        celdas = []
        for clase in ('colineal', 'triangulo largo', 'azar'):
            pc1 = sum(v for k, v in b['c'].items() if isinstance(k, tuple) and k[0] == clase
                      and k[1] not in ('R', 'sin certificado') and k[2] == 'umbral 1')
            pc2 = sum(v for k, v in b['c'].items() if isinstance(k, tuple) and k[0] == clase
                      and k[1] not in ('R', 'sin certificado') and k[2] != 'umbral 1')
            r = sum(v for k, v in b['c'].items() if isinstance(k, tuple) and k[0] == clase and k[1] == 'R')
            sin = b['c'].get((clase, 'sin certificado'), 0)
            celdas.append('%d · %d · %d · %d' % (pc1, pc2, r, sin))
        print('| %d | %s | %d | %s | %d | %d |' % (b['q'], b['M'], b['NT'], ' | '.join(celdas),
                                                  b['c'].get('verificador ok', 0), b['c'].get('solo anidamiento ok', 0)))
    malos = sum(v for b in bloques() for k, v in b['c'].items() if isinstance(k, str) and 'FALLA' in k)
    print()
    print('fallas del verificador o del Lema 4 en todas las corridas:', malos)
    for f in sorted(glob.glob(os.path.join(AQUI, 'pg_reintento*.log'))):
        c = Counter()
        for linea in open(f):
            if 'R segunda pasada' in linea:
                c['halla pila' if 'halla pila' in linea else 'no halla'] += 1
                if 'FALLA' in linea:
                    c['verificador FALLA'] += 1
        print('%s: %s' % (os.path.basename(f), dict(c)))
