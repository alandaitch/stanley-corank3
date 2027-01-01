"""Pasa residuo_m{m}.json a texto y arma las tablas de CONO.md, §3.5.

  python3 exporta.py texto m [m ...]     escribe residuo_m{m}.txt (una línea por vector)
  python3 exporta.py tabla m [m ...]     tabla markdown por (m, n)
"""
import sys, json, collections

def nucleo(x):
    n, m, H3, C, H, V = x['v']
    s = x['e']
    if n == 2 * m + 1 and s <= 2 * m - 4 and 2 * V + s <= 4 * m - 14 + (s % 2):
        return 'T1'
    if n == 2 * m + 2 and 2 * V + s <= m - 3:
        return 'T2'
    return '-'

def texto(m):
    d = json.load(open(f'residuo_m{m}.json'))
    with open(f'residuo_m{m}.txt', 'w') as f:
        f.write(f'# Residuo de la franja de m = {m} tras los movimientos 1 a 5 (teorema_f.py corre {m}).\n')
        f.write('# Columnas: n m H3 C H V | s = nm - carga, holguras de (b), (c), (d), h3max - H3 | h3max | '
                'núcleo (T1, T2 o -) | eje1 con fila 2 no llena: (k, l) o -\n')
        f.write(f'# {len(d["residuo"])} vectores.\n')
        for x in d['residuo']:
            e1 = '-' if x['eje1'] is None else f'({x["eje1"][0]},{x["eje1"][1]})'
            f.write(' '.join(map(str, x['v'])) + f' | s={x["e"]} b={x["b"]} c={x["c"]} d={x["d"]} f={x["f"]} '
                    f'| h3max={x["h3max"]} | {nucleo(x)} | {e1}\n')
    print(f'residuo_m{m}.txt: {len(d["residuo"])} vectores')

def tabla(ms):
    print('| m | n | R_m(n) | X | franja | baja 1 | baja 2 | baja 3 | baja 4 | baja 5 | residuo | núcleo | eje1 baja | tras eje1 |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    tot = {}
    for m in ms:
        d = json.load(open(f'residuo_m{m}.json'))
        for fila in d['filas']:
            n = fila['n']
            L = [x for x in d['residuo'] if x['v'][0] == n]
            nuc = sum(1 for x in L if nucleo(x) != '-')
            e1 = sum(1 for x in L if x['eje1'] is not None)
            b = fila['baja']
            print(f"| {m} | {n} | {fila['R']} | {fila['X']} | {fila['franja']} | {b[0]} | {b[1]} | {b[2]} | {b[3]} | {b[4]} "
                  f"| {fila['residuo']} | {nuc} | {e1} | {len(L) - e1} |")
            t = tot.setdefault(m, [0, 0, 0, 0])
            t[0] += fila['franja']; t[1] += fila['residuo']; t[2] += nuc; t[3] += len(L) - e1
    print()
    print('| m | franja | residuo | núcleo T1 ∪ T2 | tras eje1 |')
    print('|---|---|---|---|---|')
    for m in ms:
        t = tot[m]
        print(f'| {m} | {t[0]} | {t[1]} | {t[2]} | {t[3]} |')

if __name__ == '__main__':
    ms = [int(a) for a in sys.argv[2:]]
    if sys.argv[1] == 'texto':
        for m in ms:
            texto(m)
    else:
        tabla(ms)
