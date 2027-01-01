"""Control CUDX. Usa factores y numeradores del control independiente DANX."""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction
from itertools import accumulate, combinations
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from revision_duplicaciones_anidadas.revision import factores, revisar_serie


def equilibrar(E,desvio,h,cota):
    """Elegir la primera desviación disponible que mantenga la banda."""
    libres = list(E)
    orden = []
    while libres:
        j = next(i for i,t in enumerate(libres) if 0<=h+desvio[t]<=cota)
        t = libres.pop(j)
        h += desvio[t]
        orden.append(t)
    return orden,h


def intercalar(V,c,w,i,h,cota,P,regla='continua'):
    if (i,c) not in V:
        return []
    def peso(t):
        return sum(w[x] for x in t)
    E = V[i,c]
    promedio = Fraction(sum(map(peso,E)),len(E))
    desviacion = {t:peso(t)-promedio for t in E}
    s = len(E)//2
    if regla=='mitad':
        assert h==0
        M = sorted(E,key=peso)
        U,z = equilibrar(M[1::2],desviacion,h,cota)
        assert 0<=z<=Fraction(cota,2)
        W,f = equilibrar(M[::2],desviacion,z,cota)
    else:
        if regla in ['máximo','aislada']:
            E = sorted(E,key=peso,reverse=True)
        T,f = equilibrar(E,desviacion,h,cota)
        U,W = T[:s],T[s:]
        z = h+sum(desviacion[t] for t in U)
    assert f==h and len(U)==len(W)==s
    if regla in ['mitad','aislada']:
        interior = intercalar(V,c,w,i+1,0,2*P,0)
    else:
        interior = intercalar(V,c,w,i+1,z,cota,0)
    return U+interior+W


