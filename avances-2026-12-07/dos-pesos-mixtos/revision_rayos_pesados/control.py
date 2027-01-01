"""Construcción independiente de los sitios y suma del numerador por regiones."""
from collections import Counter, defaultdict
from functools import cache
from itertools import accumulate, product


def numerador(S):
    """En cada tramo de z, unir los rectángulos visibles de xy."""
    marcas = defaultdict(set)
    for x,y,z in S:
        marcas[z].add((x,y))
    alturas = sorted(marcas, reverse=True)+[0]
    visibles = []
    num = Counter()
    for t,u in zip(alturas,alturas[1:]):
        frente = []
        previo = 0
        for x,y in sorted(visibles+list(marcas[t]), reverse=True):
            if y <= previo:
                continue
            frente.append((x,y))
            for j,c in [(u+previo,1),(u+y,-1),(t+previo,-1),(t+y,1)]:
                num[j] += c
                num[j+x] -= c
            previo = y
        visibles = frente
    return {i:j for i,j in num.items() if j}


def matroide(pesos,rectas):
    D = sum(pesos)
    num = Counter({0:1,D:-1+len(pesos)})
    for a in pesos:
        num[D-a] -= 1
    for L in rectas:
        num[D-sum(L)] -= 1
        num[D] -= len(L)-1
        for a in L:
            num[D-a] += 1
    return {i:j for i,j in num.items() if j}


