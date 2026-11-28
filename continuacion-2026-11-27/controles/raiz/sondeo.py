"""Búsqueda en espacios de incidencia explícitos, antes del análisis por cotas."""
from itertools import combinations
import json
from random import Random
from math import comb
from pathlib import Path

def espacio(tamanos, rng):
    lineas = [set() for _ in tamanos]
    punto = 0
    enlaces = list(combinations(range(len(tamanos)), 2))
    rng.shuffle(enlaces)
    prob = rng.choice([0.5, 0.75, 1.0])
    for i,j in enlaces:
        if len(lineas[i]) < tamanos[i] and len(lineas[j]) < tamanos[j] and rng.random() <= prob:
            lineas[i].add(punto)
            lineas[j].add(punto)
            punto += 1
    for u,r in zip(lineas,tamanos):
        faltan = r-len(u)
        u.update(range(punto,punto+faltan))
        punto += faltan
    pares = set()
    for u in lineas:
        for par in combinations(sorted(u),2):
            assert par not in pares
            pares.add(par)
    # Todo par restante define su propia recta de dos puntos.
    return punto, lineas

def comprobar(n,lineas):
    tamanos=sorted(map(len,lineas),reverse=True)
    K,*otras=tamanos
    k=n-K
    J=otras[0]-2
    R=[0]+[sum(max(t-1-i,0) for t in otras) for i in range(1,J+1)]
    b=len(otras)+comb(n,2)-sum(comb(t,2) for t in tamanos)
    a=len(lineas[0] & lineas[1])
    assert tamanos==list(map(len,lineas))
    assert b >= (K-a)*(J+2-a)+1
    placas=0
    faltas=0
    for j in range(1,J):
        B=sum(v>=j+3 for v in otras)
        assert R[j+1]-k <= comb(B,2)-(j+1)*B
        if R[j+1]<=k: continue
        c=0
        while k+c+1+(j+2)*comb(c+1,2)<=R[j+1]: c+=1
        beta=sum(v>=j+2 for v in otras)
        if min(c,(n-1)//(j+2)-1)+J-j<=beta: continue
        faltas+=1
        T=(R[j+1]+k-1)//k
        q=[max(i for i,r in enumerate(R) if r>=h*k) for h in range(1,T)]
        if q[0]+1+sum(v+1 for v in q)<=K: placas+=1
    return faltas,placas

if __name__=='__main__':
    rng=Random(271803)
    total=fallas=bloque=0
    ejemplo=None
    testigo_guardado=False
    for _ in range(4500):
        ell=rng.randrange(4,17)
        r=rng.randrange(6,38)
        sizes=sorted([r if rng.random()<0.8 else rng.randint(3,r) for _ in range(ell)],reverse=True)
        n,L=espacio(sizes,rng)
        f,p=comprobar(n,L)
        if f>p:
            print('Criterio insuficiente', n, sizes, 'pares',f,p)
            if not testigo_guardado:
                testigo_guardado=True
                with Path(__file__).with_name('testigo.json').open('w') as archivo:
                    json.dump({'n':n,'rectas_grandes':[sorted(u) for u in L]},archivo,indent=1)
                    archivo.write('\n')
        if f and not ejemplo: ejemplo=(n,sizes,f,p)
        fallas+=f
        bloque+=p
        total+=1
    print('Espacios construidos:',total,'Pares fuera de S1*:',fallas,'Cubiertos por bloque:',bloque)
    print('Primer ejemplo:',ejemplo)
