"""Compare recorridos por permutaciones de huecos y por tramos."""
from collections import Counter
from itertools import accumulate, combinations, permutations, product

from control_secciones_puras import espacios, levantar, masa
from control_secciones_impuras import extraer, limpiar, numerador


def directo(viejos, elegidos, grupos, M):
    """Una vez dado el orden de huecos, cada herencia tiene extremo derecho fijo."""
    edades = tuple(q-x for x, q in elegidos)
    recorridos = set()
    for orden in set(permutations(grupos+edades)):
        fila = []
        j = x = q = 0
        for u in orden:
            fin = x+u
            a, b = elegidos[j] if j<len(elegidos) else (M, M)
            if not q < fin <= b:
                break
            inicio = fin if fin < b else a
            if not x < inicio:
                break
            if fin == b:
                j += 1
            x, q = inicio, fin
            fila.append((x, q))
        else:
            assert (x, q)==(M, M) and j==1+len(elegidos)
            fila.pop()
            if all(any(a<=z and t<=b for z, t in fila) for a, b in viejos):
                recorridos.add(tuple(fila))
    return recorridos


def tramos(viejos, indices, S, p, grupos, w):
    extra = ((frozenset(), frozenset()),)+tuple(viejos[i] for i in indices)+((S, S),)
    indices = (-1,)+indices+(len(viejos),)
    H, = [g for g in grupos if p in g]
    edades = tuple(q-x for x, q in extra)
    opciones = set()
    for especiales in set(permutations((H,)+edades[1:-1])):
        tramos = []
        for i, especial in enumerate(especiales, 1):
            A, B = extra[i-1][0], extra[i][1]
            if not (A <= B and especial <= B-A):
                break
            R = B-A-especial
            listas = tuple(g for g in grupos if g<=R and g!=H)
            if set().union(*listas) != R:
                break
            locales = []
            for orden in permutations((especial,)+listas):
                if w[orden[0]]<=w[edades[i-1]] or w[orden[-1]]<=w[edades[i]]:
                    continue
                cortes = list(accumulate(map(w.get, orden), initial=w[A]))[1:-1]
                pendientes = viejos[indices[i-1]+1:indices[i]]
                if all(any(w[x]<=u<=w[q] for u in cortes) for x, q in pendientes):
                    fin = tuple(map(w.get, extra[i]))
                    locales.append(tuple((u, u) for u in cortes)+(fin,))
            if not locales:
                break
            tramos.append(locales)
        else:
            for piezas in product(*tramos):
                opciones.add(sum(piezas, ())[:-1])
    return opciones


def lienzo(a, L):
    S = frozenset(range(len(a)))
    w = {frozenset(i for i in S if k>>i&1): sum(x for i, x in enumerate(a) if k>>i&1)
         for k in range(2**len(a))}
    return w, {x//L for x in w.values()}


def ensayo(a, lineas, datos):
    b = levantar(a)
    L = sum(a)*2**len(a)
    w, pisos = lienzo(b, L)
    assert pisos==set(lienzo(a, 1)[0].values())
    inversa = {x: I for I, x in w.items()}
    assert len(inversa)==len(w)
    n = sum(a)
    real = Counter({0: 1})
    for linea in lineas:
        real[n-masa(a, linea)] -= 1
    for p, peso in enumerate(a):
        real[n-peso] += sum(p in linea for linea in lineas)-1

    def visitar(v, anterior, cajas, perfiles, impuras):
        if v==len(a):
            datos['certificados'] += 1
            datos['impuros'] += int(impuras>0)
            real[n] = -len(cajas)
            assert numerador(cajas)==limpiar(real)
            filas, sobrevivientes = extraer(cajas, n)
            assert len(filas)==len(perfiles)
            assert sobrevivientes <= impuras
            datos['con perdidas'] += int(sobrevivientes<impuras)
            datos['herencias perdidas'] += impuras-sobrevivientes
            for (espesor, huecos, edades), (objetivo, grupos) in zip(filas, perfiles):
                assert espesor==objetivo and huecos==edades+Counter(grupos)
            return
        S = frozenset(range(v))
        grupos = tuple(S&linea for linea in lineas if v in linea and S&linea)
        assert len(grupos)>=2
        p = v-1
        M = w[S]
        ventanas = tuple((x, q+b[p]) for x, q in anterior)
        viejos = tuple((inversa[x], inversa[q]) for x, q in ventanas)
        for r in range(len(ventanas)+1):
            for indices in combinations(range(len(ventanas)), r):
                datos['elecciones'] += 1
                herencia = tuple(ventanas[i] for i in indices)
                filas = directo(ventanas, herencia, tuple(w[g] for g in grupos), M)
                assert filas==tramos(viejos, indices, S, p, grupos, w)
                if not filas:
                    continue
                datos['transiciones'] += len(filas)
                datos['con dos o mas'] += len(filas)*int(r>=2)
                datos['herencia prolongada'] += len(filas)*int(any(q-x>b[p] for x, q in herencia))
                if all(x==q for x, q in anterior):
                    for x, _ in herencia:
                        assert all(not (g&inversa[x]) or g-{p}<=inversa[x] for g in grupos)
                for fila in filas:
                    nuevas = ()
                    for x, q in fila:
                        assert inversa[x]<=inversa[q]<=S
                        if x==q:
                            sitio = ((sum(b)-M)//L, x//L, (M-x)//L)
                            assert min(sitio)>0 and sum(sitio)==n
                            nuevas += (sitio,)
                    perfil = (a[v], tuple(masa(a, g) for g in grupos))
                    visitar(v+1, fila, cajas+nuevas, perfiles+(perfil,), impuras+r)

    visitar(2, (), (), (), 0)


def principal():
    resumen = Counter()
    for s in (3, 4, 5):
        for lineas in espacios(frozenset(range(s))):
            if any({0,1,2}<=L for L in lineas):
                continue
            resumen['espacios'] += 1
            for a in product((1,2), repeat=s):
                ensayo(a, lineas, resumen)
    print('Espacios etiquetados de tres a cinco puntos, 012 base, pesos uno y dos')
    print(dict(sorted(resumen.items())))
    # Ejemplo adicional con dos herencias simultáneas.
    a = (1,)*6
    w, _ = lienzo(levantar(a), sum(a)*64)
    S = frozenset(range(5))
    X = tuple(frozenset(range(i)) for i in (1,2,3))
    viejos = tuple((P, P|{4}) for P in X)
    grupos = tuple(frozenset({i}) for i in S)
    ventanas = tuple((w[x], w[q]) for x, q in viejos)
    elegidos = ventanas[::2]
    resultados = directo(ventanas, elegidos, tuple(w[g] for g in grupos), w[S])
    assert resultados==tramos(viejos, (0,2), S, 4, grupos, w) and resultados
    print('Dos herencias en la última transición de U(3,6), filas posibles', len(resultados))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    principal()
