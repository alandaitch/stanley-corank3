"""Control independiente por subconjuntos de esquinas y adjudicación de empates."""
from collections import Counter
from itertools import combinations, permutations, product


def depurar(perfil):
    return {x: y for x, y in perfil.items() if y}


def numerador(sitios):
    # Todos los subconjuntos de sitios, tras agregar por mínimos.
    capas = Counter()
    for p in sitios:
        actual = Counter({p: 1})
        for q, valor in capas.items():
            actual[tuple(min(i,j) for i,j in zip(p,q))] -= valor
        capas.update(actual)
        capas = Counter(depurar(capas))
    resultado = Counter()
    for p, valor in capas.items():
        for i in range(4):
            for lista in combinations(p,i):
                resultado[sum(lista)] += (-1)**i*valor
    return depurar(resultado)


def esquinas(n, piezas):
    return {(n-y-z,y,z) for _,y,_,z in piezas}


def balance(n, piezas):
    sitios = esquinas(n,piezas)
    assert len(sitios)==len(piezas)
    perfil = Counter()
    lados = set()
    for a,y,b,z in piezas:
        w, h = y-a, z-b
        perfil[w+h] += 1
        perfil[w] -= 1
        perfil[h] -= 1
        lados.update((w,h))
    visibles = sorted((y,z) for _,y,z in sitios
                      if not any(Y>=y and Z>=z and Y+Z>y+z for _,Y,Z in sitios))
    niveles = {n-y-z for y,z in visibles}
    for y,z in visibles:
        perfil[n-y-z] -= 1
    for (A,_),(_,B) in zip([(0,n)]+visibles,visibles+[(n,0)]):
        perfil[n-A-B] += 1
        ubicar(n-A-B, lados|niveles)
    for x,_,_ in sitios:
        ubicar(x, lados|niveles)
    real = numerador(sitios)
    assert real.pop(0)==1 and real.pop(n)==-len(sitios)
    assert depurar(perfil)=={n-d:-v for d,v in real.items()}
    permitido = {m for m,v in perfil.items() if v<0}
    for m in lados | set().union(*sitios):
        ubicar(m, permitido)


def ubicar(objetivo, generadores):
    if objetivo in generadores:
        return
    marcados = {0}
    cola = [0]
    for x in cola:
        for v in generadores:
            if x+v==objetivo:
                return
            if x+v<objetivo and x+v not in marcados:
                marcados.add(x+v)
                cola.append(x+v)
    raise AssertionError((objetivo, generadores))


def pequeno(n):
    sitio = [(y,z) for y in range(1,n-1) for z in range(1,n-y)]
    orden = sorted(sitio,key=lambda p:(sum(p),p))
    reticula = {(i,j):tuple((y,z) for y,z in orden if y>=i and z>=j) for i,j in sitio}
    casos = no_rectangulares = 0
    for mascara in range(1,1<<len(sitio)):
        elegidas = {p for k,p in enumerate(sitio) if mascara>>k&1}
        celdas, opciones = [], []
        for celda in sitio:
            posibles = [p for p in reticula[celda] if p in elegidas]
            if posibles:
                celdas.append(celda)
                opciones.append([p for p in posibles if sum(p)==sum(posibles[0])])
        for asignacion in product(*opciones):
            clases = {p:[] for p in elegidas}
            for celda,p in zip(celdas,asignacion):
                clases[p].append(celda)
            piezas = []
            for (y,z), puntos in clases.items():
                a = min(i for i,j in puntos)-1
                b = min(j for i,j in puntos)-1
                if (y-a)*(z-b)!=len(puntos):
                    no_rectangulares += 1
                    break
                piezas.append((a,y,b,z))
            else:
                casos += 1
                balance(n,piezas)
    print('n',n,'asignaciones',casos+no_rectangulares,'rectangulares',casos)


def geometria(n,piezas):
    # Malla de todos los extremos para verificar disjunción, inclusión y monotonía.
    xs = sorted({0,n}|{x for a,y,b,z in piezas for x in (a,y)})
    ys = sorted({0,n}|{x for a,y,b,z in piezas for x in (b,z)})
    etiquetas = {}
    for i,x in enumerate(xs[:-1]):
        for j,v in enumerate(ys[:-1]):
            recibe = [y+z for a,y,b,z in piezas if a<=x<y and b<=v<z]
            assert len(recibe)<=1
            assert bool(recibe)==any(x<y and v<z for a,y,b,z in piezas)
            e = recibe[0] if recibe else n
            assert e>=etiquetas.get((i-1,j),0) and e>=etiquetas.get((i,j-1),0)
            etiquetas[i,j] = e
    assert all(0<=a<y and 0<=b<z and y+z<n for a,y,b,z in piezas)


