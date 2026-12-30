"""Control del reparto a partir de todas las listas de suma acotada."""
from collections import Counter
from itertools import accumulate


def particiones(n, tope):
    if not n:
        yield ()
    for x in range(min(n, tope), 0, -1):
        for cola in particiones(n-x, x):
            yield (x,)+cola


def completar(s, largas, parejas):
    for fila in largas:
        lugar = s-sum(fila)
        assert lugar >= 0
        k = min(lugar//2, parejas)
        parejas -= k
        fila.extend([2]*k+[1]*(lugar-2*k))
    assert parejas == 0


def refinar(antes, despues):
    # Formar un orden de la llegada y comprobar todos los cortes.
    partes = sorted(despues, reverse=True)
    orden = []
    for espacio in antes:
        while espacio:
            i = next(i for i, k in enumerate(partes) if k <= espacio)
            x = partes.pop(i)
            orden.append(x)
            espacio -= x
    assert not partes
    assert set(accumulate(antes)) <= set(accumulate(orden))
    return orden


def comprobar(s, u, B, q):
    R = sum(q)
    o = sum(k % 2 for k in q)
    l = q.count(1)
    n = len(q)
    menor = [[] for _ in range(u)]
    mayor = []
    if u == 1:
        caso = 1
        L = 2*B-s
        i = next(i for i, suma in enumerate(accumulate(q), 1) if suma >= L)
        if L+i > B:
            return
        m = max(i, (n+1)//2)
        menor[0].extend(k+2 for k in q[:m])
        mayor.extend(k+1 for k in q[m:])
    elif s % 2 == 0:
        caso = 2
        menor[0].extend(k+2 for k in q if k >= 2)
        if l <= 1:
            x = int(sum(menor[0])+3*l > s)
        else:
            x = next(x for x in range(2, l+1, 2) if l <= 3*x <= s)
        menor[0].extend([3]*(l-x))
        menor[1].extend([3]*x)
        assert max(menor[1], default=1) <= 3
    else:
        h = max(0, o-u)
        caso = 4 if h else 3
        if h > min(l, u*s-2*B+R):
            return
        mayor.extend([2]*h)
        j = 0
        for k in q[:n-h]:
            if k % 2:
                menor[j].insert(0, k+2)
                j += 1
            else:
                menor[0].append(k+2)
    mayor += [1]*(s-sum(mayor))
    P = B-sum(k-1 for fila in menor for k in fila)
    assert P >= 0
    completar(s, menor, P)
    assert all(sum(fila) == s for fila in menor+[mayor])
    assert sum(k-1 for fila in menor for k in fila) == B
    salida = [k-2 for fila in menor for k in fila if k > 2]
    salida += [k-1 for k in mayor if k > 1]
    assert sorted(salida, reverse=True) == list(q)
    if caso == 1:
        refinar(menor[0], mayor)
    elif caso == 2:
        assert all(k == 1 for k in mayor)
        if u > 2:
            assert max(menor[2]) <= 2
        orden = menor[2:]
        if orden:
            fila = orden[0]
            for v in orden[1:]:
                fila = refinar(fila, v)
    else:
        assert max(mayor) <= 2
        fila = menor[0]
        for v in menor[1:]:
            fila = refinar(fila, v)
    return caso


cuenta = Counter()
listas = 0
for s in range(6, 35):
    for R in range(1, s//2+1):
        for q in particiones(R, R):
            listas += 1
            for u in range(1, 8):
                for B in range(u*(s//2)+1, (u*s+R-max(0, u*(s%2)-sum(k%2 for k in q)))//2+1):
                    caso = comprobar(s, u, B, q)
                    if caso is not None:
                        cuenta[caso] += 1
print("Pares de tamaño exterior y lista", listas)
for j in range(1, 5):
    print("Caso", j, "repartos", cuenta[j])
print("Total", sum(cuenta.values()))
