"""Construcción por medias y control directo de las distancias hacia el noreste."""
from collections import Counter
from itertools import accumulate
from math import comb
from random import Random


def marcas(ancho, cantidades):
    masa = sum(j * c for j, c in cantidades.items())
    assert masa and masa % ancho == 0
    alto = masa // ancho
    mayor = max(cantidades)
    assert all(cantidades[j] >= alto for j in range(1, mayor + 1))
    longitudes = sorted(cantidades.elements())
    longitudes = [0] * (-len(longitudes) % alto) + longitudes
    tandas = [longitudes[i:i+alto] for i in range(0,len(longitudes),alto)]
    sumas = [sum(tanda) for tanda in tandas]
    assert all(tanda[-1] - tanda[0] <= 1 for tanda in tandas)
    assert sumas[0] <= alto
    assert all(v-u<=alto for u,v in zip(sumas,sumas[1:]))
    objetivo = (ancho//2+1)*alto
    elegidas = set()
    for i in reversed(range(len(tandas))):
        if sumas[i]<=objetivo:
            objetivo -= sumas[i]
            elegidas.add(i)
    assert 0<=objetivo<=alto
    orden = sorted(range(len(tandas)),key=lambda i:i not in elegidas)
    prefijos = list(accumulate(sumas[i] for i in orden))
    filas = []
    for j in range(alto-1,-1,-1):
        marcas = {(s-j+alto-1)//alto for s in prefijos}
        filas.append(sorted(marcas-{0}))
    return filas


def contrastar(ancho, cantidades):
    filas = marcas(ancho,cantidades)
    r = ancho//2
    assert r in filas[0] or r+1 in filas[0]
    obtenidas=Counter()
    arriba=[3*ancho]*ancho
    for fila in filas:
        bordes={c-1 for c in fila}
        distancias=[3*ancho]*(ancho+1)
        for x in reversed(range(ancho)):
            distancias[x] = 0 if x in bordes else 1+min(arriba[x],distancias[x+1])
        obtenidas.update(distancias[:-1])
        arriba=distancias[:-1]
    esperado={j:sum(c for k,c in cantidades.items() if j<k) for j in range(max(cantidades))}
    assert obtenidas==esperado
    return ancho*len(filas)


def frobenius(primo):
    q=primo**2
    puntos=[(u,v) for u in range(primo) for v in range(primo)]
    cuadrados={u*u%primo for u in range(primo)}
    D=next(n for n in range(1,primo) if n not in cuadrados)
    tipos=Counter()
    for a,b in puntos:
        cortes=Counter((((1-a)*u-D*b*v)%primo,(-(1+a)*v-b*u)%primo) for u,v in puntos)
        despl=int((a,b)==(0,0))
        tipos.update({hits+despl:n for hits,n in Counter(cortes.values()).items()})
        tipos[despl]+=q-len(cortes)
    assert tipos=={0:q*q-primo*(primo+1)-q-tipos[1],1:tipos[1],2:q,primo:primo*(primo+1)}
    assert sum(comb(t,2)*c for t,c in tipos.items())==comb(q+1,2)
    residuo=Counter({j:sum(c for t,c in tipos.items() if t>j) for j in range(1,primo)})
    assert sum(c*j for j,c in residuo.items())==q*(q+1)//2
    return tipos,contrastar(q,residuo)


def main():
    rng=Random(765433);casos=0;total=0
    for _ in range(800):
        J=rng.randrange(1,16);h=rng.randrange(1,36)
        c=Counter({k:h+rng.randrange(3*h) for k in range(1,J+1)})
        masa=sum(k*v for k,v in c.items());c[1]+=(-masa)%h
        ancho=sum(k*v for k,v in c.items())//h
        if ancho%2==0:c[1]+=h;ancho+=1
        total+=contrastar(ancho,c);casos+=1
    print('Perfiles aritméticos',casos,'distancias',total)
    for p in (3,5,7,11,13,17):
        tipos,area=frobenius(p)
        print('GF('+str(p*p)+'), fibras',dict(sorted(tipos.items())),'sitios residuales',area)
if __name__=='__main__':main()
