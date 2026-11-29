"""Teorema 7 y Regla A, construccion propia.

Uso: python3 t7.py familia instancias semilla [modo]
modo: medio (medio al azar), reglaA, ambos.
Pesos lex: a_x = W0 + 2^r(x) (desvios superincrecientes), W0 > (m-2) * 2^(m-1).
"""
import random
import sys
import json
import rgeo


def familia(nombre):
    if nombre == "fano":
        return [rgeo.fano()]
    if nombre == "ag23":
        return [rgeo.ag23()]
    if nombre == "sts13":
        return [rgeo.sts13()]
    if nombre == "sts15":
        return [rgeo.sts15()]
    if nombre.startswith("cat"):
        m = int(nombre[3:])
        return rgeo.catalogo(m)
    if nombre.startswith("sub"):
        # restricciones al azar de STS(15): se arman en tiempo de uso
        return None
    raise ValueError(nombre)


def pesos_lex(m, rng, base=None):
    r = list(range(m))
    rng.shuffle(r)
    W0 = (m - 2) * 2 ** (m - 1) + 1 + rng.randint(0, 5) if base is None else base
    return [W0 + 2 ** r[x] for x in range(m)]


def pila_r1(geo, p, a):
    """Orden de borrado: p y despues el mas pesado. Devuelve centros."""
    Q = set(range(geo.m))
    cen = []
    c = p
    while geo.rango3(Q):
        cen.append(c)
        Q = Q - {c}
        if not Q:
            break
        c = max(Q, key=lambda x: a[x])
    return cen


def ordenes_regla(geo, cen, a, rng, modo):
    Q = set(range(geo.m))
    ords = []
    for s, c in enumerate(cen):
        bl = geo.bloques(c, Q)
        Q = Q - {c}
        h = max(Q, key=lambda x: a[x])           # q_s: mas pesado de Q_(s+1)
        G = [B for B in bl if h in B][0]
        resto = [B for B in bl if B is not G]
        fuera = [x for B in resto for x in B]
        h2 = max(fuera, key=lambda x: a[x])
        U = [B for B in resto if h2 in B][0]
        med = [B for B in resto if B is not U]
        if modo == "reglaA":
            med.sort(key=lambda B: max(a[x] for x in B))
        else:
            rng.shuffle(med)
        ords.append([G] + med + [U])
    return ords


def ternas(geo, cen, a):
    """Lista de (s, daniña) para las transiciones s con terna."""
    Q = set(range(geo.m))
    out = []
    for s in range(len(cen) - 1):
        c = cen[s]
        bl = geo.bloques(c, Q)
        Q1 = Q - {c}
        q = cen[s + 1]
        Q2 = Q1 - {q}
        hp = max(Q2, key=lambda x: a[x])
        G = [B for B in bl if q in B][0]
        if hp in G:
            otros_pares = sum(1 for B in bl if len(B) == 2 and B is not G)
            out.append((s, otros_pares > 0))
        Q = Q1
    return out


def main():
    fam, n_inst, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modo = sys.argv[4] if len(sys.argv) > 4 else "ambos"
    rng = random.Random(seed)
    geos = familia(fam)
    st = dict(inst=0, centros=0, sin_daniña=0, pilas_medio=0, fallas_medio=0,
              pilas_A=0, fallas_A=0, inst_con_centro_bueno=0, inst_A_algun=0,
              con_daniña=0, daniña_A_anida=0, sin_terna=0, terna_no_dan=0, fallas_det=[])
    for it in range(n_inst):
        g = rng.choice(geos)
        a = pesos_lex(g.m, rng)
        st["inst"] += 1
        algun_bueno = False
        algun_A = False
        for p in range(g.m):
            if not g.rango3(set(range(g.m)) - {p}):
                continue
            st["centros"] += 1
            cen = pila_r1(g, p, a)
            ts = ternas(g, cen, a)
            dan = any(d for _, d in ts)
            ordA = ordenes_regla(g, cen, a, rng, "reglaA")
            okA, _ = rgeo.pila_anidada(g, cen, ordA, a)
            if okA:
                algun_A = True
            if not dan:
                algun_bueno = True
                st["sin_daniña"] += 1
                if not ts:
                    st["sin_terna"] += 1
                else:
                    st["terna_no_dan"] += 1
                st["pilas_A"] += 1
                if not okA:
                    st["fallas_A"] += 1
                    st["fallas_det"].append(("A", a, p))
                if modo in ("medio", "ambos"):
                    for _ in range(2):
                        om = ordenes_regla(g, cen, a, rng, "medio")
                        ok, why = rgeo.pila_anidada(g, cen, om, a)
                        st["pilas_medio"] += 1
                        if not ok:
                            st["fallas_medio"] += 1
                            st["fallas_det"].append(("M", a, p, why))
            else:
                st["con_daniña"] += 1
                if okA:
                    st["daniña_A_anida"] += 1
        st["inst_con_centro_bueno"] += algun_bueno
        st["inst_A_algun"] += algun_A
        if not algun_A:
            st.setdefault("sin_A", []).append(a)
    st["fallas_det"] = st["fallas_det"][:5]
    print(fam, json.dumps(st))


if __name__ == "__main__":
    main()
