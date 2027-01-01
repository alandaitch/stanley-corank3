"""Compara los conteos propios (contenidos_rev.json) con bloques.Familia(GEN, m, 0, k, False).conteos.
Solo este programa importa bloques.py. Uso: python3 compara_bloques.py MMAX"""
import sys, json
sys.dont_write_bytecode = True
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos'))
import bloques as bq
mine = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'contenidos_rev.json')))
for m in range(2, int(sys.argv[1]) + 1):
    for k in range(1, 5):
        a = {tuple(c) for c in mine[f'{m},{k}']}
        b = set(bq.Familia(bq.GEN, m, 0, k, False).conteos)
        print(f'm={m} k={k}: propios {len(a)}, bloques.py {len(b)}, iguales: {a == b}', flush=True)
        assert a == b
