"""Tipos universales: una familia de caras coloreadas que sirve para todos los pesos.

Una cara es un coloreo phi_F de los puntos con tres colores (x, y, z).
Para pesos a, la cara da el monomio t_F(a) = (a(X_F) - 1, a(Y_F) - 1, a(Z_F) - 1).
El tipo es universal si la clausura de {t_F(a)} tiene la funcion de Hilbert h(S, a)
para todo vector de pesos a. Aqui se prueba con a en {1,2}^m y con muestras mayores.

Busqueda: se parte de un certificado T de pesos uno. Cada punto p elige una firma
sigma_p: T -> {0,1,2} inducida por un apice tropical. La cara t recibe el color
sigma_p(t) para p. Se exige: la cantidad de puntos de color i en t es t_i + 1.
"""
import itertools
import random
import sys
import geom_local  # noqa: F401
import geom
from pelar import todos_T, clausura
from tropical import sector, hilb

_hc = {}


def hvec(m, big, a):
    k = (m, tuple(big), tuple(a))
    if k not in _hc:
        _hc[k] = geom.hvec_recursivo(geom.Geo(m, big, list(a)))
    return _hc[k]


def firmas_tropicales(T, d):
    R = 2 * d + 4
    vals = [x + 0.5 for x in range(-R, R)]
    out = set()
    for al in vals:
        for be in vals:
            out.add(tuple(sector(t, al, be) for t in T))
    return sorted(out)


def puntos(T, cols, a):
    """t_F(a) para las columnas asignadas (dict p -> firma); el resto pesa uno."""
    res = []
    for idx, t in enumerate(T):
        q = list(t)
        for p, sg in cols.items():
            q[sg[idx]] += a[p] - 1
        res.append(tuple(q))
    return res


def vale(m, big, T, cols, a):
    return hilb(clausura(puntos(T, cols, a))) == hvec(m, big, a)


def buscar_universal(m, big, T, tope=2, limite=200000, todas_firmas=None):
    d = m - 3
    F = todas_firmas if todas_firmas is not None else firmas_tropicales(T, d)
    # firmas buenas para un punto solo
    nodos = [0]
    cols = {}
    cuenta = [[0, 0, 0] for _ in T]

    def rec(p):
        if p == m:
            return True
        for sg in F:
            nodos[0] += 1
            if nodos[0] > limite:
                return False
            ok = True
            for idx, t in enumerate(T):
                if cuenta[idx][sg[idx]] + 1 > t[sg[idx]] + 1:
                    ok = False
                    break
            if not ok:
                continue
            cols[p] = sg
            # todos los pesos en {1..tope} sobre los puntos asignados, con a_p > 1
            for resto in itertools.product(range(1, tope + 1), repeat=p):
                for ap in range(2, tope + 1):
                    a = list(resto) + [ap] + [1] * (m - p - 1)
                    if not vale(m, big, T, cols, a):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                for idx in range(len(T)):
                    cuenta[idx][sg[idx]] += 1
                if rec(p + 1):
                    return True
                for idx in range(len(T)):
                    cuenta[idx][sg[idx]] -= 1
            del cols[p]
        return False

    ok = rec(0)
    return (dict(cols) if ok else None), nodos[0]


def prueba_fuerte(m, big, T, cols, rng, reps=200, tope=6):
    for _ in range(reps):
        a = [rng.randint(1, tope) for _ in range(m)]
        if not vale(m, big, T, cols, a):
            return a
    return None


if __name__ == "__main__":
    rng = random.Random(7)
    casos = sys.argv[1:] or ["fano"]
    for caso in casos:
        if caso == "fano":
            m = 7
            lista = [[(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]]
        else:
            m = int(caso)
            lista = geom.catalogo(m)
        for gi, big in enumerate(lista):
            h = hvec(m, big, [1] * m)
            sols = todos_T(h)
            hallado = None
            probados = 0
            for T in sols:
                probados += 1
                cols, nod = buscar_universal(m, big, list(T))
                if cols is not None:
                    mal = prueba_fuerte(m, big, list(T), cols, rng)
                    if mal is None:
                        hallado = (T, cols)
                        break
            print(caso, gi, big, "certificados unitarios", len(sols), "probados", probados,
                  "universal:", "SI" if hallado else "no", flush=True)
            if hallado:
                T, cols = hallado
                caras = []
                for idx, t in enumerate(T):
                    caras.append("".join("xyz"[cols[p][idx]] for p in range(m)))
                print("   caras:", " ".join(caras), flush=True)
