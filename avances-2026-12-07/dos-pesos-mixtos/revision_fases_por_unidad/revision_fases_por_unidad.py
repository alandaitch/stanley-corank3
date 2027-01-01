"""Auditoría independiente del histograma y los contactos de IFC e IAL."""
from collections import Counter
from itertools import product
from math import gcd
from random import Random


def producto(destino, a, b, factor):
    # Coeficientes por número de soluciones de i+j=t.
    for t in range(a+b-1):
        destino[t] += factor * min(t+1, a, b, a+b-1-t)


def ensayo(tipo, c, X, Y, Z, r, h, sal):
    """r es la cantidad transferida. Coordenadas locales con origen en el corte."""
    assert 0 < r < c < min(X, Y, Z) and 1 <= h <= c
    if tipo == 'IFC':
        n = -((r-Y)//c)
        v = n*c+r-Y
        base = (Y+r-c, 0)
        techo = (Y+c, Y+v)
        marcas = {(0, Y+c), (Y, Y+v)} | {(u, Y) for u in range(r, Y, c)}
    else:
        V = Y+(r-Y)%c
        base = (V-c, 0)
        techo = (V-r, V)
        marcas = {(Y, V)} | {(u, V-u) for u in range(r, V, c)}
    A, B = (t-b for t, b in zip(techo, base))
    assert A%c == c-r and B%c == r
    # Sumas mínimas en la pieza aislada por búsqueda de las marcas dominantes.
    aislada = {}
    edades = Counter()
    for j, tramo in enumerate((range(1-X, 1), range(1, Y+1))):
        for x in tramo:
            for y in range(base[j]+1, techo[j]+1):
                m = min(i+k for i, k in marcas if x <= i and y <= k)
                aislada[x, y] = m
                edades[m-x-y] += c
    # Eliminar los denominadores antes de comparar.
    meta = Counter()
    for w, alto, signo in ((X, A, -1), (Y, B, 1)):
        producto(meta, w, c, alto-signo*r)
        producto(meta, w, r, signo*c)
    assert edades == meta

    # Tablero de cinco columnas. En las auxiliares varían las fases y los anchos.
    ancho = (c+1+sal%c, X, Y, Z, c+1+(sal//c)%c)
    borde = (-X, 0, Y, Y+Z, Y+Z+ancho[-1])
    fase = (sal%c, base[0]%c, 0, h%c, (sal//c)%c)
    fin = [0]*5
    nivel = max(techo)+2*c
    for i in reversed(range(5)):
        nivel += (fase[i]-nivel)%c if i not in (1, 2) else (techo[i-1]-nivel)%c
        fin[i] = nivel
    # La primera fila global es 1-2c. Los primeros rectángulos miden entre 1 y c.
    locales = dict(aislada)
    for i, (w, d) in enumerate(zip(ancho, borde)):
        if i in (1, 2):
            tramos = [(-2*c, base[i-1]), (techo[i-1], fin[i])]
        else:
            tramos = [(-2*c, fin[i])]
        for fondo, cima in tramos:
            for y in range(fondo+1, cima+1):
                alto = y+(cima-y)%c
                marcas.add((d, alto))
                for x in range(d-w+1, d+1):
                    locales[x, y] = d+alto

    # Por sucesoras sobre el tablero completo, sin información de tipo de pieza.
    altas = {}
    fallo = False
    for i in reversed(range(5)):
        d = borde[i]
        for x in range(d, d-ancho[i], -1):
            arriba = 10**9
            for y in range(fin[i], -2*c, -1):
                if (x, y) in marcas:
                    arriba = x+y
                else:
                    arriba = min(arriba, altas.get(y, 10**9))
                altas[y] = arriba
                if arriba != locales[x, y]:
                    assert (x, y) in aislada and arriba < locales[x, y]
                    fallo = True
                if (x, y) == (Y, 1):
                    assert arriba == Y+min(B, Z+h)
    assert fallo == (B > Z+h)
    return len(locales), fallo


def pruebas():
    cuenta = Counter()
    def aplicar(tipo, c, X, Y, Z, r, h):
        n, fallo = ensayo(tipo, c, X, Y, Z, r, h, cuenta['total'])
        cuenta['total'] += 1
        cuenta['celdas'] += n
        cuenta[tipo] += 1
        cuenta['fallos previstos'] += int(fallo)
        cuenta['desiguales'] += int(X != Y)
        cuenta['contacto justo'] += int(Y+(r-Y)%c == Z+h)
        if gcd(X, c) == gcd(Y, c) == gcd(Z, c) == r and h == c:
            assert not fallo
            cuenta['unidad'] += 1
    for c in range(2, 6):
        for k in (1, 2):
            valores = range(k*c+1, (k+1)*c+1)
            for X, Y, Z in product(valores, repeat=3):
                for r, h, tipo in product(range(1, c), range(1, c+1), ('IFC','IAL')):
                    aplicar(tipo, c, X, Y, Z, r, h)
    print('Barrido 2 <= c <= 5, k = 1, 2:', cuenta['total'])
    azar = Random(3101)
    for _ in range(400):
        c = azar.randint(6, 19)
        k = azar.randint(1, 4)
        D = azar.choice([g for g in range(1, c) if c%g == 0])
        valores = [w for w in range(k*c+1, (k+1)*c+1) if gcd(w,c)==D]
        X, Y, Z = (azar.choice(valores) for _ in range(3))
        for tipo in ('IFC', 'IAL'):
            aplicar(tipo, c, X, Y, Z, D, c)
            aplicar(tipo, c, X, Y, Z, azar.randrange(D, c, D), azar.randrange(D, c+1, D))
    for clave in sorted(cuenta):
        print(clave, cuenta[clave])
    for tipo in ('IFC', 'IAL'):
        for r in (2, 6):
            _, fallo = ensayo(tipo, 10, 14, 18, 12, r, 10, 0)
            print('Ejemplo', tipo, 'r', r, 'contacto', 'inválido' if fallo else 'válido')
    # Fuera de la ventana, con p máximo, se controla x,p,p y también p,x,p.
    extra = Counter()
    for c, x, p in ((10,20,34), (12,15,57), (14,42,68), (9,10,35), (8,16,38)):
        D = gcd(c,p)
        assert x%D == 0 and p > x+c
        for r in range(D, c, D):
            for X, Y, Z in ((p,x,p), (x,p,p)):
                n, fallo = ensayo('IAL', c, X, Y, Z, r, c, 27)
                assert not fallo
                extra['casos'] += 1
                extra['celdas'] += n
    print('Fuera de ventana, tableros y celdas:', extra['casos'], extra['celdas'])


def alcance(grafo):
    inicio = next(iter(grafo))
    vistos = {inicio}
    pendientes = [inicio]
    while pendientes:
        for t in grafo[pendientes.pop()]:
            if t not in vistos:
                vistos.add(t)
                pendientes.append(t)
    assert len(vistos) == len(grafo)


def orbitas():
    # No se usa el algoritmo inductivo. Se prueban todos los arcos de los sufijos
    # normalizados por D con dos últimas columnas iguales.
    casos = estados = arcos = 0
    for c in range(2, 10):
        for p in range(3*c+1, 4*c):
            if gcd(p,c) != 1:
                continue
            for anchos in [(p,p), (c+1,p,p)]+[(c+1,y,p,p) for y in range(c+1, 2*c+1)]:
                n = len(anchos)
                for total in range(c):
                    G = {a+((total-sum(a))%c,): []
                         for a in product(range(c), repeat=n-1)}
                    T = {a: [] for a in G}
                    for a in G:
                        for j in range(n-1):
                            Y = anchos[j+1]
                            for b in ((0,Y) if j == n-2 else (0,)):
                                r = (a[j]-a[j+1]-b)%c
                                if not r:
                                    continue
                                if j < n-2:
                                    h = (a[j+2]-a[j+1])%c or c
                                    if Y+(r-Y)%c > anchos[j+2]+h:
                                        continue
                                t = a[:j]+((a[j]-r)%c, (a[j+1]+r)%c)+a[j+2:]
                                G[a].append(t)
                                T[t].append(a)
                                arcos += 1
                    alcance(G)
                    alcance(T)
                    casos += 1
                    estados += len(G)
    print('Grafos fuertemente conexos, estados, arcos:', casos, estados, arcos)


def pareja_final():
    casos = operaciones = 0
    for c in range(2,65):
        for x in range(c+1,2*c):
            D = gcd(x,c)
            a = b = 0
            m = Counter()
            for _ in range(c//D):
                for delta in (x,0):
                    r = (a-b-delta)%c
                    a,b = (a-r)%c,(b+r)%c
                    if r:
                        m[r] += 1
                        operaciones += 1
            assert a == b == 0 and m == Counter({r:2 for r in range(D,c,D)})
            casos += 1
    print('Parejas finales, recorridos y operaciones:', casos, operaciones)


def compensacion(c, p, x, n):
    D = gcd(c,p)
    q = c//D
    t = p%c
    assert x%D == 0 and c < x < p and q > 1
    assert sum(r*v for r,v in n.items())%c == 0
    # El cálculo de las cotas se contrasta luego con operaciones sobre fases.
    aux = Counter({t:q*(q-1)})
    vueltas = max([0]+[(aux[r]-n[r]+1)//2 for r in n])
    f = [0]*4
    pasos = 0
    def operar(j, etiquetas=False):
        nonlocal pasos
        X,Y = w[j:j+2]
        a,b = f[j:j+2]
        r = (a-b-(Y if etiquetas else 0))%c
        if not r:
            return 0
        if j < 2:
            h = (f[j+2]-b)%c or c
            assert not etiquetas and Y+(r-Y)%c <= w[j+2]+h
        f[j:j+2] = [(a-r)%c, (b+r)%c]
        n[r] += int(Y==x)-int(X==x)
        pasos += 1
        return r

    def ajustar(j, meta):
        for _ in range(q):
            if f[j] == meta:
                return
            if j == 2:
                operar(2, True)
                operar(2)
            else:
                ajustar(2, (f[1]-p)%c)
                assert operar(1) == t
        raise AssertionError('fase inaccesible')

    w = [p,x,p,p]
    for r in sorted(n):
        ajustar(1, (-r)%c)
        ajustar(2, (-r)%c)
        for _ in range(vueltas):
            for s in (r,c-r):
                ajustar(2, f[1])
                assert operar(0) == s
            ajustar(2, (-r)%c)
            assert f == [0, (-r)%c, (-r)%c, (2*r)%c]
        ajustar(1, 0)
        ajustar(2, 0)
        assert f == [0]*4
    assert min(n.values()) >= 0
    envios = dict(sorted(n.items()))
    w = [x,p,p,p]
    for r, veces in envios.items():
        for _ in range(veces):
            ajustar(1, (f[0]-r)%c)
            ajustar(2, f[1])
            assert operar(0) == r
    ajustar(1, 0)
    ajustar(2, 0)
    assert f == [0]*4 and not any(n.values())
    return vueltas, envios, pasos


def circuitos():
    casos = pasos = 0
    azar = Random(3102)
    for c in range(2, 17):
        for p in range(3*c+1, 4*c):
            D = gcd(c,p)
            for x in (c+D,2*c):
                n = Counter({r:azar.randint(-12, 12) for r in range(D,c,D)})
                n[D] -= (sum(r*v for r,v in n.items())//D)%(c//D)
                if (c,p,x)==(10,34,20):
                    n = Counter({2:-3,4:1,6:1,8:2})
                l, envios, num = compensacion(c,p,x,n)
                if (c,p,x)==(10,34,20):
                    print('Ejemplo de compensación, recorridos, envíos:', l, envios)
                casos += 1
                pasos += num
    print('Circuitos con registro compensado y pasos:', casos, pasos)


def rotaciones():
    azar = Random(3103)
    celdas = 0
    for _ in range(160):
        c = azar.randint(2,10)
        p = azar.randint(2*c+1, 5*c)
        w = [azar.randint(c+1,p) for _ in range(azar.randint(2,6))]
        j = azar.randrange(len(w)-1)
        W, K = w[j], sum(w)
        L = sum(w[:j])
        salida = w[:j]+w[j+1:]+[W]
        H = W+(-W)%c
        # Marcas de la banda según RPDG3. La guarda p comienza en la misma fila.
        marcas = {(K,H)}
        for d in range(0,H,c):
            for i in range(1,j+1):
                marcas.add((sum(w[:i]), H-d))
            for i in range(j+1,len(w)+1):
                a = d + sum(w[j+1:i])
                if a:
                    marcas.add((L+a,H-d))
        assert H <= p+c and min(x for x,y in marcas) >= c
        meta, observado = Counter(), Counter()
        for ancho in w:
            producto(meta, ancho, c, H//c)
        for x in range(1,K+1):
            inferior = next(sum(w[:i]) for i in range(1,len(w)+1) if sum(w[:i])>=x)
            superior = next(sum(salida[:i]) for i in range(1,len(w)+1) if sum(salida[:i])>=x)
            for y in range(1,H+1):
                M = min(u+v for u,v in marcas if u>=x and v>=y)
                assert inferior <= M <= H+superior
                assert M <= K+p+c
                observado[M-x-y] += 1
        assert observado == meta
        celdas += K*H
    print('Rotaciones y celdas:', 160, celdas)


def particiones(n, a=(0,)):
    if n == len(a):
        yield a
    else:
        for i in range(max(a)+2):
            yield from particiones(n, a+(i,))


def listas():
    casos = 0
    c = 10
    for e in range(4,9):
        for g in particiones(e):
            for w in ([20,14,30,24,12][:e-3]+[34]*3, [18,16,12,14,18][:e-3]+[12]*3):
                t = [sum(w[j] for j in range(i+1,e) if g[j]==g[i]) for i in range(e)]
                centrales = sorted(range(e-3), key=lambda i: (g[-3:].count(g[i]),g[i]))
                orden = [e-1]+centrales+sorted((e-3,e-2),key=lambda i:-t[i])
                # Usar el mayor desnivel posible en la primera columna.
                derecha = M = 0
                for i in orden:
                    derecha += w[i]
                    valor = derecha+t[i]+(c-1 if i==e-1 else 0)
                    assert M <= valor
                    M = valor
                casos += 1
    print('Listas con comparación de esquinas:', casos)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Se necesitan aserciones activas')
    pruebas()
    orbitas()
    pareja_final()
    circuitos()
    rotaciones()
    listas()
    print('Diferencias imprevistas: 0')
