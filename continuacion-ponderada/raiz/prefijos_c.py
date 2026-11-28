"""Recuento entero sin buscador lógico, sólo con filas que comparten eje."""
from collections import Counter
from itertools import combinations,permutations,product
from functools import cache
LINEAS=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
EJES=range(3)
pares=[tuple(j for j in EJES if j!=d) for d in EJES]
S=127
def patrones(p=(0,)):
    if len(p)==7:
        yield p
    else:
        for j in range(min(2,max(p)+1)+1):
            yield from patrones(p+(j,))
def prefijos(s,mask):
    return sum(len([v for v in l if v>s]) for i,l in enumerate(LINEAS) if s in l and mask>>i&1)
M=[[prefijos(s,k) for k in range(128)] for s in range(7)]
def opciones(dirs,d):
    e,f=pares[d]
    usos=[t for t in range(7) if dirs[t]==d]
    if len(usos)<=1:return 3
    ok=[True]*128
    for s,t in zip(usos,usos[1:]):
        ri=dirs[s+1:t].count(f)
        hi=t-s-dirs[s+1:t].count(e)
        for k in range(1,S):
            ok[k]&=ri<=M[s][k]-M[t][k]<=hi
    puntas=any(ok[1<<i] and ok[S^(1<<j)] for i,j in permutations(range(7),2))
    if not puntas:return 0
    nivel={0}
    for k in range(1,7):
        nivel={z|(1<<i) for z in nivel for i in range(7) if not(z>>i&1) and ok[z|(1<<i)]}
        if not nivel:return 1
    return 3
def main():
    stats=Counter();detalle=Counter()
    for ds in patrones():
        z=min(opciones(ds,d) for d in set(ds));stats[z]+=1
        detalle[max(ds)+1,z]+=1
    print('patrones por supervivencia (0 sin extremos, 1 sin cadena, 3 con cadena)',dict(stats))
    print('por cantidad de direcciones',sorted(detalle.items()))
    assert sum(stats.values())==365 and not stats[3]
if __name__=='__main__':main()