def construir(a,modo):
    s = len(a)
    n = sum(a)
    pref = [sum(a[:i]) for i in range(s+1)]
    if modo=='uniforme':
        return [(pref[i],pref[i+1],n-pref[j+1],n-pref[j])
                for i in range(s) for j in range(i+2,s)]
    if modo=='recta':
        return [(pref[i],pref[i+1],0,pref[-2]-pref[i+1]) for i in range(s-2)]
    assert modo=='herencia' and s==4 and a[2]<=min(a[:2])
    return [(0,a[0],0,a[1]),(0,a[2],a[1],a[0]+a[1]),(a[0],a[0]+a[1],0,a[2])]


def descender(a,modo):
    d = 8*sum(a)*(1<<len(a))
    b = tuple(d*x+(1<<len(a))-(1<<i) for i,x in enumerate(a))
    piezas = construir(b,modo)
    reducidas = [tuple(x//d for x in p) for p in piezas]
    assert reducidas==construir(a,modo)
    for w,p in ((a,reducidas),(b,piezas)):
        n = sum(w)
        geometria(n,p)
        balance(n,p)
        obtenido = numerador(esquinas(n,p))
        esperado = Counter({0:1,n:-len(p)})
        s = len(w)
        lineas = list(combinations(range(s),2))
        if modo=='recta':
            lineas = [tuple(range(s-1))]+[(i,s-1) for i in range(s-1)]
        for L in lineas:
            esperado[n-sum(w[i] for i in L)] -= 1
        for i,t in enumerate(w):
            esperado[n-t] += sum(i in L for L in lineas)-1
        assert depurar(esperado)==obtenido


def ciclo(w, unicos):
    A,B,C,D,X = w
    if not (C<D and X<B<X+D):
        return 0
    n = sum(w)
    piezas = [(A+B,A+B+C,0,D), (A,A+B,C,C+D),
              (0,A,C,C+D+X), (0,A+B,0,C)]
    geometria(n,piezas)
    sitios = esquinas(n,piezas)
    balance(n,piezas)
    lineas = [(0,1,2),(0,3,4),(1,3),(1,4),(2,3),(2,4)]
    esperado = Counter({0:1,n:-4})
    for L in lineas:
        esperado[n-sum(w[i] for i in L)] -= 1
    for i,t in enumerate(w):
        esperado[n-t] += sum(i in L for L in lineas)-1
    assert numerador(sitios)==depurar(esperado)

    b = (X,A,C)
    def dentro(r):
        return any(all(x<y for x,y in zip(r,p)) for p in sitios)
    assert not dentro(b)
    lados = []
    for i in range(3):
        assert dentro(tuple(x-(i==j) for j,x in enumerate(b)))
        lados.append([p for p in sitios if p[i]==b[i]
                      and all(p[j]>b[j] for j in range(3) if j!=i)])
    for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
        assert max(p[k] for p in lados[i]) < max(p[k] for p in lados[j])
    if unicos:
        formas = [1]+[0]*n
        for m in w:
            for t in range(m,n+1):
                formas[t] += formas[t-m]
        assert formas[n]==1
        for i in range(3):
            alturas = sorted({p[i] for p in sitios}|{0})
            assert all(formas[x-y] for x,y in zip(alturas[1:],alturas)) == (i==1)
    return 1


def principal():
    for n in range(3,8):
        pequeno(n)
    casos = Counter()
    for s in range(3,6):
        for a in product((1,2,3),repeat=s):
            for modo in ('uniforme','recta','herencia'):
                if modo=='herencia' and not (s==4 and a[2]<=min(a[:2])):
                    continue
                descender(a,modo)
                casos[modo] += 1
    print('Descensos',dict(casos))
    print('Ciclos con pesos 1 a 5',sum(ciclo(w, False) for w in product(range(1,6),repeat=5)))
    print('Ciclos con unicidad',sum(ciclo(w, True) for w in permutations((16,30,24,31,28))))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    principal()