@cache
def base(q,b):
    m = q*b
    meta = Counter({j:b for j in range(1,q)})
    meta.update({j:q*q for j in range(1,b)})
    pendientes = meta.copy()
    bandas = Counter()
    techos = {}
    for x in range(1,m):
        h = (m-x)//q*q
        techos[x] = {m-x,h,*range(0,h+1,b)}
        if h<m-x:
            pendientes[m-x-h] -= 1
        if h%b:
            pendientes[h%b] -= 1
        for t in range(h//b):
            bandas[t] += 1
    finales = {}
    for k in range(1,b-1):
        t,r = divmod(k*q,b)
        if r:
            assert t in bandas and t not in finales and t>0
            finales[t] = list(range(b-1,r,-1))
    plan = {}
    libres = {}
    for t,L in bandas.items():
        fin = finales.get(t,[])
        if not t:
            fila = [max(1,(-x)%b) for x in range(1,L+1)]
        elif len(fin)+b-1>L:
            fila = [b-1]*(L-len(fin))+fin
        else:
            fila = list(range(b-1,0,-1))+fin
            libres[t] = L-len(fila)
        for a in fila:
            pendientes[a] -= 1
            pendientes[b-a] -= 1
        plan[t] = fila
    cola = []
    for a in range(1,b//2+1):
        assert pendientes[a]==pendientes[b-a] and pendientes[a]>=0
        if 2*a==b:
            assert pendientes[a]%2==0
        rep = pendientes[a]//(1+(2*a==b))
        cola.extend(a if i%2 else b-a for i in range(rep))
    assert len(cola)==sum(libres.values())
    for t in sorted(libres,reverse=True):
        ext = Counter(cola.pop() for _ in range(libres[t]))
        pref = [a for a in range(b-1,0,-1) for _ in range(ext[a]+1)]
        plan[t] = pref+finales.get(t,[])
    for t,fila in plan.items():
        assert len(fila)==bandas[t]
        for x,a in enumerate(fila,1):
            techos[x].add(t*b+a)
    S = set()
    cuenta = Counter()
    anterior = None
    for x in range(1,m):
        columna = []
        alturas = sorted(techos[x])
        for l,z in zip(alturas,alturas[1:]):
            cuenta[z-l] += 1
            columna.extend([x+z]*(z-l))
            y = m-x-z
            if y:
                assert x+(-x)%q+z<=m and x+(-x)%b+y<=m
                if q%b<=1:
                    assert z+(-z)%b+y<=m
                S.add((x,y,z))
        if anterior is not None:
            assert all(i<=j for i,j in zip(anterior,columna))
        anterior = columna
    assert meta==cuenta
    if q<=12:
        assert numerador(S)==matroide([1]*m,[[1]*q]*b+[[1]*b]*(q*q))
    return S


def campo(q):
    if q==4:
        tabla = ((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))
        return lambda x,u,v:tabla[x][u]^v
    assert q in (3,5,7)
    return lambda x,u,v:(x*u+v)%q


def plano(q,b,modo,c):
    puntos = range(q)
    R = range(q+1)
    m = q*b
    peso = {(i,j):1 for i in R for j in puntos}
    D = b
    orden = {}
    for i in range(q,b-1,-1):
        orden[i] = [(i,(i*i+j+1)%q) for j in puntos]
        M = 3*D
        otros = [D+int(j%2==0) for j in range(1,q)]
        if modo==1:
            M = (q-1)*D
            otros = [1]*(q-1) if i==q-1 else [M-int(j%2) for j in range(1,q)]
        if modo==2:
            M = D
            otros = [D]*(q-1)
        if modo==3:
            if i==q:
                M = 2*D
                otros = [D]*(q-1)
            elif i==q-1:
                otros = [1]*(q-1)
        if modo==4 and i>b:
            M = 2*D
            otros = [D]*(q-1) if i==b+1 else [M]*(q-1)
        if modo==4 and i==b:
            otros = [1 if i>=q-1 else D]*(q-1)
            M = max(otros)
        assert M>=max(otros) and min(otros)>0
        constantes = all(len({peso[p] for p in orden[h]}) == 1 for h in range(i+1,q+1))
        assert i>=q-1 or constantes or min(otros)>=D
        assert (i==b or M>=D+max(otros) or M>=(q-1)*D or
                (constantes and all(v%D==0 for v in [M]+otros)))
        peso.update(zip(orden[i],[M]+otros))
        D += M

    rectas = [{(i,j) for j in puntos} for i in R]
    f = campo(q)
    for u,v in product(puntos,repeat=2):
        rectas.append({(x,f(x,u,v)) for x in puntos}|{(q,u)})
    assert all(len(X&Y)==int(j>q) for j,X in enumerate(rectas) for Y in rectas[:j])
    lista = [[peso[p] for p in L]+([c] if c and j<=q else [])
             for j,L in enumerate(rectas)]
    meta = matroide(list(peso.values())+([c] if c else []),lista)
    vivos = dict(peso)
    escaleras = []
    for i in range(b,q+1):
        for j,p in enumerate(orden[i]):
            w = vivos.pop(p)
            grupos = [(sum(vivos.get(u,0) for u in L),L) for L in rectas[q+1:] if p in L]
            if j==0 or i==q-1:
                grupos.sort(key=lambda e:-e[0])
            if j==q-1 and i<q:
                grupos.sort(key=lambda e:orden[i+1][0] not in e[1])
            masas = [g[0] for g in grupos]
            radial = c+sum(vivos.get(u,0) for u in rectas[i])
            if radial:
                masas.append(radial)
            assert sum(masas)==sum(vivos.values())+c
            escaleras.append((w,list(accumulate(masas))[:-1]))
    S = {(y+c,x,z) for x,y,z in base(q,b)}
    if c:
        S.update((c,m-j*q,j*q) for j in range(1,b))
    n = m+c
    for w,cortes in reversed(escaleras):
        assert all(any(x<=n-s and y<=s for s in cortes) for x,y,z in S)
        S = {(x,y,z+w) for x,y,z in S}|{(n-s,s,w) for s in cortes}
        n += w
    assert {sum(p) for p in S}=={n}
    assert numerador(S)==meta
    return len(S)


if __name__=="__main__":
    assert __debug__
    casos = suma = 0
    for q in range(3,26):
        for b in range(2,q+1):
            suma += len(base(q,b))
            casos += 1
            if q>7:
                base.cache_clear()
    print("Bases. Casos y sitios",casos,suma)
    for q in (3,4,5,7):
        valores = [plano(q,b,i,c) for b in range(2,q+1)
                   for i in range(5) for c in (0,1,q+2)]
        print("Plano. Orden, casos y sitios",q,len(valores),sum(valores))
