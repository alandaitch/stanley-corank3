"""Cortes y ofertas de la inserción sin contactos conexos."""
from collections import Counter
from itertools import product

pares = "01 12 03 16 64 34 42 35 54 07 17 26".split()
q = "110 100 101 100 101 110 110 101 110 010 001 001".split()
arcos = ["5422","2217","0355"]
raices = "217"
marcas = "267"
for f in range(3):
    M = {str(r): (2 if r<6 else 1) + f*(str(r) in marcas) for r in range(8)}
    for c in range(3):
        B = Counter(arcos[c])
        B[raices[c]] += f
        fallas = 0
        for elecciones in product((0,1),repeat=8):
            U = set(v for v,t in zip(M,elecciones) if t)
            cuenta = sum((1 if j<10 else f) for j,(a,b) in enumerate(pares)
                         if a in U and b in U)
            if cuenta>sum(M[v]-B[v] for v in U):
                fallas += 1
        print(f,c,fallas)
        if f==2:
            continue
        for j,((a,b),x) in enumerate(zip(pares,q)):
            if not f:
                if j>=10:
                    break
                x = {"12":"110","16":"101"}.get(a+b,x)
            B[a] += int(x[c])
            B[b] += 1-int(x[c])
        assert B==Counter(M)
