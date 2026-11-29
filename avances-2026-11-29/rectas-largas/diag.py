# Diagnostico: describe cada vertice del arreglo (que rectas pasan, cuales tienen apice ahi).
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rl import *

def describe(apex):
    out = []
    for v in sorted(vertices(apex)):
        through = [p for p in range(len(apex)) if on_line(v, apex[p])]
        ap = [p for p in range(len(apex)) if tuple(apex[p]) == v]
        out.append((v, through, ap))
    return out

if __name__ == '__main__':
    f, idx = sys.argv[1], int(sys.argv[2])
    for r in json.load(open(os.path.join(BASE, f))):
        if r['idx'] == idx:
            print(r['rectas'], r['apices'])
            for d in describe(r['apices']): print(d)
