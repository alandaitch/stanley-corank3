"""Experimento 5: familias de ordenes de borrado, pila real contra pila virtual (PVE).

Para cada instancia y cada familia de ordenes se registra:
  real_alguno / real_todos : existe pila real anidada para algun / todo orden de la familia.
  pve_alguno  / pve_todos  : lo mismo con pila virtual con espesores (pve_directo2).
Familias:
  desc   peso no creciente; los empates se recorren en todos sus ordenes (tope).
  asc    peso no decreciente, igual con empates.
  libre  todos los ordenes (prefijos hasta resto colineal), tope por muestreo.
  l0desc recta final de masa maxima; borrado decreciente fuera de ella (Conjetura P).
  l0libre recta final de masa maxima; cualquier orden fuera de ella.
  lxdesc cualquier recta final; borrado decreciente fuera de ella (Conjetura P4).
Uso:
  python3 exp_ordenes.py exhaustivo m pesomax familias [desde hasta]
  python3 exp_ordenes.py azar fuente cantidad semilla familias
"""
import itertools
import json
import os
import random
import sys
import time

from geom import Geo, catalogo, hvec_subsets, pesos_azar
from pilas import Buscador, verificar_ideal
from pve_directo import buscar_directo2, ideal_pve

TOPE = 60


def prefijo(g, o):
    Q = (1 << g.m) - 1
    pref = []
    for j in o:
        Q &= ~(1 << j)
        pref.append(j)
        if g.collinear(Q):
            break
    return tuple(pref)


def ordenes(g, fam, rng):
    m = g.m
    if fam.startswith("l0") or fam == "lxdesc":
        # recta final L0 de masa maxima (lxdesc: cualquier recta); se borran los puntos fuera de L0
        K = max(g.w(msk) for msk in g.lmask)
        out = []
        for msk in sorted(g.lmask, key=lambda x: -g.w(x)):
            if g.w(msk) != K and fam != "lxdesc":
                continue
            fuera = [i for i in range(m) if not msk >> i & 1]
            if fam in ("l0desc", "lxdesc"):
                vals = sorted({g.a[i] for i in fuera}, reverse=True)
                bloques = [[i for i in fuera if g.a[i] == v] for v in vals]
                prods = list(itertools.islice(itertools.product(
                    *[itertools.permutations(b) for b in bloques]), TOPE))
                cand = [tuple(sum((list(p) for p in pr), [])) for pr in prods]
            else:
                cand = list(itertools.islice(itertools.permutations(fuera), TOPE))
                if len(fuera) > 5:
                    cand = [tuple(rng.sample(fuera, len(fuera))) for _ in range(TOPE)]
            out.extend(cand)
        return list(dict.fromkeys(out))
    if fam in ("desc", "asc"):
        vals = sorted(set(g.a), reverse=(fam == "desc"))
        bloques = [[i for i in range(m) if g.a[i] == v] for v in vals]
        tot = 1
        for b in bloques:
            for t in range(2, len(b) + 1):
                tot *= t
        if tot <= TOPE:
            prods = itertools.product(*[itertools.permutations(b) for b in bloques])
            base = [sum((list(p) for p in pr), []) for pr in prods]
        else:
            base = []
            for _ in range(TOPE):
                base.append(sum((rng.sample(b, len(b)) for b in bloques), []))
    else:
        if m <= 6:
            base = list(itertools.permutations(range(m)))
        else:
            base = [rng.sample(range(m), m) for _ in range(TOPE * 4)]
    vistos = []
    s = set()
    for o in base:
        p = prefijo(g, o)
        if p not in s:
            s.add(p)
            vistos.append(p)
    return vistos


SOLO_REAL = os.environ.get("SOLO_REAL") == "1"


def evaluar(g, fam, rng, h, est, ej):
    ords = ordenes(g, fam, rng)
    if SOLO_REAL:
        ok = any(Buscador(g, rc="fijo", orden=list(o)).resolver() is not None for o in ords)
        key = fam + "_real_alguno_falla"
        est[key] = est.get(key, 0) + (0 if ok else 1)
        if not ok and len(ej.setdefault(fam + "_real_no", [])) < 5:
            ej[fam + "_real_no"].append(dict(big=g.big, a=g.a))
        return
    ra = rt = pa = pt = False
    rt, pt = True, True
    for o in ords:
        real = Buscador(g, rc="fijo", orden=list(o)).resolver() is not None
        if real:
            pve = True
        else:
            taus = [g.a[j] for j in o]
            r, _ = buscar_directo2(h, taus)
            pve = r is not None
            if pve and est["verificados"] < 200:
                assert verificar_ideal(ideal_pve(g.n, taus, r), h) == "ok"
                est["verificados"] += 1
            if not pve and len(ej.setdefault(fam + "_pve_no", [])) < 4:
                ej[fam + "_pve_no"].append(dict(big=g.big, a=g.a, orden=list(o)))
        ra |= real
        rt &= real
        pa |= pve
        pt &= pve
    for k, v in (("real_alguno", ra), ("real_todos", rt), ("pve_alguno", pa), ("pve_todos", pt)):
        key = fam + "_" + k + "_falla"
        est[key] = est.get(key, 0) + (0 if v else 1)
    if not pa and len(ej.setdefault(fam + "_sin_ningun_pve", [])) < 4:
        ej[fam + "_sin_ningun_pve"].append(dict(big=g.big, a=g.a))


def main():
    modo = sys.argv[1]
    est = dict(instancias=0, verificados=0)
    ej = {}
    t0 = time.time()
    if modo == "exhaustivo":
        m, wmax, fams = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4].split(",")
        cat = catalogo(m)
        lo = int(sys.argv[5]) if len(sys.argv) > 5 else 0
        hi = int(sys.argv[6]) if len(sys.argv) > 6 else len(cat)
        rng = random.Random(0)
        gen = ((m, cat[i], a) for i in range(lo, min(hi, len(cat)))
               for a in itertools.product(range(1, wmax + 1), repeat=m))
    else:
        from exp_adversario import geometria
        fuente, cant, seed, fams = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5].split(",")
        rng = random.Random(seed)

        def gen_azar():
            for _ in range(cant):
                if fuente.startswith("cat"):
                    mm = int(fuente[3:])
                    big = rng.choice(catalogo(mm))
                else:
                    mm, big = geometria(fuente, rng)
                yield mm, big, pesos_azar(mm, rng, rng.choice(["u3", "u5", "geo", "pocos"]))
        gen = gen_azar()
    for m, big, a in gen:
        g = Geo(m, big, a)
        if g.n > 45:
            continue
        h = None if SOLO_REAL else hvec_subsets(g)
        est["instancias"] += 1
        for fam in fams:
            evaluar(g, fam, rng, h, est, ej)
    est["segundos"] = round(time.time() - t0, 1)
    est["ejemplos"] = ej
    est["argumentos"] = sys.argv[1:]
    print(json.dumps(est, ensure_ascii=False))


if __name__ == "__main__":
    main()
