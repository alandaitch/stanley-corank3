"""Certificados de una hoja (pila uniforme, Lema U1) con criterio propio.
Modos:
  fano            todos los 5040 ordenes de Fano
  ag23 K sem      840 representantes de orbitas de AG(2,3); en los que no tienen hoja unica,
                  K pesos al azar del cono G_rho (con empates y bordes) contra la busqueda numerica
  geo NOMBRE [parte partes]  todos los ordenes de una geometria de rev3_pesos (8 puntos: 40320)
"""
import itertools
import json
import random
import sys
import time

from rev3_lib import ag23, buscar, compat_numerica, compat_unif, fano, orden_borrado, pisos


def hoja(g, rango, primero=False):
    out = []
    for p1 in sorted(range(g.m), key=lambda x: -rango[x]):
        P = pisos(g, orden_borrado(g, p1, rango))
        if buscar(P, compat_unif(P, rango)) is not None:
            out.append(p1)
            if primero:
                break
    return out


def pesos_cono(rango, rnd):
    m = len(rango)
    pr = sorted(range(m), key=lambda x: rango[x])
    modo = rnd.randrange(4)
    if modo == 0:
        vals = sorted((rnd.randint(1, 60) for _ in range(m)), reverse=True)  # con empates posibles
    elif modo == 1:
        vals = sorted(rnd.sample(range(1, 61), m), reverse=True)
    elif modo == 2:  # casi iguales
        D = rnd.choice([1, 2, 3, 5])
        e = sorted((rnd.randint(0, D) for _ in range(m)), reverse=True)
        w0 = (m - 2) * D + 1
        vals = [w0 + x for x in e]
    else:  # bordes: pocos valores distintos (caras del cono)
        k = rnd.randint(1, 4)
        cortes = sorted(rnd.sample(range(1, m), k - 1)) + [m]
        vs = sorted(rnd.sample(range(1, 61), k), reverse=True)
        vals, j = [], 0
        for i in range(m):
            while i >= cortes[j]:
                j += 1
            vals.append(vs[j])
    a = [0] * m
    for k, x in enumerate(pr):
        a[x] = vals[k]
    return a


def main():
    modo = sys.argv[1]
    t0 = time.time()
    if modo == "fano":
        g = fano()
        sin = 0
        for perm in itertools.permutations(range(7)):
            if not hoja(g, list(perm)):
                sin += 1
        print("fano ordenes 5040 sin hoja unica", sin, "seg", round(time.time() - t0, 1))
        return
    if modo == "geo":
        from rev3_pesos import geometria
        g = geometria(sys.argv[2])
        sin = []
        n = 0
        parte, partes = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, 1)
        for i, perm in enumerate(itertools.permutations(range(g.m))):
            if i % partes != parte:
                continue
            n += 1
            if not hoja(g, list(perm), True):
                sin.append(list(perm))
        print(sys.argv[2], "ordenes", n, "sin hoja unica", len(sin), sin[:3], "seg", round(time.time() - t0, 1))
        return
    if modo == "ag23":
        K, sem = int(sys.argv[2]), int(sys.argv[3])
        rnd = random.Random(sem)
        g = ag23()
        A, B = 0, 1
        z = g.tercero[A][B]
        res = {"reps": 0, "hoja": 0, "sin_hoja": [], "pesos_ok": 0, "pesos_falla": []}
        for C in range(9):
            if C in (A, B, z):
                continue
            otros = [x for x in range(9) if x not in (A, B, z, C)]
            # rangos 2..8 para z, C y otros, con C antes que todos los otros
            for pos in itertools.permutations(range(2, 9)):
                asig = dict(zip([z, C] + otros, pos))
                if any(asig[C] > asig[o] for o in otros):
                    continue
                rango = [0] * 9
                rango[A], rango[B] = 0, 1
                for x, r in asig.items():
                    rango[x] = r
                # unicidad: cada orbita una vez (C fijo por orbita pide fijar C; tomamos C minimo)
                res["reps"] += 1
                hs = hoja(g, rango)
                if hs:
                    res["hoja"] += 1
                    continue
                res["sin_hoja"].append(rango)
                for _ in range(K):
                    a = pesos_cono(rango, rnd)
                    ok = False
                    for p1 in range(9):
                        P = pisos(g, orden_borrado(g, p1, rango))
                        if buscar(P, compat_numerica(P, a)) is not None:
                            ok = True
                            break
                    if ok:
                        res["pesos_ok"] += 1
                    else:
                        res["pesos_falla"].append([rango, a])
                        print("FALLA", rango, a, flush=True)
            break  # un solo C alcanza: AGL(2,3) es transitivo sobre ternas no colineales
        res["seg"] = round(time.time() - t0, 1)
        json.dump(res, open("unif_ag23_%d.json" % sem, "w"), indent=1)
        print({k: (len(v) if isinstance(v, list) else v) for k, v in res.items()})


if __name__ == "__main__":
    main()
