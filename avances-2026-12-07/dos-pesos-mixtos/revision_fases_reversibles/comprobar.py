"""Control independiente de las fases reversibles. Usar Python 3.12."""
from collections import Counter, deque
from itertools import product
from math import gcd
from random import Random


def paso(a, i, etiqueta, pesos, c):
    """Exigir contacto físico. Devolver las fases y la transferencia."""
    y = pesos[i+1]
    r = (a[i]-a[i+1]-y*etiqueta) % c
    if r and i+2 < len(a):
        h = 1+(a[i+2]-a[i+1]-1) % c
        alto = y+(r-y) % c
        if pesos[i+2]+h < alto:
            return None
    b = list(a)
    b[i], b[i+1] = (b[i]-r) % c, (b[i+1]+r) % c
    return tuple(b), r


def ida_vuelta(a, i, e, pesos, c):
    b = paso(a, i, e, pesos, c)
    if b is None:
        return None
    a2 = paso(b[0], i, e, pesos, c)
    if a2 is None:
        return None
    assert a2 == (a, (-b[1]) % c)
    return b


def verificar_enlaces():
    cuenta = Counter()
    for q in range(2, 128):
        for p in range(1, q):
            if gcd(q, p) != 1:
                continue
            d = 1+(p+q) % 5
            c = q*d
            pesos = (2*c+d, 3*c+d*p, 3*c+d*p)
            for t in range(1, q+1):
                if 2*p <= q:
                    salto = p
                    v = p+(t-p) % q
                    if v <= 5*p:
                        # Tomar el primer tipo admisible.
                        enlaces = [(salto, int(v > 3*p))]
                        cuenta["p"] += 1
                    else:
                        alfa = min(3*p, v-2*p)
                        r = v-alfa
                        assert 2*p <= r <= q-p
                        enlaces = [(r, 1), (r-salto, 0)]
                        cuenta["alfa"] += 1
                else:
                    salto = 1
                    if 2 <= t <= p+1:
                        enlaces = [(1, 0)]
                        cuenta["uno"] += 1
                    elif p+1 < t:
                        enlaces = [(t-p, 0), (t-p-1, 0)]
                        cuenta["alto"] += 1
                    elif q-p >= 2:
                        enlaces = [(-1, 0), (-2, 0)]
                        cuenta["bajo"] += 1
                    else:
                        enlaces = [(1, 1)]
                        cuenta["extremo"] += 1
                # Fijar la primera fase en cero antes de escalar.
                destinos = []
                for j, (r, e) in enumerate(enlaces):
                    a = -j*salto
                    b = a-e*p-r
                    z = -t-a-b
                    origen = tuple((d*u+d-1) % c for u in (a, b, z))
                    salida, monto = ida_vuelta(origen, 0, e, pesos, c)
                    assert monto == d*r % c
                    destinos.append(salida[0])
                if len(enlaces) == 1:
                    destinos.append((d-1-d*salto) % c)
                assert len(set(destinos)) == 1
    print("Enlaces por caso", sorted(cuenta.items()))
    print("Total de enlaces simples o dobles", sum(cuenta.values()))


def grafo(pesos, c, raiz):
    """Buscar las fases por pasos reversibles en todo el sufijo."""
    por_ver = deque([raiz])
    anterior = {raiz: None}
    arcos = 0
    while por_ver:
        a = por_ver.popleft()
        for i, e in product(range(len(a)-1), range(2)):
            resultado = ida_vuelta(a, i, e, pesos, c)
            if resultado is None or resultado[1] == 0:
                continue
            arcos += 1
            b = resultado[0]
            if b not in anterior:
                anterior[b] = a, (i, e)
                por_ver.append(b)
    return anterior, arcos


def verificar_grafos():
    grafos = vertices = arcos = 0
    for q in range(2, 20):
        for p in range(1, q):
            if gcd(q, p) != 1:
                continue
            for s in range(q):
                pesos = (q+1, q+p, q+p)
                a, cantidad = grafo(pesos, q, (0, 0, s))
                assert len(a) == q*q
                grafos += 1
                vertices += len(a)
                arcos += cantidad
    print("Grafos, vértices, arcos sin bucles", grafos, vertices, arcos)



