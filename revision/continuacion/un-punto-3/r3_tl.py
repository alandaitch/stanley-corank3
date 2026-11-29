"""Revisor, ronda 3. Construccion propia de las regiones a partir de un certificado TX'/TL
(formato de solucion de puentes_largos.ranuras_largas: solo se leen los numeros).
Las regiones siguen el texto de las secciones 9 y 14, no el codigo del autor."""
from r3_base import geometria


def regiones_tl(orden, sol):
    t, g, h, L = geometria(orden)
    regs = []
    izq = {j: 0 for j in range(2, t + 1)}
    der = {j: 0 for j in range(2, t + 1)}
    usados = set()
    for v in sol:
        if v[0] != "z":
            continue
        J, s, a, c = v[1]
        P = v[1]
        usados.add(v)
        der[J] += a
        izq[J - s] += c
        for j in range(J - s + 1, J):
            izq[j] += g[j]
        x0 = L[J - 1] - a
        d = {i: L[i] - x0 for i in range(J - s, J)}
        u0 = d[J - s] + c
        k0 = L[J - s] + (1 if c >= 2 else 0) - x0
        if ("k0", P) in sol:  # variante TP: k1 en {a, a+1} (desplazamiento 0 o 1 sobre L_{J-s})
            k0 = L[J - s] + sol[("k0", P)] - x0
            usados.add(("k0", P))
        est = []
        seq = [(u0,)] * sol.get(("Yp", P, "f0"), 0)
        usados.add(("Yp", P, "f0"))
        for k in range(u0 - 1, k0 - 1, -1):
            r = sol.get(("r", P, "f0", k), 0)
            assert r >= 1, ("fase0 sin fila", P, k)
            usados.add(("r", P, "f0", k))
            seq += [(k, u0 - k)] * r
        H0 = h[J - s]
        assert len(seq) <= H0
        est += [tuple([1] * u0)] * (H0 - len(seq)) + seq
        for i in range(J - s, J - 1):
            nom = "b%d" % i
            Yi = sol.get(("Yp", P, nom), 0)
            usados.add(("Yp", P, nom))
            assert Yi >= 1
            seq = [(d[i],)] * Yi
            for k in range(d[i] - 1, d[i + 1], -1):
                r = sol.get(("r", P, nom, k), 0)
                assert r >= 1
                usados.add(("r", P, nom, k))
                seq += [(k, d[i] - k)] * r
            assert len(seq) == g[i], ("franja", P, i, len(seq), g[i])
            est += seq
        est += [(a,)] * g[J - 1]
        assert len(est) == h[J]
        regs.append((x0, est))
    for j in range(2, t + 1):
        H = h[j]
        pos = L[j] + izq[j]
        for v, n in sol.items():
            if v[0] != "n" or v[1] != j:
                continue
            usados.add(v)
            ty = v[2]
            if ty[0] == "d":
                u, k0, k1 = ty[1:]
                Y = sol.get(("Y", j, ty), 0)
                usados.add(("Y", j, ty))
                ks = list(range(k0, k1 - 1, -1))
                Z = {}
                for k in ks:
                    Z[k] = sol.get(("Z", j, ty, k), 0)
                    usados.add(("Z", j, ty, k))
                    assert Z[k] >= n
                # reparto: cada ranura una fila por estado, luego el resto hasta H
                reps = [{k: 1 for k in ks} for _ in range(n)]
                ys = [0] * n
                rest = {k: Z[k] - n for k in ks}
                for i in range(n):
                    libre = H - len(ks)
                    assert libre >= 0
                    for k in ks:
                        x = min(rest[k], libre)
                        reps[i][k] += x
                        rest[k] -= x
                        libre -= x
                    ys[i] = min(Y, libre)
                    Y -= ys[i]
                assert Y == 0 and all(r == 0 for r in rest.values())
                for i in range(n):
                    seq = []
                    for k in ks:
                        seq += [(k, u - k)] * reps[i][k]
                    seq += [(u,)] * ys[i]
                    regs.append((pos, [tuple([1] * u)] * (H - len(seq)) + seq))
                    pos += u
            else:
                kap = ty
                u = sum(kap)
                X = sol.get(("X", j, kap), 0)
                Y = sol.get(("Y", j, kap), 0)
                usados.add(("X", j, kap))
                usados.add(("Y", j, kap))
                for _ in range(n):
                    y = min(Y, H)
                    Y -= y
                    x = min(X, H - y)
                    X -= x
                    regs.append((pos, [tuple([1] * u)] * (H - x - y) + [tuple(kap)] * x + [(u,)] * y))
                    pos += u
                assert X == 0 and Y == 0
        fin = L[j] + g[j] - der[j]
        assert pos <= fin, ("ancho torre", j)
        if fin > pos:
            regs.append((pos, [tuple([1] * (fin - pos))] * H))
    sobrantes = [v for v in sol if v not in usados and sol[v]]
    assert not sobrantes, sobrantes
    return regs
