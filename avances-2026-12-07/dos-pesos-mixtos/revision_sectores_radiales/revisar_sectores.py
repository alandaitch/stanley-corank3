"""Revisión independiente por conos y comparación directa de ideales."""
from functools import cache
from itertools import permutations
from math import comb

I = range(3)


@cache
def delta(d):
    return tuple((x,y,d-x-y) for x in range(d+1) for y in range(d-x+1))


@cache
def hasta(d):
    return tuple(u for k in range(d+1) for u in delta(k))


def domina(t,u):
    return t[0]>=u[0] and t[1]>=u[1] and t[2]>=u[2]


def corre(t,i,h=1):
    a = list(t)
    a[i] += h
    return tuple(a)


def obliga(t,u,i):
    return all(t[j]>=u[j] for j in I if j!=i)


def firmas(d):
    # En grado fijo, ganar en t fuerza el mismo color al bajar
    # solamente sus dos coordenadas rivales.
    S = {}
    def agrega(k):
        if k==len(delta(d)):
            yield dict(S)
            return
        u = delta(d)[k]
        for j in I:
            if all(j==i or not (obliga(t,u,i) or obliga(u,t,j))
                   for t,i in S.items()):
                S[u] = j
                yield from agrega(k+1)
                del S[u]
    yield from agrega(0)


def erosion(d,A,S,h):
    # Cada bit de un conjunto de requisitos representa un punto de
    # Delta_d fuera del cono principal que debe estar ausente arriba.
    T = [t for t in delta(d) if not domina(t,A)]
    sitio = {t:1<<j for j,t in enumerate(T)}
    origen = {corre(t,S[t],h):sitio[t] for t in T}
    assert len(origen)==len(T) and all(not domina(v,A) for v in origen)
    predicho = {}
    mixtos = set()
    ultimos = set()
    for u in hasta(d):
        if domina(u,A):
            continue
        U = [t for t in T if domina(t,u)]
        req = sum(sitio[t] for t in U)
        assert req
        colores = {S[t] for t in U}
        if len(colores)==1:
            i, = colores
            v = corre(u,i,h)
            assert v not in predicho and not domina(v,A)
            predicho[v] = req
        else:
            mixtos.add(req)
            if sum(u)==d-1:
                ultimos.add(req)
    assert all(any(q&p==p for p in ultimos) for q in mixtos)
    # En el nuevo grado uso la definición de cierre por divisores,
    # sin exigir que los colores del cono sean iguales.
    real = {}
    borde = [v for v in delta(d+h) if not domina(v,A)]
    for v in hasta(d+h):
        if domina(v,A):
            continue
        V = [z for z in borde if domina(z,v)]
        assert V
        if all(z in origen for z in V):
            real[v] = sum(origen[z] for z in V)
    assert real==predicho
    return 1<<len(T)


