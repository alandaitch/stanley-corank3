"""Control de los 166 perfiles de DIFERENCIAS.md. Python 3.10 o posterior."""
from itertools import product, combinations
from collections import Counter
import json
from functools import lru_cache
from pathlib import Path

@lru_cache(None)
def candidatos(r):
    # Un entero por grado. El bit de (a,b,c) es 11*a+b. Aqui r <= 10.
    assert r <= 10
    out=[]
    for i in range(r+1):
        for j in range(r-i+1):
            k=r-i-j
            u=[0]*(r+1)
            for a,b,c in product(range(i+1), range(j+1),range(k+1)):
                u[a+b+c] |= 1<<(a*11+b)
            out.append(((i,j,k),u))
    return out

def resolver(h):
    # Probar conjuntos de h[r] maximales y podar por las cantidades de divisores.
    r=len(h)-1
    L=candidatos(r)
    def buscar(z,idx,ant):
        faltan=h[r]-len(z)
        if faltan==0:
            if all(n.bit_count()==u for n,u in zip(ant,h)):
                return z
            return
        for t in range(idx,len(L)+1-faltan):
            a,m=L[t]
            if not z and not (a[0]<=a[1]<=a[2]):continue
            if any((ant[j]|m[j]).bit_count()>h[j] for j in range(r-1,0,-1)):continue
            y=[v|w for v,w in zip(ant,m)]
            if any(y[j].bit_count()+(faltan-1)*(r-j+1)*(r-j+2)//2<h[j] for j in range(r-1,0,-1)):continue
            res=buscar(z+[a],t+1,y)
            if res:return res
    return buscar([],0,[0]*len(h))

def descartar(h):
    g = [max(0,x-y) for x,y in zip(h,[0]+h)]
    q = max(i for i,v in enumerate(g) if v)
    r = len(h)-1
    B = {(i,d-i) for d,v in enumerate(g) for i in range(v)}
    assert r-q >= 2 and len(B) == h[q] <= 12
    for c in combinations(B,h[r]):
        S = set(c)
        for d in range(r-1,q-1,-1):
            S |= {(x-1,y) for x,y in S if x} | {(x,y-1) for x,y in S if y}
            if len(S) != h[d]:
                break
        assert d != q or S != B


def main():
    tabla = json.loads(Path(__file__).with_name("perfiles_166.json").read_text())
    assert len(tabla) == len({tuple(f["h"]) for f in tabla}) == 166
    conteos = Counter()
    for fila in tabla:
        h = fila["h"]
        descartar(h)
        assert resolver(h) == list(map(tuple,fila["maximales"]))
        div = set()
        for a,b,c in fila["maximales"]:
            assert a+b+c == len(h)-1
            div.update(product(range(a+1),range(b+1),range(c+1)))
        niveles = Counter(map(sum,div))
        assert h == [niveles[i] for i in range(len(h))]
        conteos[h[-1]] += 1
    print("Perfiles verificados",len(tabla))
    for k in sorted(conteos):
        print("Maximales",k,"perfiles",conteos[k])


if __name__ == "__main__":
    main()
