"""Control de MARCAS y de UNA sin pared. Ningún humano revisó este código."""
from collections import Counter, defaultdict
from itertools import combinations, accumulate
from math import comb
from pathlib import Path
from random import Random
from signal import alarm
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'virtual-extension'))
from grande import construir, verificar


def geometria(rng, modo, a, m):
    # En 'peso' hay m+1 lugares mixtos de igual peso, con m+1 <= am.
    # En las otras familias los mixtos usan a lo sumo los m primeros.
    n=a+m
    cant=max(2,m+rng.randint(1,3))
    g=[rng.randint(1,3) for _ in range(cant)]
    usados=[set() for _ in g]
    pares={}
    mixtos=[(x,y) for x in range(a) for y in range(a,n)]
    rng.shuffle(mixtos)
    if modo in ('peso','sufijos_peso'):
        g[:m+1]=[g[0]]*(m+1)
        for j,xy in enumerate(mixtos[:m+1]):
            pares[xy]=j
            usados[j].update(xy)
        mixtos=[]
    internos=list(combinations(range(a),2))+list(combinations(range(a,n),2))
    rng.shuffle(internos)
    for xy in mixtos+internos:
        tope=m if xy[0]<a<=xy[1] else cant
        lugares=[j for j in range(tope) if usados[j].isdisjoint(xy)]
        if lugares and rng.randrange(5):
            j=rng.choice(lugares)
            pares[xy]=j
            usados[j].update(xy)
    return g,pares