@cache
def digito(n,j):
    # Bit r encendido si la posición j está en el subconjunto r.
    p = 1<<j
    mascara = (1<<p)-1
    return (mascara<<p) * (((1<<(1<<n))-1)//((1<<(2*p))-1))


def cierre(top):
    d = sum(next(iter(top)))
    M = dict(top)
    for k in range(d-1,-1,-1):
        for u in delta(k):
            M[u] = M[corre(u,0)] | M[corre(u,1)] | M[corre(u,2)]
    return M


def color(t,A,orden):
    return max(orden,key=lambda i:t[i]-A[i])


def inflado(d,A,orden):
    # Todos los conjuntos superiores F son simultáneos. Cada bit de
    # las máscaras siguientes corresponde a una elección de F.
    T = [t for t in delta(d) if not domina(t,A)]
    n = len(T)
    U = (1<<(1<<n))-1
    s = {t:color(t,A,orden) for t in hasta(d+1)}
    psi = {t:corre(t,s[t]) for t in s}
    F = {t:digito(n,j) for j,t in enumerate(T)}
    G = cierre({t:U^F.get(t,U) for t in delta(d)})
    nuevo = {t:(0 if domina(t,A) else U) for t in delta(d+1)}
    for t in F:
        assert nuevo[psi[t]]==U
        nuevo[psi[t]] ^= F[t]
    G1 = cierre(nuevo)
    inflado = {t:0 for t in delta(d+2)}
    for t in nuevo:
        inflado[psi[t]] = nuevo[t]
    G2 = cierre(inflado)
    # Coherencia por todos los conos de los grados previos.
    valido = U
    for u in hasta(d-1):
        if len({s[t] for t in T if domina(t,u)})>1:
            valido &= G[u]
    # C1 directo. Ausencias de una imagen en el segundo inflado.
    fallo = 0
    for v,mascara in G1.items():
        fallo |= mascara & ~G2[psi[v]]
    # Testigo de color en grado d+1.
    local = 0
    for u in T:
        testigo = 0
        for i in I:
            v = corre(u,i)
            if s[v]==s[u]:
                testigo |= nuevo[v]
        local |= F[u] & G1[u] & ~testigo
    # Lista de hasta tres posiciones exteriores adyacentes al cono.
    prohibido = 0
    n0 = d-sum(A)
    for k in I:
        if A[k]==0:
            continue
        j,i = [l for l in orden if l!=k]
        v = list(A)
        v[k] -= 1
        v[j] += (n0+1)//2
        v[i] += (n0+2)//2
        prohibido |= F[tuple(v)]
    assert valido&fallo == valido&local == valido&prohibido
    return 1<<n,valido.bit_count(),(fallo&valido).bit_count()


def prueba():
    for d in range(4):
        firmas_d = casos = total = 0
        for S in firmas(d):
            firmas_d += 1
            for A in hasta(d):
                if all(t[i]>=A[i] for t,i in S.items()):
                    casos += 1
                    for h in (1,2,4):
                        total += erosion(d,A,S,h)
        print("erosion",d,"firmas",firmas_d,"pares",casos,"conjuntos con h",total)
    for d in range(5):
        casos = validos = fallos = 0
        for A in hasta(d):
            for p in permutations(I):
                n,v,f = inflado(d,A,p)
                casos += n
                validos += v
                fallos += f
        print("inflado",d,"casos",casos,"coherentes",validos,"fallos C1",fallos)


def perfil(T):
    d = sum(next(iter(T)))
    return [sum(any(domina(t,u) for t in T) for u in delta(j)) for j in range(d+1)]


def dos_rectas(r,s,h):
    # Dos rectas simples se cortan en un punto, luego se inserta
    # en la primera una clase de masa h, h=0 significa borrarla.
    D = r+s-1
    rectas = [r+h,s]+[2]*((r-1)*(s-1))
    if h:
        rectas += [1+h]*(s-1)
    def B(j):
        return 0 if j<0 else comb(j+2,2)
    return [B(j)-sum(B(j+l-D-h) for l in rectas)+(s-1)*B(j-D) for j in range(D+h-2)]


def comprueba(r,s,A,B,h):
    d = r+s-4
    psi = lambda t,k: corre(t,color(t,A,(1,0,2)),k)
    T = {t for t in delta(d) if not domina(t,A) and not domina(t,B)}
    assert perfil(T)==dos_rectas(r,s,0)
    Z = {t for t in delta(d+1) if not domina(t,A)}
    Z -= {psi(t,1) for t in delta(d) if domina(t,B)}
    assert perfil(Z)==dos_rectas(r,s,1)
    final = {psi(t,h-1) for t in Z}
    return perfil(final),dos_rectas(r,s,h)


def familias():
    casos = 0
    for r in range(3,8):
        for s in range(3,r+2):
            for h in (2,3,5):
                G,H = comprueba(r,s,(s-1,0,0),(0,r-1,0),h)
                assert G==H
                casos += 1
    print("dos rectas con inflado correcto",casos)
    G,H = comprueba(3,3,(0,1,1),(1,1,0),2)
    assert G!=H
    print("dos ternas, h=2, obtenido",G,"pedido",H)


if __name__=='__main__':
    assert __debug__
    prueba()
    familias()
