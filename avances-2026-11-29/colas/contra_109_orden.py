# La pérdida supera x-1 con cualquier orden de ladrillos de primera etiqueta decreciente.
# Por defecto: 76 puntos. Dos rectas de 33 puntos que se cortan en a; Z de 11 puntos;
# 15 rectas de cinco puntos (terna de Z, un punto de cada recta larga) y 11 de tres (un punto de Z).
# Con argumentos 8 11 15 4 19 arma el ejemplo de 30 puntos: falla todo orden decreciente, pero otro orden cumple.
# El programa arma el espacio, lo verifica y mide la pérdida con todos los órdenes de los empates.
import sys, itertools, random
from base import dprima
from orden import pisos_orden, perdida, orden_103, orden_inverso, minimo_empates

def construir(J=8, z=11, n5=15, n4=4, n3=19, semilla=1, intentos=2000):
    a = 0
    P = list(range(1, J + 2))
    Q = list(range(J + 2, 2*J + 3))
    Z = list(range(2*J + 3, 2*J + 3 + z))
    m = 2*J + 3 + z
    rng = random.Random(semilla)
    for _ in range(intentos):
        usados = set()
        largas = [frozenset([a] + P), frozenset([a] + Q)]
        for y in largas:
            usados |= {frozenset(c) for c in itertools.combinations(y, 2)}
        # bloques dentro de Z: ternas con pares disjuntos, luego pares, luego puntos
        ternas = list(itertools.combinations(Z, 3))
        rng.shuffle(ternas)
        bloques = []
        pz = set()
        for T in ternas:
            ps = {frozenset(c) for c in itertools.combinations(T, 2)}
            if not (ps & pz):
                bloques.append(list(T))
                pz |= ps
                if len(bloques) == n5:
                    break
        if len(bloques) < n5:
            continue
        pares = [c for c in itertools.combinations(Z, 2) if frozenset(c) not in pz]
        if len(pares) < n4:
            continue
        rng.shuffle(pares)
        bloques += [list(c) for c in pares[:n4]]
        bloques += [[rng.choice(Z)] for _ in range(n3)]
        ok = True
        for B in bloques:
            hecho = False
            for _i in range(300):
                y = frozenset(B + [rng.choice(P), rng.choice(Q)])
                ps = {frozenset(c) for c in itertools.combinations(y, 2)}
                if not (ps & usados):
                    usados |= ps
                    largas.append(y)
                    hecho = True
                    break
            if not hecho:
                ok = False
                break
        if ok:
            L = list(largas)
            for c in itertools.combinations(range(m), 2):
                if frozenset(c) not in usados:
                    L.append(frozenset(c))
            return m, L
    return None

def verificar_espacio(m, L):
    cuenta = {}
    for y in L:
        for c in itertools.combinations(sorted(y), 2):
            cuenta[c] = cuenta.get(c, 0) + 1
    assert len(cuenta) == m*(m - 1)//2 and all(v == 1 for v in cuenta.values())

if __name__ == "__main__":
    args = [int(v) for v in sys.argv[1:]] or [31, 11, 15, 0, 11]
    res = construir(*args)
    assert res is not None, "no se pudo armar el espacio"
    m, L = res
    verificar_espacio(m, L)
    big = max(len(y) for y in L)
    L0 = [y for y in L if len(y) == big][0]
    K = len(L0)
    x = m - K
    sec = [len(y) for y in L if y != L0 and len(y) >= 3]
    print("puntos:", m, " K:", K, " x:", x, " rectas de tres o más puntos:", len(sec) + 1)
    for y in sorted((sorted(y) for y in L if len(y) >= 3), key=lambda y: (-len(y), y)):
        print("  ", y)
    for var in ("literal", "recorte"):
        ch = dprima(m, K, sec, variante=var)
        print("variante", var, "cadenas:", ch)
        print("   pérdida con la regla 10.3:", perdida(pisos_orden(m, K, ch, orden_103(ch))))
        print("   pérdida con la regla inversa:", perdida(pisos_orden(m, K, ch, orden_inverso(ch))))
        mn = minimo_empates(m, K, ch)
        print("   mínimo sobre los órdenes de los empates:", mn[0], " orden:", mn[1])
        todos = min(perdida(pisos_orden(m, K, ch, list(p))) for p in itertools.permutations(range(len(ch))))
        print("   mínimo sobre todos los órdenes de ladrillos:", todos, " x-1 =", x - 1,
              "->", "CONTRAEJEMPLO para todo orden" if todos > x - 1 else "algún orden cumple")
