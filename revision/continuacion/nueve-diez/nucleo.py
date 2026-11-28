"""Núcleo propio de la revisión: espacios lineales, h-vector por definición e ideales.

No importa código del material revisado.
Un espacio lineal se guarda como lista de rectas (frozensets) que cubren cada par una vez.
"""
from itertools import combinations
from math import comb
import numpy as np


# ---------- espacios lineales ----------

def completar(n, largas):
    """Agrega las rectas de dos puntos que faltan. Verifica que sea espacio lineal."""
    rectas = [frozenset(l) for l in largas]
    cubierto = {}
    for i, l in enumerate(rectas):
        assert len(l) >= 2
        for p in combinations(sorted(l), 2):
            assert p not in cubierto, "par cubierto dos veces"
            cubierto[p] = i
    for p in combinations(range(n), 2):
        if p not in cubierto:
            rectas.append(frozenset(p))
    return rectas


def rango3(n, rectas):
    return n >= 3 and all(len(l) < n for l in rectas)


def h_por_definicion(n, rectas, w):
    """h-vector de M = N^* por definición.

    N tiene clases 0..n-1 con w[i] copias. Un conjunto genera N si su soporte no cabe en una recta
    y tiene al menos... rango 3. Los independientes de N^* son complementos de generadores de N.
    """
    V = sum(w)
    d = V - 3  # rango de N^*
    # polinomio por clase: (1+x)^w - 1, coeficientes
    clase = []
    for wi in w:
        clase.append([comb(wi, k) for k in range(wi + 1)])
        clase[-1][0] = 0
    contenido = [set(l) for l in rectas]
    gen = [0] * (V + 1)  # gen[k] = generadores de tamaño k
    for mask in range(1 << n):
        sop = [i for i in range(n) if mask >> i & 1]
        if len(sop) < 3:
            continue
        s = set(sop)
        if any(s <= l for l in contenido):
            continue
        poly = [1]
        for i in sop:
            c = clase[i]
            nuevo = [0] * (len(poly) + len(c) - 1)
            for a, x in enumerate(poly):
                if x:
                    for b, y in enumerate(c):
                        if y:
                            nuevo[a + b] += x * y
            poly = nuevo
        for k, x in enumerate(poly):
            gen[k] += x
    # f[i] = independientes de N^* de tamaño i = generadores de N de tamaño V-i
    f = [gen[V - i] for i in range(d + 1)]
    # h(t) = sum_i f_i t^i (1-t)^(d-i)
    h = [0] * (d + 1)
    for i, fi in enumerate(f):
        if not fi:
            continue
        for k in range(d - i + 1):
            h[i + k] += fi * comb(d - i, k) * (-1) ** k
    return h


# ---------- ideales de orden ----------

class Ideal:
    """Conjunto finito de monomios en tres variables como arreglo booleano."""

    def __init__(self, forma):
        self.a = np.zeros(forma, dtype=bool)


def verificar_ideal(a, h):
    """Devuelve (ok, motivo). Comprueba cierre por divisores, pureza y función de Hilbert."""
    X, Y, Z = a.shape
    # cierre por divisores
    if (a[1:, :, :] & ~a[:-1, :, :]).any():
        return False, "no cerrado en x"
    if (a[:, 1:, :] & ~a[:, :-1, :]).any():
        return False, "no cerrado en y"
    if (a[:, :, 1:] & ~a[:, :, :-1]).any():
        return False, "no cerrado en z"
    ix, iy, iz = np.nonzero(a)
    if len(ix) == 0:
        return False, "vacío"
    if a[-1, :, :].any() or a[:, -1, :].any() or a[:, :, -1].any():
        return False, "arreglo chico"
    grado = ix + iy + iz
    hf = np.bincount(grado)
    if list(map(int, hf)) != list(h):
        return False, "función de Hilbert distinta"
    # maximales: ningún múltiplo inmediato presente
    up = np.zeros_like(a)
    up[:-1] |= a[1:]
    up[:, :-1] |= a[:, 1:]
    up[:, :, :-1] |= a[:, :, 1:]
    mx, my, mz = np.nonzero(a & ~up)
    gm = set((mx + my + mz).tolist())
    if gm != {len(h) - 1}:
        return False, f"no puro: grados maximales {sorted(gm)}"
    return True, "ok"


def escalera(cortes, V):
    """Escalera 2D: unión de cajas [0,c) x [0,V-c) para cada corte propio c (pesos)."""
    return [(c, V - c) for c in cortes]


def construir_pila(w, semilla, filas, forma=None):
    """Pila: semilla (lista de clases colineales) y filas (centro, [grupos en orden]).

    Cada grupo es un conjunto de clases. La fila k pone su escalera en (x,y) con espesor w[centro]
    en z, debajo de lo anterior. Devuelve el arreglo booleano.
    """
    W = sum(w)
    if forma is None:
        forma = (W + 2, W + 2, W + 2)
    a = np.zeros(forma, dtype=bool)
    # alturas: la última fila queda abajo
    usados = set(semilla)
    datos = []
    for centro, grupos in filas:
        V = sum(w[i] for i in usados)
        assert set().union(*grupos) == usados and sum(len(g) for g in grupos) == len(usados)
        cortes = []
        acc = 0
        for g in grupos[:-1]:
            acc += sum(w[i] for i in g)
            cortes.append(acc)
        datos.append((centro, V, cortes))
        usados = usados | {centro}
    z = 0
    for centro, V, cortes in reversed(datos):
        t = w[centro]
        for c in cortes:
            a[:c, :V - c, z:z + t] = True
        z += t
    return a


def paso_transversal(a, wq, cortes, Wtot):
    """Desplaza el ideal wq en y. Pone la escalera de cortes en (x,z) con espesor wq en y."""
    X, Y, Z = a.shape
    b = np.zeros((X, Y + wq, Z), dtype=bool)
    b[:, wq:, :] = a
    for d in cortes:
        b[:d, :wq, :Wtot - d] = True
    return b


# ---------- grupos de una contracción ----------

def grupos_contraccion(rectas, usados, q):
    """Grupos de las clases usadas según las rectas por q."""
    gs = []
    for l in rectas:
        if q in l:
            g = frozenset(l & usados) - {q}
            if g:
                gs.append(g)
    return gs