def caso(rng,tamanos,modo,k,opcion,stats):
    T = list(range(k))
    V = {}
    w = [0]*k
    A = []
    L = [tuple(T)] if opcion!='uniforme' else []
    n = len(tamanos)
    desv = [rng.randint(2,8) for _ in tamanos]
    if opcion=='constante':
        desv = [0]*n
    if opcion=='frontera':
        desv = [12]+[3]*(n-1)
    if opcion=='igualdad':
        desv = [3]+[1]*(n-1)
    if opcion=='razón':
        desv = [1]*n
    D = max(desv)
    P = max(desv[1:],default=0)
    for i,tam in enumerate(tamanos):
        u = len(w)
        B = list(range(u,u+tam))
        A.append(B)
        F = factores(B,modo,rng)
        for c in range(u):
            V[i,c] = F[c]
            L.extend((c,p,q) for p,q in F[c])
        minimo = max(5*max(desv[i+1:],default=0),1)
        if opcion in ['rotación','razón']:
            minimo = max(5*D,1)
        if opcion in ['frontera','igualdad'] and i==0:
            extras = [desv[i]]+[0]*(tam-1)
        else:
            extras = [0,desv[i]]+[rng.randint(0,desv[i]) for _ in range(tam-2)]
        rng.shuffle(extras)
        w.extend(minimo+x for x in extras)
    w[:k] = [max(1,5*D)]*(k-1)+[1]
    if opcion=='razón':
        w[k-1] = 5
        assert min(w)==5 and max(w)==6
    modo_final = 'ordinaria'
    if opcion!='uniforme':
        p,q = (func(w[x]+w[y] for x,y in V[0,2]) for func in (min,max))
        if opcion=='rotación':
            w[1] = max(w[1],q)
        if opcion=='igualdad':
            assert p==2*D+4*P and q<=w[1]
        if q>w[1]:
            modo_final = 'herencia'
        elif p>2*D+4*P:
            modo_final = 'rotación'
        else:
            modo_final = 'subconjunto'
    if any(min(w[x] for x in B)<4*sum(desv[i+1:]) for i,B in enumerate(A)) or (
           any(w[t]<4*sum(desv) for t in T[:-1])):
        stats['fuera de DANX'] += 1
    stats[modo_final] += 1

    def evaluar_banda(i,c,E,inicio,alta):
        desvios = {}
        for j in range(i,n):
            lista = V[j,c]
            mu = Fraction(sum(w[x]+w[y] for x,y in lista),len(lista))
            for x,y in lista:
                desvios[x,y] = w[x]+w[y]-mu
        assert set(E)==set(desvios) and len(E)==len(desvios)
        signo = 1 if alta else -1
        limites = list(accumulate((signo*desvios[t] for t in E),initial=0))
        d = max(desv[i:],default=0)
        limite = 2*d
        if inicio and i<n:
            limite = max(2*desv[i],desv[i]+2*max(desv[i+1:],default=0))
        assert min(limites)==0 and max(limites)<=limite
        if max(limites)>2*d:
            stats['cruza 2D local'] += 1

    primero = 0
    ordenes = []
    inicios = {}
    for i,B in enumerate(A):
        s = len(B)//4
        E = intercalar(V,primero,w,i,0,2*desv[i],max(desv[i+1:],default=0),'mitad')
        inicios[i] = E[::-1]
        extremos = []
        for pareja in E[:s]+E[-s:]:
            extremos.extend(rng.sample(pareja,2))
        x = max(B,key=w.__getitem__)
        traslado = extremos.index(x)<2*s
        stats['trasladada' if traslado else 'directa'] += 1
        extremos.remove(x)
        act = [None]*(4*s-1)
        act[::2] = extremos[:2*s]
        act[1::2] = extremos[2*s:][::-1]
        act.append(x)
        assert sorted(act)==B
        ordenes.append(act)
        primero = act[0]

    def final(previa):
        if modo_final=='herencia':
            G = intercalar(V,2,w,0,0,2*D,P,'máximo')[::-1]
            return G+[(0,1)]
        if modo_final=='rotación':
            G = intercalar(V,2,w,0,0,q-p,P,'aislada')[::-1]
            assert sum(w[x] for x in G[-1])==q
            return [G[-1]]+G[:-1]+[(0,1)]
        G = intercalar(V,2,w,1,0,2*P,0)[::-1]
        s = len(A[0])//4
        H = sum(w[x]+w[y] for x,y in previa[:s])
        S = V[0,2]
        reservas = {}
        for u in range(len(S)+1):
            for J in combinations(S,u):
                reservas[sum(w[x]+w[y] for x,y in J)] = list(J)
        z = sorted(reservas)
        assert all(y-x<=2*D+4*P for x,y in zip(z,z[1:]))
        objetivo = z[bisect_left(z,H+4*P)]
        assert H+4*P<=objetivo<=H+w[1]
        U = reservas[objetivo]
        return U+G+[t for t in S if t not in U]+[(0,1)]

    secuencia = []
    impura = modo_final=='herencia'
    for i in reversed(range(n+1)):
        lista = ordenes[i-1] if i else T
        izq,der = [],[]
        for j,c in enumerate(lista):
            if i==0 and j==2 and opcion!='uniforme':
                W = final(secuencia[-1][1])
            else:
                if j==0:
                    E = inicios.get(i,[])
                elif i==0 and j==1 and modo_final=='subconjunto':
                    E = intercalar(V,c,w,i,0,2*desv[i],P,'mitad')
                else:
                    E = intercalar(V,c,w,i,0,2*max(desv[i:],default=0),0)
                    if j%2==0:
                        E.reverse()
                evaluar_banda(i,c,E,j==0,j%2==1)
                W = izq+E+der
            secuencia.append((c,W))
            if j%2==0:
                der = [(c,)]+der
            else:
                izq.append((c,))

    activos = set()
    por_centro = {v:[] for v in range(len(w))}
    for t in L:
        for p in t:
            por_centro[p].append(tuple(sorted(set(t)-{p})))
    anterior = [0]
    peso = 0
    total = sum(w)
    P = []
    for c,W in secuencia:
        assert sorted(i for t in W for i in t)==sorted(activos)
        assert sorted(tuple(sorted(t)) for t in W if len(t)==2)==sorted(
            t for t in por_centro[c] if set(t)<=activos)
        cortes = list(accumulate((sum(w[x] for x in v) for v in W),initial=0))
        D = cortes[-1]
        if impura and c==2:
            # La esquina heredada ya pertenece a P, con mayor altura.
            L0 = cortes[-2]
            assert anterior[-2]==L0
            cortes = [0]+[peso+x for x in cortes[:-2]]+[D]
            assert cortes[-2]<L0 and L0+peso<D
            for t in anterior[1:-1]:
                assert t==L0 or any(t<=x<=t+peso for x in cortes[1:-1])
        else:
            assert all(cortes[bisect_left(cortes,t)]<=t+peso for t in anterior)
        P.extend((t,D-t,total-D) for t in cortes[1:-1])
        anterior = cortes
        peso = w[c]
        activos.add(c)
    revisar_serie(w,L,P)
    stats[modo] += 1
    stats['sitios'] += len(P)


def ejecutar():
    rng = Random(3025)
    stats = Counter()
    for modo in ['circular','binario','residuos']:
        for n in range(1,5):
            for opcion in ['constante','recta','uniforme','rotación','frontera']:
                for _ in range(3):
                    caso(rng,[4*2**i for i in range(n)],modo,3,opcion,stats)
    for _ in range(36):
        k = rng.randint(1,7)
        t = 4*((k+4)//4)
        caso(rng,[t,2*t+4,4*t+8],'circular',k,'uniforme',stats)
    print('Control de bandas',sorted(stats.items()))
    stats.clear()
    for modo in ['circular','binario','residuos']:
        for n in range(2,6):
            for opcion in ['igualdad','razón']:
                caso(rng,[4*2**i for i in range(n)],modo,3,opcion,stats)
    print('Extremos',sorted(stats.items()))


if __name__=='__main__':
    ejecutar()
