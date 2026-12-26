"""Recorrido de particiones por triángulos unitarios y máscaras de vértices."""
from itertools import product
from math import comb
from functools import lru_cache


def ternas(n):
    return [(i,j,n-i-j) for i in range(n+1) for j in range(n-i+1)]


def datos(n):
    sitios = ternas(n)
    areas = ternas(n-1)+ternas(n-2)
    areas.sort(key=lambda q: tuple(3*t+n-sum(q) for t in q))
    def bits(pos,fin):
        return sum(1<<j for j,x in enumerate(pos) if fin(x))
    lista=[[] for _ in areas]
    for M in range(n,0,-1):
        for b in ternas(n-M):
            for d in product(range(M),repeat=3):
                if sum(d)-min(d)>M:continue
                z=tuple(x+M-y for x,y in zip(b,d))
                c=bits(areas,lambda x: all(i<=r<j for i,r,j in zip(b,x,z)))
                assert c.bit_count()==M*M-sum(q*q for q in d)
                v=u=0
                for j,x in enumerate(sitios):
                    if not all(i<=r<=k for i,r,k in zip(b,x,z)):continue
                    a=sum(r==i for i,r in zip(b,x))
                    e=sum(r==i for i,r in zip(z,x))
                    if a+e>=2:v|=1<<j
                    elif e:u|=1<<j
                for j in range(len(lista)):
                    if c>>j&1:lista[j].append((c,v,u,(M,b,d)))
    return lista


def comprobar(n):
    opciones = datos(n)
    sitios = ternas(n)
    interior = sum(1<<j for j,p in enumerate(sitios) if min(p)>0)
    monomios = [q for i in range(n-2) for q in ternas(i)]
    todo = (1<<len(monomios))-1
    cajas = {}
    for t in opciones:
        for _, _, _, dato in t:
            M,b,d = dato
            p = tuple(x+M-y for x,y in zip(b,d))
            r = sum(1<<j for j,q in enumerate(monomios)
                    if all(x<=y<z for x,y,z in zip(b,q,p)))
            cajas[dato] = r
            for i in range(n-2):
                def val(largo):
                    return comb(max(0, i-n+largo+2), 2)
                assert val(M)-sum(val(x) for x in d) == sum(
                    1 for j,q in enumerate(monomios) if sum(q)==i and r>>j&1)
    div = [sum(1<<j for j,q in enumerate(monomios)
               if all(x<y for x,y in zip(q,s))) for s in sitios]
    conjuntos = set()
    perfiles = set()

    @lru_cache(None)
    def buscar(R,V,U,B):
        if not R:
            presentes = 0
            for j,t in enumerate(div):
                if V>>j&1:
                    presentes |= t
            assert B == todo^presentes
            conjuntos.add(V)
            perfiles.add(tuple(sum(1 for j,q in enumerate(monomios)
                               if sum(q)==i and presentes>>j&1) for i in range(n-2)))
            return 1
        k = (R&-R).bit_length()-1
        total = 0
        for c,v,u,dato in opciones[k]:
            if c&~R or v&U or u&V:
                continue
            assert not B&cajas[dato]
            total += buscar(R^c, V|(v&interior), U|u, B|cajas[dato])
        return total

    total = buscar((1<<n**2)-1,0,0,0)
    print(n,len(cajas),total,len(conjuntos),len(perfiles),flush=True)
    buscar.cache_clear()
    otros = {}
    s = [j for j,v in enumerate(sitios) if min(v)>0]
    for mask in range(1<<len(s)):
        v = [j for i,j in enumerate(s) if mask>>i&1]
        r = 0
        for j in v:
            r |= div[j]
        perfil = tuple(sum(1 for j,q in enumerate(monomios)
                           if sum(q)==i and r>>j&1) for i in range(n-2))
        if perfil not in perfiles:
            otros.setdefault(perfil,[sitios[j] for j in v])
    print("otros", sorted(otros.items()))


if __name__ == '__main__':
    assert __debug__
    for n in range(3,7):
        comprobar(n)
