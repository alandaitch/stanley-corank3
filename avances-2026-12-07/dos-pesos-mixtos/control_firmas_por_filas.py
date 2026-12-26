"""Búsqueda de firmas por filas para centros fijos. Python 3.10 o posterior."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product

EJES = range(3)


@cache
def capa(d):
    return frozenset((x,d-x-z,z) for z in range(d+1) for x in range(d-z+1))


@cache
def mueve(t,i,k=1):
    return tuple(u+(k if j==i else 0) for j,u in enumerate(t))


@cache
def subir(u):
    return tuple(mueve(u,i) for i in EJES)


@cache
def bajar(u):
    return tuple((i,mueve(u,i,-1)) for i in EJES if u[i])


def datos(top,centros):
    d = sum(next(iter(top)))
    assert set(top)<=capa(d)
    F = capa(d)-set(top)
    F0 = capa(d-1)-{u for t in top for _,u in bajar(t)}
    for v in centros:
        assert min(v)>=0 and 1<=sum(v)<=d+1
        assert all(any(x>y for x,y in zip(v,t)) for t in top)
    for a,b in combinations(centros,2):
        assert sum(map(max,a,b))>=d+2
    C = {t for l in range(d-1,d+2) for t in capa(l)
         if any(all(x<=y for x,y in zip(v,t)) for v in centros)}
    return d,F,F0,C


def buscar(top,centros,libre=True):
    """Devuelve firmas en la capa exterior previa y en los máximos nuevos.

    Entrada en exponentes. Un centro por rayo no unitario.
    Con libre=False basta peso uno y no se usan los colores de la segunda firma.
    """
    d,F,F0,C = datos(top,centros)
    A = F-C
    B = F0-C
    filas = [tuple((x,d-z-x,z) for x in range(d-z+1)) for z in range(d+1)]
    grandes = [tuple((x,d+1-z-x,z) for x in range(d+2-z)) for z in range(d+2)]
    requisitos = [[] for _ in filas]
    for u in A:
        requisitos[u[2]].append((u,{i for i,v in bajar(u) if v in B}))
    candidatos = []
    for z,R in enumerate(filas):
        ancho = len(R)
        ext = [x for x,v in enumerate(R) if v not in C]
        casos = []
        for a in range(len(ext)+1):
            for b in range(a,len(ext)+1):
                L = [-1]*ancho
                for j,x in enumerate(ext):
                    L[x] = 1 if j<a else 2 if j<b else 0
                if any(mueve(R[x],L[x]) in C for x in ext):
                    continue
                casos.append(tuple(L))
        candidatos.append(casos)

    def vecinas(z,P,Q):
        # P en z-1, Q en z. Transferencias entre filas y coherencia.
        for x,i in enumerate(Q):
            if i<0:
                continue
            if i==0 and P[x+1]!=0 or i==1 and P[x]!=1:
                return False
            if i!=2 and (P[x]==2 or P[x+1]==2):
                return False
        for x,u in enumerate(filas[z-1][:-1]):
            if mueve(u,1,-1) in B:
                if len({P[x],P[x+1],Q[x]}-{-1})!=1:
                    return False
        return True

    redes = [{():candidatos[0]}]
    for z in range(1,d+1):
        redes.append({p:[q for q in candidatos[z] if vecinas(z,p,q)]
                      for p in candidatos[z-1]})
    redes.append({p:[()] for p in candidatos[d]})

    for bits in range(8 if libre else 1):
        @cache
        def superior(z,P,Q):
            # z de la cara superior, P y Q filas inferiores z-1 y z.
            U = []
            for v in grandes[z]:
                if v in C:
                    U.append(-1)
                    continue
                pares = [(j,(P if j==2 else Q)[u[0]],u) for j,u in bajar(v)]
                if any(j==i and u in F for j,i,u in pares):
                    U.append(-1)
                elif not libre:
                    U.append(0)
                elif len(pares)==1:
                    U.append(pares[0][1])
                else:
                    opciones = [i for i in EJES if all(i==j or i==h
                                                      for j,h,u in pares)]
                    if not opciones:
                        return None
                    if len(opciones)==1:
                        U.append(opciones[0])
                    else:
                        lado = v.index(0)
                        U.append(opciones[(bits>>lado)&1])
            return tuple(U)

        padres = {}
        estados = {((),q) for q in candidatos[0]}
        for z in range(d+1):
            siguientes = set()
            for P,Q in sorted(estados):
                U = superior(z,P,Q)
                if U is None:
                    continue
                for R in redes[z+1][Q]:
                    if (Q,R) in siguientes:
                        continue
                    V = superior(z+1,Q,R)
                    if V is None:
                        continue
                    for (x,y,h),omitibles in requisitos[z]:
                        i = Q[x]
                        # Si v-e_i es ausencia exterior anterior, v falta por cierre.
                        if i in omitibles:
                            continue
                        if (i if libre else 0) not in (U[x],U[x+1],V[x]):
                            break
                    else:
                        siguientes.add((Q,R))
                        padres[z,Q,R] = P
            estados = siguientes
            if not estados:
                break
        if estados:
            Q,R = min(estados)
            filas_elegidas = [R,Q]
            for z in reversed(range(d+1)):
                P = padres[z,Q,R]
                filas_elegidas.append(P)
                R,Q = Q,P
            filas_elegidas.reverse()
            firma = {}
            sup = {}
            for z,R in enumerate(grandes):
                P,Q = filas_elegidas[z:z+2]
                if z<=d:
                    firma.update((t,i) for t,i in zip(filas[z],Q) if i!=-1)
                sup.update((t,i) for t,i in zip(R,superior(z,P,Q)) if i!=-1)
            return firma,sup
    return None


def serie(top):
    U = set(top)
    H = Counter()
    while U:
        H[sum(next(iter(U)))] = len(U)
        U = {u for t in U for _,u in bajar(t)}
    return H


def verificar(top,centros,sol,libre):
    firma,sup = sol
    d,F,F0,C = datos(top,centros)
    assert firma.keys()==capa(d)-C
    for t,i in firma.items():
        assert mueve(t,i) not in C
        assert all(h==i for u,h in firma.items() if
                   all(u[j]<=t[j] for j in EJES if j!=i))
    for u in F0-C:
        assert len({firma[t] for t in subir(u) if t not in C})==1
    K = (C&capa(d+1)) | {mueve(t,firma[t]) for t in F-C}
    assert sup.keys()==capa(d+1)-K
    if libre:
        for t,i in sup.items():
            assert all(j==i or firma[u]==i for j,u in bajar(t))
        assert all(any(sup.get(v)==firma[t] for v in subir(t))
                   for t in F-C if not set(subir(t))<=K)
    H = serie(top)
    R = [l+1-sum(max(l+1-sum(a),0) for a in centros) for l in range(d+2)]
    for w in ((1,2,4) if libre else (1,)):
        esperado = Counter({j+w:s for j,s in H.items()})
        for j,s in enumerate(R):
            for k in range(w):
                esperado[j+k] += s
        real = serie(mueve(t,i,w-1) for t,i in sup.items())
        assert real==esperado


def centros_posibles(D):
    for r in range(2,D):
        for a in sorted(capa(D-r)):
            yield (a,)
    for r in range(2,D//2+1):
        for s in range(r,D-r+1):
            for a,b in product(sorted(capa(D-r)),sorted(capa(D-s))):
                if (r!=s or a<b) and sum(map(max,a,b))>=D-1:
                    yield (a,b)
    yield ()


def control():
    for d in range(3):
        n = uno = libre = 0
        for j in range(1,len(capa(d))+1):
            for T in combinations(sorted(capa(d)),j):
                for A in centros_posibles(d+3):
                    if any(all(i<=k for i,k in zip(a,t)) for a in A for t in T):
                        continue
                    n += 1
                    s = buscar(T,A,False)
                    h = buscar(T,A,True)
                    if s:
                        uno += 1
                        verificar(T,A,s,False)
                    if h:
                        assert s
                        libre += 1
                        verificar(T,A,h,True)
        print("Grado, consultas, peso uno, peso libre",d,n,uno,libre)


def ejemplo():
    a=(2,2,2)
    centros=(a,)
    gamma=set(permutations((3,3,1)))
    F = ({p for p in capa(8) if min(p)>=2} |
         {t for u in gamma for t in subir(u)} | set(permutations((8,0,0))))
    T = capa(8)-F
    d,F,F0,C = datos(T,centros)
    assert F0-C==gamma
    assert serie(T)==Counter(dict(enumerate((1,3,6,10,15,21,27,30,30))))
    def queda(firma):
        K = (C&capa(d+1)) | {mueve(t,firma[t]) for t in F-C}
        return capa(d+1)-K
    signo = lambda v:0 if v[0]>=2 else 1
    f = {t:signo(t) for t in capa(d)-C}
    h = {t:signo(t) for t in queda(f)}
    verificar(T,centros,(f,h),True)
    sol = buscar(T,centros)
    assert sol
    verificar(T,centros,sol,True)
    cuentas = [0]*5
    for i,j,k in permutations(EJES):
        for p,q in product(range(d+2),repeat=2):
            delta = [0]*3
            delta[i],delta[j]=p+q,q
            for prioridad in permutations(EJES):
                cuentas[0]+=1
                f = {v:max(EJES,key=lambda i:(v[i]+delta[i],prioridad[i]))
                     for v in capa(d)-C}
                if any(mueve(v,h) in C for v,h in f.items()):
                    continue
                cuentas[1]+=1
                U = queda(f)
                if len({u for v in U for _,u in bajar(v)})!=36:
                    continue
                cuentas[2]+=1
                assert all(len({f[t] for t in subir(u) if t in f})==1 for u in gamma)
                cuentas[3]+=1
                if all(any(all(j==f[u] or f[t]==f[u] for j,t in bajar(v))
                           for v in U.intersection(subir(u)))
                       for u in F-C if U.intersection(subir(u))):
                    cuentas[4]+=1
    assert cuentas[4]==0
    print("Ejemplo. Argmax, sin entrada, cuenta, coherencia, soporte",cuentas)


if __name__=='__main__':
    assert __debug__
    control()
    ejemplo()
