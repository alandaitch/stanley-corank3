"""Certificado sin SAT para el pegado por una base fijada en Fano."""
from collections import Counter
from itertools import combinations,permutations,product
from math import comb,prod
from random import Random

P=frozenset(range(7))
LINEAS=list(map(frozenset,((0,1,3),(0,2,4),(0,5,6),(1,2,5),(1,4,6),(2,3,6),(3,4,5))))
BASES=[b for b in combinations(sorted(P),3) if set(b) not in LINEAS]

def perfil(u,v):
    # Por inclusión-exclusión, sólo intervienen tres cajas.
    res=Counter()
    for d,sg in ((u,1),(v,1),(tuple(map(min,zip(u,v))),-1)):
        for k in range(4):
            for S in combinations(d,k):res[sum(S)]+=sg*(-1)**k
    return {j:k for j,k in res.items() if k}

def prueba(B,w,verb=False):
    Q=P-set(B);r=next(L for L in LINEAS if L<=Q);e,=Q-r
    W=sum(w[i] for i in Q)
    # La contracción sobre la recta es rango dos con tres clases.
    a,b,c=[w[i] for i in sorted(r)]
    objetivo=perfil((w[e],a+b,c),(w[e],a,b+c))
    volumen=w[e]*(a*b+a*c+b*c)
    pares=[sorted(set(range(3))-{k}) for k in range(3)]
    esc=[]
    for k,(h,j) in enumerate(pares):
        p=B[k]
        # Los grupos por los otros dos puntos especiales están en extremos opuestos.
        ini=next(L&Q for L in LINEAS if {p,B[j]}<=L)
        fin=next(L&Q for L in LINEAS if {p,B[h]}<=L)
        lo=sum(w[v] for v in ini);hi=W-sum(w[v] for v in fin)
        esc.append((lo,hi))
    adm=[(i,j,W-i-j) for i in range(1,W-1) for j in range(1,W-i)
         if all(any((i,j,W-i-j)[j2]<=c<=W-(i,j,W-i-j)[i2] for c in esc[k])
               for k,(i2,j2) in enumerate(pares))]
    vol_ok=[]
    for u,v in combinations(adm,2):
        if prod(u)+prod(v)-prod(map(min,zip(u,v)))!=volumen:continue
        if not verb and perfil(u,v)==objetivo:return True
        vol_ok.append((u,v))
    certificados=[(u,v) for u,v in vol_ok if perfil(u,v)==objetivo]
    if verb:
        print('B',B,'pesos',w,'cortes',esc,'volumen',volumen,'ternas admisibles',len(adm),
              'pares',comb(len(adm),2),'con volumen',len(vol_ok),'con numerador',len(certificados))
        if len(vol_ok)<=10:print('pares con volumen correcto',vol_ok)
    return bool(certificados)

def main():
    w=[1,1,1,1,4,2,4];B=(0,1,2)
    assert not prueba(B,w,True)
    good=[b for b in BASES if prueba(b,w)]
    assert good;print('bases distintas compatibles en el mismo ejemplo',len(good),'de',len(BASES))
    rng=Random(48718);stats=Counter()
    for t in range(700):
        w=[rng.randint(1,7) for i in P]
        ok=any(prueba(b,w) for b in BASES)
        stats[ok]+=1
        if not ok:print('todos los marcos fallan',w);break
    print('barrido pesos rotulados',dict(stats))
if __name__=='__main__':main()
