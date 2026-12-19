"""gp5_4_ag_constr: construcciones explícitas para gp5 4.

Trabajo de una IA. Ningún humano revisó este código.

Pila QF (cuadrángulo tipo Fano, rótulos (a, b, c, d)):
  X = u_ab = u_cd, Y = u_ad = u_bc, Z = u_ac = u_bd.
  pi_a = [{b,X}] [{d,Y}] S [{c,Z}]
  pi_b = [X]     [{d,Z}] S [{c,Y}]
  pi_c = [{d,X}] [Z]     S [Y]
  pi_d = [X]     [Z]     S [Y]
S = resto de L (libres) en orden fijo. Los puntos ausentes tienen peso 0
y se omiten. Bordes de ranura: b0 (frente), b1, b2, b3 (antes de la
ranura 4), b4 (final).

Modos para e:
  'primero': etapas e, a, b, c, d (relevo, Lema EP). h_a en b0, h_b en b1,
             h_d en b2, h_c en b4. El Lema EP pide cada h_i justo DESPUÉS de
             la clase de r_i. El borde b1 no es seguro en b -> c (la ficha d
             pasa de la ranura 2 a la 1): hace falta a(h_b) = 0 u otra condición.
  'ultimo':  etapas a, b, c, d, e (Lema EU). Bloque B = (h_a, h_b, h_c, h_d)
             en b0; en la etapa de s_i, e va con h_{s_i}.
Cada función devuelve la lista de etapas (q, pi) con pi lista de frozensets
de puntos presentes, lista para check_1axis.
"""
from gp5_4_ag_lib import FANO

FANO_OF = {}
for X, prs in FANO.items():
    for pr in prs:
        FANO_OF[frozenset(pr)] = X


def fano(p, q):
    return FANO_OF[frozenset((p, q))]


def H(r):
    return "h" + r[1]


def _clean(geo, seq):
    """seq: lista de conjuntos (posiblemente con ausentes). Quita ausentes y vacíos."""
    pres = set(geo.points)
    out = []
    for c in seq:
        c2 = frozenset(x for x in c if x in pres)
        if c2:
            out.append(c2)
    return out


def qf_base(lab):
    a, b, c, d = lab
    X, Y, Z = fano(a, b), fano(a, d), fano(a, c)
    return X, Y, Z


def qf_orders(geo, lab, ins=None, S=None, inc_e=None):
    """Órdenes de las 4 etapas de N' con inserciones en bordes.
    ins: dict borde -> lista de conjuntos a insertar (igual en todas las etapas).
    inc_e: dict etapa_idx -> punto h al que se une e en esa etapa (o None)."""
    a, b, c, d = lab
    X, Y, Z = qf_base(lab)
    if S is None:
        S = [x for x in geo.L if x not in (X, Y, Z) and x[0] != "h"]
    ins = ins or {}
    slots = [
        [{b, X}, {d, Y}, {c, Z}],
        [{X}, {d, Z}, {c, Y}],
        [{d, X}, {Z}, {Y}],
        [{X}, {Z}, {Y}],
    ]
    out = []
    for i, (s1, s2, s4) in enumerate(slots):
        seq = []
        seq += ins.get("b0", [])
        seq.append(s1)
        seq += ins.get("b1", [])
        seq.append(s2)
        seq += ins.get("b2", [])
        seq += [{x} for x in S]
        seq += ins.get("b3", [])
        seq.append(s4)
        seq += ins.get("b4", [])
        out.append(seq)
    return out


def merge_e(seq, hname):
    """Une e a la clase que contiene hname (o agrega {e} si h ausente: se
    pone {e, hname} y _clean quita hname si falta)."""
    res = []
    for cl in seq:
        cl = set(cl)
        if hname in cl:
            cl.add("e")
        res.append(cl)
    return res


def build(geo, lab, mode):
    a, b, c, d = lab
    X, Y, Z = qf_base(lab)
    if mode == "sin_e":
        orders = qf_orders(geo, lab)
        return [(q, _clean(geo, o)) for q, o in zip(lab, orders)]
    if mode == "primero":
        ins = {"b0": [{H(a)}], "b1": [{H(b)}], "b2": [{H(d)}], "b4": [{H(c)}]}
        orders = qf_orders(geo, lab, ins)
        S = [x for x in geo.L if x not in (X, Y, Z) and x[0] != "h"]
        pe = [{a, H(a)}, {X}, {b, H(b)}, {Y}, {d, H(d)}] + [{x} for x in S] + [{Z}, {c, H(c)}]
        st = [("e", _clean(geo, pe))]
        st += [(q, _clean(geo, o)) for q, o in zip(lab, orders)]
        return st
    if mode == "ultimo":
        Bk = [{H(a)}, {H(b)}, {H(c)}, {H(d)}]
        orders = qf_orders(geo, lab, {"b0": Bk})
        st = []
        for i, (q, o) in enumerate(zip(lab, orders)):
            o2 = merge_e(o, H(lab[i]))
            # si h_{s_i} está ausente, la clase {h, e} queda {e}
            st.append((q, _clean(geo, o2)))
        st.append(("e", _clean(geo, orders[3])))
        return st
    if mode == "primero_espejo":
        # etapas e, a, b, c, d. h_b en b0, h_d en b1, h_c en b3, h_a en b4.
        # Cada h_i queda justo ANTES de la clase de r_i en pi_a.
        ins = {"b0": [{H(b)}], "b1": [{H(d)}], "b3": [{H(c)}], "b4": [{H(a)}]}
        orders = qf_orders(geo, lab, ins)
        S = [x for x in geo.L if x not in (X, Y, Z) and x[0] != "h"]
        pe = [{b, H(b)}, {X}, {d, H(d)}, {Y}] + [{x} for x in S] + [{c, H(c)}, {Z}, {a, H(a)}]
        st = [("e", _clean(geo, pe))]
        st += [(q, _clean(geo, o)) for q, o in zip(lab, orders)]
        return st
    if mode == "tercero":
        # etapas a, b, c, e, d. B = (h_a, h_b, h_c) al frente; h_d justo
        # después de B (antes de la ranura de X). Etapa e:
        # [h_a, h_b, h_c, {d, h_d}, X, Z, S, Y].
        Bk = [{H(a)}, {H(b)}, {H(c)}, {H(d)}]
        orders = qf_orders(geo, lab, {"b0": Bk})
        st = []
        for i in range(3):
            st.append((lab[i], _clean(geo, merge_e(orders[i], H(lab[i])))))
        S = [x for x in geo.L if x not in (X, Y, Z) and x[0] != "h"]
        pe = [{H(a)}, {H(b)}, {H(c)}, {d, H(d)}, {X}, {Z}] + [{x} for x in S] + [{Y}]
        st.append(("e", _clean(geo, pe)))
        st.append((d, _clean(geo, orders[3])))
        return st
    raise ValueError(mode)


def qf_conditions(a_, lab):
    """Condiciones del Lema QF (pesos ausentes = 0)."""
    a, b, c, d = lab
    X, Y, Z = qf_base(lab)
    w = lambda p: a_.get(p, 0)
    return w(Y) <= w(Z) <= w(Y) + w(b) and w(Z) <= w(c)
