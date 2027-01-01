"""Control de los cortes en planos primos. Python 3.10 o posterior."""

from functools import cache
from itertools import combinations, permutations, product


def plano(q):
    E = tuple(v for v in product(range(q), repeat=3) if next(filter(bool, v), 0) == 1)
    R = tuple(frozenset(v for v in E if sum(x*y for x, y in zip(v, u)) % q == 0)
              for u in E)
    assert len(E) == len(set(R)) == q*q+q+1
    assert all(len(l) == q+1 for l in R)
    assert all(len(l & m) == 1 for l, m in combinations(R, 2))
    clases = {p: tuple(l-{p} for l in R if p in l) for p in E}
    assert all(len(c) == q+1 for c in clases.values())
    return E, R, clases


def quitar(t, i):
    return t[:i]+t[i+1:]


@cache
def ordenes(a, b, modulo):
    # Diferencia acumulada al haber usado las masas que faltan en a y b.
    # La diferencia de masas totales siempre es uno.
    d = 1-sum(a)+sum(b)
    if modulo:
        d %= modulo
    if d not in (0, 1):
        return False
    if not a:
        return True
    return any(ordenes(quitar(a, i), quitar(b, j), modulo)
               for i, x in enumerate(a) if i == 0 or x != a[i-1]
               for j, y in enumerate(b) if j == 0 or y != b[j-1])


def comprobar(q):
    E, R, clases = plano(q)
    r, s = R[:2]
    H = r | s
    L = sorted(set(E)-H)
    x, y = sorted(r-s)[:2]
    T = q+1
    w = {p: T if p in H else 1 for p in E}
    w[x], w[y] = T*(q+1), 2*T
    for j, p in enumerate(sorted(s-r), 1):
        w[p] = T*j
    n = sum(w.values())
    assert n == q*(q-1)+T*(q+1)*(q+4)//2

    def lista(p, retirados, pesos):
        return tuple(sorted(sum(pesos[t] for t in g-retirados) for g in clases[p]))

    comienzos = 0
    for p, u in permutations(L, 2):
        a = lista(p, set(), w)
        b = lista(u, {p}, w)
        assert min(b) > 1 and sum(a) == sum(b)+1
        assert not ordenes(a, b, 0)
        comienzos += 1

    # Los pesados tienen residuo cero, incluso cuando ya se borraron.
    luces = {p: int(p not in H) for p in E}
    pasos = 0
    for previo in [None]+L:
        fuera = {previo}
        a = [lista(p, fuera, luces) for p in H]
        for u in L:
            if u == previo:
                continue
            b = lista(u, fuera, luces)
            assert min(b) > 1
            for v in a:
                assert sum(v) == sum(b)+1
                assert not ordenes(v, b, T)
                pasos += 1
    print('q', q, 'puntos', len(E), 'masa', n)
    print('Dos livianos', comienzos, 'compatibles', 0)
    print('Pesado a liviano, pruebas por residuos', pasos, 'compatibles', 0)


def reducido():
    q = 5
    E, R, clases = plano(q)
    r, s = R[:2]
    L = sorted(set(E)-(r|s))
    x, y = sorted(r-s)[:2]
    H = [x, y]+sorted(s-r)[1:]
    w = {p: 1 for p in L}
    w.update(zip(H, [4*q, 4]+[4*j for j in range(1, q)]))
    assert len(w) == 26 and sum(w.values()) == 84

    def lista(p, activos):
        return tuple(sorted(sum(w[t] for t in g & activos) for g in clases[p]))

    inicios = pasos = 0
    for p, u in permutations(L, 2):
        a = lista(p, set(w))
        b = lista(u, set(w)-{p})
        assert min(b) > 1 and sum(a) == sum(b)+1
        assert not ordenes(a, b, 0)
        inicios += 1
    for mascara in range(1 << len(H)):
        quedan = {p for i, p in enumerate(H) if mascara >> i & 1}
        for previo in [None]+L:
            vivas = set(L)-{previo}
            activos = vivas | quedan
            for p in quedan:
                a = lista(p, activos)
                for u in vivas:
                    b = lista(u, activos-{p})
                    assert min(b) > 1 and sum(a) == sum(b)+1
                    if min(a) > 0:
                        assert not ordenes(a, b, 0)
                    pasos += 1
    print('Restricción. Puntos', len(w), 'masa', sum(w.values()))
    print('Dos livianos', inicios, 'pesado a liviano', pasos, 'compatibles', 0)


if __name__ == '__main__':
    assert __debug__
    for orden in (5, 7):
        comprobar(orden)
    reducido()
