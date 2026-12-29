"""Controles de TRES_UNITARIOS_COLINEALES.md, sin dependencias externas."""

from collections import Counter
from itertools import accumulate
from math import comb
from platform import python_version


ramas, caras = Counter(), Counter()


def particiones(z, maximo):
    if not z:
        yield ()
    for a in range(1, min(z, maximo)+1):
        for resto in particiones(z-a, a):
            yield (a, *resto)


def cortas(z):
    return [2]*(z//2) + [1]*(z%2)


def redistribucion(s, largas, C, T):
    """Devuelve U,V,W con el orden de subdivisión de las partes de V."""
    q = sum(largas)-s
    delta = sum(k-3 for k in largas)
    m = s-q-delta
    assert m >= C and T == q+2*(m+delta-C)
    b = []
    if q <= 0:
        if s % 2 and T < 2:
            impares = [k for k in largas if k%2]
            b = [impares[0]]
            if not T:
                assert len(impares) >= 3
                resto = list(largas)
                for a in impares[:2]:
                    resto.remove(a)
                ramas["dos impares"] += 1
                i,j = impares[:2]
                return (resto+cortas(s-sum(resto)), [i]+cortas(s-i),
                        [j]+cortas(s-j))
            ramas["un impar"] += 1
        else:
            ramas["todas en U"] += 1
    elif m == 1 and not delta:
        j = len(largas)//2
        assert s == 3*j+2 and C <= 1
        ramas["dos filas iguales"] += 1
        return [3]+[2]*C+[1]*(s-3-2*C), [3]*j+[1]*2, [3]*j+[1]*2
    elif q == T and q <= 2 and not s%2:
        if q == 1:
            ramas["tres divisible"] += 1
            return ([3]*(len(largas)-3)+[2]*4, [3,3]+cortas(s-6),
                    [3,1]+cortas(s-4))
        ramas["tres compartido"] += 1
        return ([3]*(len(largas)-2)+[2]*2, [3,1]+cortas(s-4),
                [3,1]+cortas(s-4))
    else:
        if m >= 2:
            ramas["hasta alcanzar q"] += 1
            for a in largas:
                b.append(a)
                if sum(b) >= q:
                    break
        else:
            ramas["mitad m="+str(m)] += 1
            b = list(largas[:len(largas)//2])
    assert q <= sum(b) <= s
    resto = list(largas)
    for k in b:
        resto.remove(k)
    U = resto + cortas(s-sum(resto))
    V = b + cortas(s-sum(b))
    W = sum((cortas(k) for k in V), [])
    faltan = T - sum(L.count(1) for L in (U,V,W))
    assert faltan >= 0 and not faltan%2
    for fila in (U,W,V):
        while faltan and 2 in fila:
            i = fila.index(2)
            fila[i:i+1] = [1,1]
            faltan -= 2
    assert not faltan
    return U,V,W


def ordenar(U,V,W,vertice):
    """Ordena las cortas antes, salvo en la excepción de un único lado."""
    bloques = []
    j = 0
    for k in V:
        final = j
        while sum(W[j:final]) < k:
            final += 1
            assert final <= len(W)
        assert sum(W[j:final]) == k
        bloques.append((k, W[j:final]))
        j = final
    assert j == len(W)
    U = sorted(U, reverse=vertice)
    bloques.sort(reverse=vertice)
    return U,[a for a,_ in bloques],sum((b for _,b in bloques), [])


def nucleo(s,g,U,V,W,libres):
    d = s+g
    if d <= 2 or d in U+V+W+libres:
        caras["núcleo vacío"] += 1
        return set(), U,V,W
    A = max(max(U)-2,0)
    B = max(max(V)-2,0)
    F = [k for k in W if k>=3] + list(libres)
    exceso = A+B+sum(k-2 for k in F) > d-2
    activos = int(A>0)+int(B>0)
    caras[("exceso " if exceso else "ordinario ")+str(activos)] += 1
    U,V,W = ordenar(U,V,W,exceso)
    prohibidos = []
    for i,fila in enumerate([U,V]):
        y = g
        for k in fila:
            if k>=3:
                prohibidos.append((0,y,d-y-k) if not i else (y,0,d-y-k))
            y += k
    if g>=3:
        prohibidos.append((0,0,d-g))
    if exceso:
        assert g<=1 and activos<=1
        if not activos:
            prohibidos.append((0,0,d-F.pop()))
        A=B=0
    x = A
    for k in F:
        prohibidos.append((x,d-k-x,0))
        x += k-2
    assert x<=d-2-B
    assert all(min(p)>=0 for p in prohibidos)
    M = set()
    for x in range(d-2):
        for y in range(d-2-x):
            z = d-3-x-y
            num = sum(a<=x and b<=y and c<=z for a,b,c in prohibidos)
            assert num <= 1
            if not num:
                M.add((2*x+1,2*y+1,2*z+1))
    return M,U,V,W


def verificar(s,g,largas,C,T,U,V,W,libres):
    d = s+g
    longitudes = sorted([g,*largas,*libres],reverse=True)
    if len(longitudes)>=2 and sum(longitudes[:2])>d+1:
        return False
    parejas = comb(d,2)-sum(comb(k,2) for k in longitudes)-C
    if parejas<0:
        return False
    pesos = [2*g+3]+[2*k+1 for k in largas]+[5]*C+[3]*T
    pesos += [2*k for k in libres]+[4]*parejas
    n=2*d+3
    h = []
    for i in range(n-2):
        h.append(comb(i+2,2)-sum(comb(max(i+2-n+w,0),2) for w in pesos))
    assert h[-3] >= (h[-4] if len(h)>3 else 0)
    M,U,V,W = nucleo(s,g,U,V,W,libres)
    for nu,P in enumerate([U,V,W]):
        base = 2*g+nu
        partes = ([base] if base else []) + [2*k for k in P]
        masa = sum(partes)
        assert masa == 2*d+nu
        cortes = list(accumulate(partes))[:-1]
        if nu:
            M = {(x,y+1,z) for x,y,z in M}
            M.update((a-1,0,masa-a-1) for a in cortes)
        else:
            M = {(x+1,y,z) for x,y,z in M}
            M.update((0,a-1,masa-a-1) for a in cortes)
    for grado in reversed(range(n-2)):
        assert len(M)==h[grado], (s,g,largas,C,T,U,V,W,libres,grado,len(M),h[grado])
        abajo = set()
        for x,y,z in M:
            assert x+y+z == grado and min(x,y,z)>=0
            if x:
                abajo.add((x-1,y,z))
            if y:
                abajo.add((x,y-1,z))
            if z:
                abajo.add((x,y,z-1))
        M = abajo
    return True


def perfiles(s):
    """Solo se necesitan las partes largas y la cantidad de pares."""
    def restantes(tope,masa,costo):
        for C in range(min(2*s-costo, (3*s-masa)//2)+1):
            yield (), C
        for k in range(3,min(tope,(2*s-costo+3)//2)+1):
            for L,C in restantes(k,masa+k,costo+2*k-3):
                yield (k,*L), C
    yield from restantes(s,0,0)


if __name__=='__main__':
    assert __debug__
    print("Python",python_version())
    total = 0
    for s in range(1,23):
        for L,C in perfiles(s):
            T = 3*s-sum(L)-2*C
            if T<0 or (s%2 and T+sum(k%2 for k in L)<3):
                continue
            U,V,W = redistribucion(s,L,C,T)
            assert sum(U)==sum(V)==sum(W)==s
            assert set(accumulate(V)) <= set(accumulate(W))
            assert sorted(U+V+W,reverse=True)==list(L)+[2]*C+[1]*T
            if s>8:
                continue
            for g in range(9-s):
                limite=(2*s-(g==0)-C-sum(2*k-3 for k in L))//2
                for z in range(limite+1):
                    for p in particiones(z,z):
                        total += verificar(s,g,L,C,T,U,V,W,[b+2 for b in p])
    print("Redistribuciones",sum(ramas.values()),dict(sorted(ramas.items())))
    print("Pruebas de divisores",total,dict(sorted(caras.items())))
