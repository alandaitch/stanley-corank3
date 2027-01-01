"""Control de PSMX1–3. Python 3.12."""
from bisect import bisect_left
from collections import Counter
from itertools import accumulate, combinations
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from revision_duplicaciones_anidadas.revision import alto, factores, revisar_serie


def recolorear(F):
    mov = 0
    while True:
        i = min(range(len(F)),key=lambda h:len(F[h]))
        j = max(range(len(F)),key=lambda h:len(F[h]))
        if len(F[j])<=len(F[i])+1:
            return mov
        libres = F[i]|F[j]
        while libres:
            comp = {libres.pop()}
            while True:
                V = {x for t in comp for x in t}
                mas = {t for t in libres if V.intersection(t)}
                if not mas:
                    break
                comp |= mas
                libres -= mas
            if len(comp&F[j])>len(comp&F[i]):
                F[j] ^= comp
                F[i] ^= comp
                mov += 1
                break
        else:
            raise AssertionError


def patron(c,u,lam):
    p = s = 0
    posiciones = []
    while p<c or s<u:
        if p*u>=(s+lam)*c:
            s += lam
            posiciones.extend([1]*lam)
        else:
            p += 1
            posiciones.append(2)
    p = s = 0
    for t in posiciones:
        p += t==2
        s += t==1
        assert 0<=p*u-s*c<=u+lam*c
    return posiciones


def ordenar(w,m,F,caso):
    def masa(i):
        return sum(w[x]+w[y] for x,y in F[i])

    def alternar(I,primera_alta):
        return [(i,(j%2==0)==primera_alta) for j,i in enumerate(I)]

    if caso=='media':
        return alternar(sorted(range(len(F)),key=lambda h:-len(F[h])),False)
    llenas = [i for i,f in enumerate(F) if 2*len(f)==m]
    vacias = [i for i,f in enumerate(F) if not f]
    parcial = sorted((i for i,f in enumerate(F) if 0<2*len(f)<m),key=masa)
    if parcial:
        c = len(F[parcial[0]])
        empieza = masa(parcial[-1])*m>=2*c*sum(w[:m]) if llenas else False
    else:
        empieza = bool(len(llenas)%2)
    orden = alternar(llenas,empieza!=bool(len(llenas)%2))
    for _,alta in alternar(parcial[:],empieza):
        orden.append((parcial.pop(-1 if alta else 0),alta))
    orden.extend(alternar(vacias,False))
    return orden


def control(w,m,F,caso,rng,stats):
    originales = [(m+i,x,y) for i,f in enumerate(F) for x,y in f]
    internas = []
    if caso=='bandas':
        internas = [(m+i,m+j,m+k) for i,j,k in combinations(range(len(F)),3)
                    if (i+j+k)%len(F)==0]
        stats['cambios'] += recolorear(F)
        assert len(set(map(len,F)))==1
    orden = ordenar(w,m,F,caso)
    total = sum(w)
    D = sum(w[:m])
    sitios = []
    exterior = []
    previa = [0]
    vieja = [0]
    libres = len(internas)
    peso = 0
    L,R = [],[]
    for j,(i,alta) in enumerate(orden):
        f = sorted(F[i])
        puntos = [x for t in f for x in t]
        assert len(set(puntos))==len(puntos)
        s = [(x,) for x in range(m) if x not in puntos]
        if caso=='media':
            assert sum(w[x] for x in puntos)*m==len(puntos)*D
        if not f and caso!='media' and j:
            exterior = [(x,) for t in exterior for x in t]
        else:
            a = alto(f,w) if f else []
            b = alto(s,w) if s else []
            if alta:
                a.reverse()
                b.reverse()
            if caso=='media' or not f or not s:
                posiciones = [2]*len(f)+[1]*len(s)
            else:
                posiciones = patron(len(f),len(s),2 if caso=='perfectas' else 1)
            exterior = [a.pop() if t==2 else b.pop() for t in posiciones]
        masas = [sum(w[x] for x in t) for t in exterior]
        cortes = list(accumulate(masas,initial=0))
        enteros = list(accumulate((w[x] for t in exterior for x in t),initial=0))
        if j==0:
            sitios.extend((x,D-y,total-D+y-x) for x,y in combinations(enteros[1:-1],2))
        else:
            sube = all(cortes[bisect_left(cortes,v)]<=v+peso for v in previa)
            baja = all(any(v-peso<=u<=v for u in cortes) for v in previa)
            assert (sube or baja) and (caso!='bandas' or (sube if j%2 else baja))
            if sube:
                R.insert(0,peso)
            else:
                L.append(peso)
        if caso=='bandas':
            laterales = []
            for t in (j//2,(j+1)//2):
                k = min(libres,t//2)
                libres -= k
                banda = [2*w[m]]*k+[w[m]]*(t-2*k)
                rng.shuffle(banda)
                laterales.append(banda)
            izq,der = laterales
        else:
            izq,der = L,R
        nuevos = list(accumulate(izq+masas+der,initial=0))
        if j:
            assert all(nuevos[bisect_left(nuevos,x)]<=x+peso for x in vieja)
        else:
            assert all(any(x<=z<=y for z in nuevos) for x,y in combinations(enteros[1:-1],2))
        N = nuevos[-1]
        sitios.extend((x,N-x,total-N) for x in nuevos[1:-1])
        vieja,previa,peso = nuevos,cortes,w[m+i]
    assert not libres
    revisar_serie(w,originales+internas,sitios)
    stats[caso] += 1
    stats['sitios'] += len(sitios)


def ensayos():
    stats = Counter()
    rng = Random(631)
    for m in range(4,19):
        for _ in range(10):
            c = rng.randint(1,(m-1)//2)
            u = rng.sample(range(100*m,101*m),m)
            d = m-1
            for caso in ['parcial','perfectas','bandas']:
                if caso=='perfectas' and m%2:
                    continue
                G = factores(range(m+m%2),'circular',rng)
                F = []
                for i,g in enumerate(G):
                    t = c
                    if caso!='bandas' and i==0:
                        t = 0
                    if caso=='perfectas' and i%3==1:
                        t = m//2
                    F.append(set(rng.sample([e for e in g if m not in e],t)))
                if caso=='bandas':
                    if len(F)<4:
                        continue
                    for i in range(0,len(F)-1,2):
                        for e in F[i].copy():
                            if not set(e).intersection(x for t in F[i+1] for x in t):
                                F[i].remove(e)
                                F[i+1].add(e)
                                break
                    w = u+[9*d]*len(F)
                else:
                    w = u+[(10 if caso=='perfectas' else 9)*d+i for i in range(len(F))]
                control(w,m,F,caso,rng,stats)
            if m%2:
                continue
            F = [set()]
            usados = set()
            for c in range(m//2,0,-1):
                for _ in range(20):
                    V = rng.sample(range(m//2),c)
                    puntos = V+[m-1-i for i in V]
                    rng.shuffle(puntos)
                    t = {tuple(sorted(e)) for e in zip(puntos[::2],puntos[1::2])}
                    if usados.isdisjoint(t):
                        usados |= t
                        F.append(t)
                        break
            control(sorted(u)+[4*d+i for i in range(len(F))],m,F,'media',rng,stats)
    print('Controles',sorted(stats.items()))


if __name__=='__main__':
    ensayos()
