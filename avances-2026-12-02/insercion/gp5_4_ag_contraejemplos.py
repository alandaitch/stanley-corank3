"""gp5_4_ag_contraejemplos: rechequea los contraejemplos del informe.

Trabajo de una IA. Ningún humano revisó este código.
Cada caso imprime OK si el contraejemplo se confirma.
"""
from itertools import permutations
from gp5_4_ag_lib import Geo, QUAD, check_1axis, full_check_1axis
from gp5_4_ag_buscar import search
from gp5_4_ag_constr import _clean, qf_orders, qf_base, H


def c1():
    """Cuadrángulo tipo Fano sin pila (P1) en 1 eje; con e sí hay pila."""
    g0 = Geo({"A", "B", "C"}, 0, with_e=False)
    a = {"r1": 6, "r2": 3, "r3": 2, "r4": 1, "A": 5, "B": 19, "C": 12}
    sin = not search(g0, a)
    con = True
    for w in (1, 4, 20):
        b = dict(a)
        b["e"] = w
        g = Geo({"A", "B", "C"}, 0)
        r = search(g, b)
        con = con and bool(r) and full_check_1axis(g, b, r[0][1])[0]
    print("C1 cuadrángulo sin pila, con e (pesos 1, 4, 20) con pila:", "OK" if sin and con else "NO")


def c2():
    """e primero y el más pesado segundo: ningún orden de clases sirve."""
    g = Geo({"A", "B", "C", "h4"}, 0)
    a = {"r1": 1, "r2": 2, "r3": 4, "r4": 8, "e": 3, "A": 9, "B": 17, "C": 4, "h4": 4}
    sig = [("e", "r4") + p for p in permutations(("r1", "r2", "r3"))]
    none = not search(g, a, sigmas=sig)
    other = search(g, a)
    print("C2 'e primero, más pesado segundo' imposible; otra pila existe:",
          "OK" if none and other else "NO", other[0][0] if other else None)


def c3():
    """Relevo con h_i ANTES de la clase de r_i: falla el Lema 4 en e -> a."""
    g = Geo({"A", "h1", "h2", "h3"}, 1)
    a = {"r1": 4, "r2": 7, "r3": 1, "r4": 9, "e": 4, "A": 30, "h1": 8, "h2": 9,
         "h3": 36, "f1": 6}
    lab = ("r4", "r3", "r1", "r2")
    A_, b, c, d = lab
    X, Y, Z = qf_base(lab)
    ins = {"b0": [{H(A_)}, {H(b)}], "b2": [{H(d)}], "b4": [{H(c)}]}
    orders = qf_orders(g, lab, ins)
    S = [x for x in g.L if x not in (X, Y, Z) and x[0] != "h"]
    pe = [{A_, H(A_)}, {b, H(b)}, {X}, {Y}, {d, H(d)}] + [{x} for x in S] + [{Z}, {c, H(c)}]
    st = [("e", _clean(g, pe))] + [(q, _clean(g, o)) for q, o in zip(lab, orders)]
    ok, msg = check_1axis(g, a, st)
    print("C3 h_b antes de {b,X} en el relevo falla:", "OK" if not ok else "NO", msg)


def c4():
    """Borde b1 inseguro en b -> c: h libre entre ranura 1 y 2."""
    g = Geo({"A", "B", "C"}, 1, with_e=False)
    # rótulo (r1, r2, r3, r4): X = A, Y = C, Z = B. QF: C <= B <= C + a(r2), B <= a(r3)
    a = {"r1": 9, "r2": 5, "r3": 4, "r4": 1, "A": 7, "B": 3, "C": 2, "f1": 20}
    lab = ("r1", "r2", "r3", "r4")
    base = qf_orders(g, lab, S=[])
    st0 = [(q, _clean(g, o)) for q, o in zip(lab, base)]
    st0 = [(q, pi + [frozenset({"f1"})]) for q, pi in st0]
    ok0 = check_1axis(g, a, st0)[0]
    ins = qf_orders(g, lab, {"b1": [{"f1"}]}, S=[])
    st1 = [(q, _clean(g, o)) for q, o in zip(lab, ins)]
    ok1, msg = check_1axis(g, a, st1)
    print("C4 libre al final sirve, libre en b1 falla:", "OK" if ok0 and not ok1 else "NO", msg)


def c5():
    """Un punto libre no siempre rescata al cuadrángulo."""
    g = Geo({"A", "B", "C"}, 1, with_e=False)
    a = {"r1": 6, "r2": 5, "r3": 2, "r4": 1, "A": 8, "B": 25, "C": 16, "f1": 7}
    print("C5 cuadrángulo + 1 libre sin pila (P1):", "OK" if not search(g, a) else "NO")


def c6():
    """e segundo (relevo) con el resto decreciente: falla en una base dura."""
    g = Geo({"A", "B", "C"}, 0)
    a = {"r1": 10, "r2": 7, "r3": 2, "r4": 1, "A": 11, "B": 28, "C": 29, "e": 4}
    bad = True
    for x in QUAD:
        rest = sorted([y for y in QUAD if y != x], key=lambda p: (-a[p], p))
        if search(g, a, sigmas=[tuple([x, "e"] + rest)]):
            bad = False
    r = search(g, a)
    print("C6 e segundo falla, otra pila existe:", "OK" if bad and r else "NO", r[0][0] if r else None)


if __name__ == "__main__":
    c1()
    c2()
    c3()
    c4()
    c5()
    c6()