def cuotas(a,m,g,pares,modo):
    # Cada par AA o BB suelto usa una columna individual de base cero.
    g=g.copy()
    p,t,q=Counter(),Counter(),Counter()
    for x,y in combinations(range(a+m),2):
        j=pares.get((x,y))
        if j is None:
            if x<a<=y:
                continue
            j=len(g)
            g.append(0)
        (p if y<a else q if x>=a else t)[j]+=1
    if modo in ('peso','sufijos_peso'):
        bloques=defaultdict(list)
        for j,c in enumerate(g):
            if c: bloques[c].append(j)
        for js in bloques.values():
            P=sum(p[j] for j in js)
            M=sum(t[j] for j in js)
            for j in js:
                t[j]=min(a,M)
                M-=t[j]
                c=(2 if not t[j] else int(t[j]==1)) if modo=='sufijos_peso' else min((a+1)//2,a-t[j])
                p[j]=min(P,c)
                P-=p[j]
            assert P==M==0
    marcas={j for j in t if t[j]>0}
    assert len(marcas)<=m
    while len(marcas)<m:
        marcas.add(len(g))
        g.append(0)
    return g,p,t,q,marcas


def tabla_a(a,orden,p):
    # Primero satisfacemos los márgenes por demandas residuales.
    falta=list(range(a-1,-1,-1))
    filas=[[0]*len(orden) for _ in range(a)]
    for k,j in enumerate(orden):
        for i in sorted(range(a),key=lambda i:-falta[i])[:p[j]]:
            filas[i][k]=1
            falta[i]-=1
    assert not any(falta)
    # En cada prefijo, redondeo del promedio de filas consecutivas.
    pref=[list(accumulate(f)) for f in filas]
    while True:
        for arriba,abajo in zip(pref,pref[1:]):
            if any(x-y not in (0,1) for x,y in zip(arriba,abajo)):
                suma=[x+y for x,y in zip(arriba,abajo)]
                arriba[:]=[(s+1)//2 for s in suma]
                abajo[:]=[s//2 for s in suma]
                break
        else:
            break
    r=[[z[0]]+[y-x for x,y in zip(z,z[1:])] for z in pref]
    assert all(set(f)<={0,1} for f in r)
    assert [sum(f) for f in r]==list(range(a-1,-1,-1))
    assert [sum(c) for c in zip(*r)]==[p[j] for j in orden]
    return r


def losas(rng,modo,a,m,A,B,g0,pares,stats):
    g,p,t,q,marcas=cuotas(a,m,g0,pares,modo)
    activas=sorted(j for j in marcas if g[j])
    h=rng.choice(activas or sorted(marcas))
    carga=[q[j] for j in range(len(g))]
    orden,f,_=construir(carga,marcas,h)
    verificar(carga,marcas,h,orden,f)
    abajo=f[1:]+[[0]*len(g)]
    aa=tabla_a(a,orden,p)
    filas=[[] for _ in range(a)]
    for k,j in enumerate(orden):
        usos=[i for i in range(a) if not aa[i][k]]
        if modo.startswith('sufijos'):
            fusion=set(range(a-t[j],a))
        elif t[j]:
            fusion={a-1}|set(rng.sample(usos[:-1],t[j]-1))
        else:
            fusion=set()
        assert fusion<=set(usos)
        if p[j] and t[j]:
            stats['columnas AA y AB']+=1
            if q[j]:stats['columnas AA, AB y BB']+=1
        izq=bool(rng.randrange(2))
        for i in range(a):
            c=g[j]+A*aa[i][k]
            if j not in marcas:
                filas[i].append(c)
            elif i in fusion:
                filas[i].append(c+B)
            else:
                if modo.startswith('sufijos'):
                    izq=True
                elif k==0 and g[j]<B:
                    if i-1 in fusion:stats['reapertura extremo liviano']+=1
                    izq=True
                elif i-1 in fusion:
                    delta=sum(filas[i-1][:-1])-sum(filas[i])
                    assert delta in (0,A)
                    izq=delta==A
                    stats['reapertura delta A' if izq else 'reapertura delta 0']+=1
                filas[i].extend((B,c) if izq else (c,B))
    filas.extend([[g[j]+B*e for e,j in zip(row,orden)] for row in abajo])
    filas=[[v for v in row if v] for row in filas]
    if activas:
        assert all(row[0]>=B for row in filas[:a])
        assert filas[a-1][0]==g[h]+B
        assert [row[0] for row in filas[a:]]==[g[h]+B*(i<q[h]) for i in range(m)]
        stats['extremo positivo']+=1
    return filas


def ideal(filas,pivotes,masa):
    # Enumeración explícita. Se incluyen los tres ejes y cada divisor inmediato.
    puntos=set()
    altura=0
    for fila,peso in zip(filas,pivotes):
        total=sum(fila)
        assert total+altura+peso==masa
        x=0
        for c in fila:
            total-=c
            puntos.update((u,v,z) for u in range(x,x+c)
                          for v in range(total) for z in range(altura,altura+peso))
            x+=c
        altura+=peso
    h=Counter()
    for x,y,z in puntos:
        assert not x or (x-1,y,z) in puntos
        assert not y or (x,y-1,z) in puntos
        assert not z or (x,y,z-1) in puntos
        if not ((x+1,y,z) in puntos or (x,y+1,z) in puntos or (x,y,z+1) in puntos):
            assert x+y+z==masa-3
        h[x+y+z]+=1
    return h


def directo(pivotes,g,pares):
    # Rectas originales. Cada soporte de rango dos está en una única recta.
    n=len(pivotes)
    pesos=pivotes+g
    masa=sum(pesos)
    libres=set(combinations(range(len(pesos)),2))
    lineas=[tuple(range(n,len(pesos)))]+[(x,y,n+j) for (x,y),j in pares.items()]
    for linea in lineas:
        for xy in combinations(linea,2):
            libres.remove(xy)
    lineas+=list(libres)
    incidencia=Counter(i for linea in lineas for i in linea)
    masas=Counter(sum(pesos[j] for j in linea) for linea in lineas)
    h=Counter()
    for s in range(3,masa+1):
        genera=(comb(masa,s)-sum(r*comb(c,s) for c,r in masas.items())
                +sum((incidencia[i]-1)*comb(c,s) for i,c in enumerate(pesos)))
        for k in range(s-2):
            h[masa-s+k]+=genera*(-1)**k*comb(s-3,k)
    return h


def main():
    alarm(90)
    rng=Random(72138)
    for modo in ('puntos','peso','sufijos','sufijos_peso'):
        stats=Counter()
        for a in ([3] if modo.startswith('sufijos') else range(1+(modo=='peso'),7)):
            for m in range(1,7):
                for r in range(24 if modo.startswith('sufijos') else 8):
                    A,B=([(1,2),(2,3),(1,3)] if modo.startswith('sufijos') else
                         [(1,1),(2,1),(3,2),(3,3)])[r%(3 if modo.startswith('sufijos') else 4)]
                    g,pares=geometria(rng,modo,a,m)
                    filas=losas(rng,modo,a,m,A,B,g,pares,stats)
                    pivotes=[A]*a+[B]*m
                    h=ideal(filas,pivotes,sum(pivotes)+sum(g))
                    assert h==directo(pivotes,g,pares),(modo,a,m,A,B,g,pares)
                    stats['ideales']+=1
                    stats['monomios']+=sum(h.values())
        print(modo,dict(stats),flush=True)


if __name__=='__main__':
    main()