def circuito(pesos, c, d, extra):
    b = (0, 0)
    historial = []
    for e in [1, 0]*(c//d):
        b, r = paso(b, 0, e, pesos, c)
        if not r:
            continue
        historial.append((0, e, r))
        if r == extra:
            b, v = paso(b, 0, e, pesos, c)
            assert v == c-r
            historial.append((0, e, v))
            b, v = paso(b, 0, e, pesos, c)
            assert v == r
            historial.append((0, e, v))
            extra = None
    assert b == (0, 0) and extra is None
    return historial


def recorrido(pesos, c, montos=None, regreso=None):
    b = (0,)*5
    salida = []
    rodeos = 0

    def aplicar(i, e):
        nonlocal b
        b, r = paso(b, i, e, pesos, c)
        if r:
            salida.append((i, e, r))

    def ajustar(i, fin):
        if b[i:] == fin:
            return []
        mapa, _ = grafo(pesos[i:], c, b[i:])
        camino = []
        v = fin
        while v != b[i:]:
            v, (j, e) = mapa[v]
            camino.append((i+j, e))
        for j, e in reversed(camino):
            aplicar(j, e)
        assert b[i:] == fin
        return camino

    def ultimas(u, v):
        ajustar(2, (u, v, (sum(b[2:])-u-v) % c))

    if regreso is None:
        for r in montos+[0]:
            fase = (b[0]-r) % c
            ultimas(fase, fase)
            aplicar(1, 0)
            assert b[1] == fase
            ultimas(fase, 0)
            aplicar(0, 0)
    else:
        for i, e, r in reversed(regreso):
            anterior = list(b)
            anterior[i] = (b[i]+r) % c
            anterior[i+1] = (b[i+1]-r) % c
            ajuste = []
            if i < 2:
                rodeos += int(paso(b, i, e, pesos, c) is None)
                a = b[i+2:]
                z = (a[0]+a[-1]-b[i+1]) % c
                ajuste = ajustar(i+2, (b[i+1],)+a[1:-1]+(z,))
            aplicar(i, e)
            assert salida[-1][-1] == c-r
            for j, f in ajuste:
                aplicar(j, f)
            assert b == tuple(anterior)
    assert b == (0,)*5
    return salida, rodeos


def controlar_registros():
    rng = Random(3157)
    ensayos = pasos = rodeos = pares = 0
    for q in range(2, 10):
        for k in range(10):
            d = rng.randrange(1, 5)
            c = d*q
            posibles = [i*d for i in range(q+1, 8*q) if gcd(i, q) == 1]
            pesos = [rng.choice(posibles) for _ in range(6)]
            u, v = rng.sample(range(6), 2)
            auxiliares = sorted(set(range(6))-{u, v}, key=pesos.__getitem__)

            def lista(indices):
                return tuple(pesos[i] for i in indices)

            objetivo = Counter()
            real = Counter()

            def acumular(it, indices):
                nonlocal pasos
                for i, _, r in it:
                    pasos += 1
                    origen, destino = indices[i:i+2]
                    real[origen, r] -= 1
                    real[destino, r] += 1

            def enviar(a, b, montos):
                nonlocal rodeos
                inicial = [a]+auxiliares
                inverso = [b]+auxiliares
                for r in montos:
                    objetivo[a, r] -= 1
                    objetivo[b, r] += 1
                cam, _ = recorrido(lista(inicial), c, montos=montos)
                acumular(cam, inicial)
                rev, n = recorrido(lista(inverso), c, regreso=cam)
                rodeos += n
                acumular(rev, inverso)

            coef = [rng.randrange(-3, 4) for r in range(1, q)]
            positivos = [i*d for i, j in enumerate(coef, 1) for _ in range(j)]
            negativos = [i*d for i, j in enumerate(coef, 1) for _ in range(-j)]
            negativos.extend([d]*(((sum(positivos)-sum(negativos)) % c)//d))
            comun = (-sum(positivos)) % c
            if comun:
                positivos.append(comun)
                negativos.append(comun)
            enviar(u, v, positivos)
            enviar(v, u, negativos)

            # Corregir por columnas usando la última como referencia.
            for i in range(5):
                for r in range(d, c//2+1, d):
                    error = objetivo[i, r]-real[i, r]
                    assert error == objetivo[i, c-r]-real[i, c-r]
                    if 2*r == c:
                        assert error % 2 == 0
                        error //= 2
                    ix = [5, i] if error > 0 else [i, 5]
                    for _ in range(abs(error)):
                        pares += 1
                        acumular(circuito(lista(ix), c, d, r), ix)
                        acumular(circuito(lista(ix[::-1]), c, d, None), ix[::-1])
            assert real == objetivo
            ensayos += 1
    print("Registros, transferencias, desvíos necesarios, correcciones",
          ensayos, pasos, rodeos, pares)


def particiones(n):
    if n == 0:
        yield ()
        return
    for grupos in particiones(n-1):
        yield grupos+((n-1,),)
        for i, g in enumerate(grupos):
            yield grupos[:i]+(g+(n-1,),)+grupos[i+1:]


def controlar_listas():
    total = elegidos = 0
    c = 7
    for n in range(6, 10):
        pesos = [(1+i*i)*c+1 for i in range(n)]
        a, b = n-2, n-1
        for grupos in particiones(n):
            total += 1
            ult = next(g for g in grupos if b in g)
            pen = next(g for g in grupos if a in g)
            otros = [g for g in grupos if g != ult and g != pen]
            extra = {i: sum(pesos[j] for j in g if j > i)
                     for g in grupos for i in g}
            for retiro in ([None] if len(grupos) <= 2 else otros):
                elegidos += 1
                orden = []
                if retiro:
                    orden.append(retiro[-1])
                    assert not extra[retiro[-1]]
                for g in otros:
                    if g != retiro:
                        orden.extend(g)
                if retiro:
                    orden.extend(retiro[:-1])
                orden.extend(i for i in pen if i < a)
                if pen != ult:
                    orden.extend(i for i in ult if i < a)
                    orden.extend([b, a])
                    assert extra[b] == extra[a] == 0
                else:
                    orden.extend([a, b])
                assert sorted(orden) == list(range(n))
                x = anterior = 0
                for k, i in enumerate(orden):
                    x += pesos[i]
                    esquina = x+extra[i]+(c-1 if not k and retiro else 0)
                    assert esquina >= anterior
                    anterior = esquina
    print("Particiones, ordenaciones verificadas", total, elegidos)


def simetria_local(pesos, c, r, veces):
    """Usar las cuatro últimas posiciones y deshacer los ajustes."""
    a = (0,)*4
    historial = []

    def operar(i, e):
        nonlocal a
        a, monto = paso(a, i, e, pesos, c)
        assert monto
        historial.append((i, e, monto))

    def mover(i, fin):
        mapa, _ = grafo(pesos[i:], c, a[i:])
        inversa = []
        while fin != a[i:]:
            fin, (j, e) = mapa[fin]
            inversa.append((i+j, e))
        for dato in reversed(inversa):
            operar(*dato)
        return inversa

    regreso = mover(1, (c-r, c-r, 2*r % c))
    for _ in range(veces):
        assert a == (0, c-r, c-r, 2*r % c)
        operar(0, 0)
        assert historial[-1][-1] == r
        vuelta = mover(2, (0, r))
        operar(0, 0)
        assert historial[-1][-1] == c-r
        for dato in vuelta:
            operar(*dato)
    for dato in regreso:
        operar(*dato)
    assert a == (0,)*4
    return historial


def probar_mixtas():
    cont = Counter()
    ejemplos = [(12, 1, [14, 18, 25, 30, 48, 49, 55], 2)]
    for q in (2, 3, 4, 5, 6, 8, 9, 10):
        for p in (2, 3):
            d = q % 3+1
            c = d*q
            pesos = [(i+2)*c for i in range(6)]
            pesos[1] += d*(q//2) if q % 2 == 0 and q >= 4 else 0
            pesos[p] += d
            pesos[-2] += c-d
            pesos[-1] += d
            ejemplos.append((c, d, pesos, p))

    for c, d, pesos, p in ejemplos:
        n = len(pesos)
        v, u = n-2, n-1
        resto = sorted(set(range(n))-{p, v, u})
        referencia = next(i for i in resto if i >= 2)
        assert all(gcd(pesos[i], c) == d for i in (p, v, u))
        assert all(y % d == 0 and y > c for y in pesos)
        assert pesos == sorted(pesos)
        reps = list(range(d, c//2+1, d))

        def anchos(indices):
            return [pesos[i] for i in indices]

        def registro(pasos, indices):
            z = Counter()
            for i, _, r in pasos:
                cont["pasos"] += 1
                z[indices[i], r] -= 1
                z[indices[i+1], r] += 1
            return z

        def ajustar(z, i, r):
            assert z[i, r] == z[i, c-r]
            factor = 1+(2*r == c)
            assert z[i, r] % factor == 0
            return -z[i, r]//factor

        def meta(i, j, r):
            objetivo = Counter()
            for s in (r, c-r):
                objetivo[i, s] -= 1
                objetivo[j, s] += 1
            return objetivo

        def corregir(z, objetivo):
            z.subtract(objetivo)
            for i in (v, u):
                for r in reps:
                    k = ajustar(z, i, r)
                    a = (p, i) if k > 0 else (i, p)
                    for _ in range(abs(k)):
                        z.update(registro(circuito(anchos(a), c, d, r), a))
                        z.update(registro(circuito(anchos(a[::-1]), c, d, None), a[::-1]))
            assert z == Counter()
            z.update(objetivo)
            return z

        piezas = {}
        for l in resto:
            a = (p, l, v, u)
            base = Counter()
            for s in reps:
                base.update(registro(simetria_local(anchos(a), c, s, 0), a))
            cantidades = {s: ajustar(base, l, s) for s in reps}
            assert min(cantidades.values()) >= 0
            for r in reps:
                z = Counter()
                for s in reps:
                    veces = cantidades[s]+(s == r)
                    z.update(registro(simetria_local(anchos(a), c, s, veces), a))
                piezas[l, r, 1] = corregir(z, meta(p, l, r))
                b = (l, p, v, u)
                z = registro(simetria_local(anchos(b), c, r, 1), b)
                piezas[l, r, -1] = corregir(z, meta(l, p, r))
                cont["simétricos"] += 2

        for i in range(n):
            if i == referencia:
                continue
            if i in (v, u):
                aux = [0, 1, p, u if i == v else v]
            else:
                dos = sorted(set(range(n))-{i, referencia, v, u})[:2]
                aux = dos+[v, u]
            izq = [i]+aux
            der = [referencia]+aux
            montos = [d, d, c-2*d] if c > 2*d else [d, d]
            historial, _ = recorrido(anchos(izq), c, montos=montos)
            inversa, _ = recorrido(anchos(der), c, regreso=historial)
            z = registro(historial, izq)
            z.update(registro(inversa, der))
            objetivo = Counter()
            for s in montos:
                objetivo[i, s] -= 1
                objetivo[referencia, s] += 1
            for l in resto:
                for r in reps:
                    error = z.copy()
                    error.subtract(objetivo)
                    cantidad = ajustar(error, l, r)
                    signo = 1 if cantidad > 0 else -1
                    for _ in range(abs(cantidad)):
                        z.update(piezas[l, r, signo])
            assert corregir(z, objetivo) == objetivo
            cont["comparaciones"] += 1
    print("Listas mixtas", len(ejemplos), sorted(cont.items()))


if __name__ == "__main__":
    verificar_enlaces()
    verificar_grafos()
    controlar_registros()
    controlar_listas()
    probar_mixtas()
