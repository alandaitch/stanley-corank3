"""Análisis del residuo de teorema_f.py: holguras, cotas justas y familias."""
import sys, json, collections
sys.dont_write_bytecode = True
import numpy as np
import teorema_f as fr

def franja_por(m, n, clave):
    """Conteo de la franja (R \\ X) de (n, m) por una clave de holguras: carga y V."""
    R, X = fr.region_mask(n, m)
    F = R & ~X
    idx = np.argwhere(F)
    H3, C, H, V = idx.T
    carga = 3*H3 + 4*C + 2*H + 2*V
    s = n*m - carga
    return collections.Counter(zip(s.tolist(), V.tolist())) if clave == 'sV' else collections.Counter(s.tolist())

if __name__ == '__main__':
    for m in map(int, sys.argv[1:]):
        d = json.load(open(f'residuo_m{m}.json'))
        res = d['residuo']
        for n in (2*m+1, 2*m+2, 2*m+3):
            r = [x for x in res if x['v'][0] == n]
            if not r: 
                print(f'm={m} n={n}: residuo vacío'); continue
            fs = franja_por(m, n, 's')
            rs = collections.Counter(x['e'] for x in r)
            print(f'm={m} n={n}: residuo {len(r)}')
            print('   holgura de carga s: residuo/franja', ' '.join(f'{s}:{rs[s]}/{fs[s]}' for s in sorted(set(rs) | {s for s in fs if s < 2*n+2})))
            print('   V en el residuo:', sorted(collections.Counter(x['v'][5] for x in r).items()))
            print('   C en el residuo:', sorted(collections.Counter(x['v'][3] for x in r).items()))
            print('   holgura f:', sorted(collections.Counter(x['f'] for x in r).items())[:12])
            print('   holgura d:', sorted(collections.Counter(x['d'] for x in r).items())[:12])
            print('   justas:', sorted(collections.Counter(tuple(k for k in 'bcdef' if x[k]==0) for x in r).items(), key=lambda t:-t[1])[:10])
            e1 = sum(1 for x in r if x['eje1'] is not None)
            print(f'   eje1 con fila 2 no llena baja {e1} de {len(r)}')
