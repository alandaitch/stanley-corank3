"""verificador_indep_9p: V1 del barrido de 9 puntos (k = 6).

Autor: Claude Opus 5.5 (IA). Ningún humano revisó este código.

Uso: python3 verificador_indep_9p.py [--max-seg N] [--paso P]
  Lee certs_9p/certs_9p_{0,1,2}.jsonl.gz.
  --paso P: mira solo las líneas con índice global múltiplo de P (muestra).
Reanudable: guarda en verificador_indep_9p_v1.jsonl.
Imprime una línea final de resumen.
"""
import gzip
import json
import os
import sys
import time
from collections import Counter
from itertools import combinations

import z3

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import verificador_indep_geo as G  # noqa: E402

ARCHIVOS = ["certs_9p/certs_9p_%d.jsonl.gz" % j for j in range(3)]


def geo_9p(largas, pos, nfree):
    """N = L ∪ R con |R| = 6, ternas largas y anfitriones de pares."""
    Rpts = [G.rn(i) for i in range(6)]
    T = [tuple(sorted(t)) for t in largas]
    for t in T:
        if len(t) != 3:
            raise ValueError("larga que no es terna")
    for a, b in combinations(T, 2):
        if len(set(a) & set(b)) > 1:
            raise ValueError("ternas con 2 puntos comunes")
    hosts = ["u%d" % i for i in range(len(pos))]
    free = ["f%d" % j for j in range(nfree)]
    Lpts = hosts + free
    if len(Lpts) != 3:
        raise ValueError("L no tiene 3 puntos")
    usados = set()
    lines = [frozenset(Lpts)]
    for t in T:
        lines.append(frozenset(G.rn(i) for i in t))
    for h, grupo in zip(hosts, pos):
        if not grupo:
            raise ValueError("grupo vacío")
        pts = set()
        for pr in grupo:
            pr = tuple(sorted(pr))
            if len(pr) != 2:
                raise ValueError("grupo con algo que no es par")
            if pr in usados:
                raise ValueError("par en dos anfitriones")
            if any(set(pr) <= set(t) for t in T):
                raise ValueError("par dentro de una terna")
            if pts & set(pr):
                raise ValueError("pares no disjuntos")
            pts |= set(pr)
            usados.add(pr)
            lines.append(frozenset([h, G.rn(pr[0]), G.rn(pr[1])]))
    cub = set()
    for l in lines:
        for p, q in combinations(sorted(l), 2):
            cub.add((p, q))
    allp = Rpts + Lpts
    for p, q in combinations(sorted(allp), 2):
        if (p, q) not in cub:
            lines.append(frozenset((p, q)))
    return G.Geo(allp, lines, Lpts, Rpts)


def leer():
    """Genera (índice global, registro)."""
    g = 0
    for f in ARCHIVOS:
        for ln in gzip.open(os.path.join(AQUI, f)):
            yield g, json.loads(ln)
            g += 1


def verificar(r, quitar=None, timeout_ms=300000):
    geo = geo_9p(r["largas"], r["pos"], r["nfree"])
    V = {p: z3.Real(p) for p in geo.points}
    regs, inval, fam = [], [], Counter()
    for i, cons in enumerate(r["construcciones"]):
        if quitar is not None and i in quitar:
            continue
        fam[cons["familia"]] += 1
        try:
            regs.append(G.construir(geo, cons)[0])
        except (G.Invalida, KeyError) as e:
            inval.append((i, str(e)))
    s = z3.Solver()
    s.set("timeout", timeout_ms)
    for p in geo.points:
        s.add(V[p] > 0)
    for x, y in G.camara(r["orden"]):
        s.add(V[x] >= V[y])
    s.add(z3.Not(z3.Or([G.to_z3(f, V) for f in regs])))
    res = s.check()
    out = {"z3": str(res), "fam": dict(fam), "invalidas": inval}
    if res == z3.sat:
        m = s.model()
        out["contra"] = {p: str(m.eval(V[p])) for p in geo.points}
    return out


def main():
    args = sys.argv[1:]
    max_seg, paso = None, 1
    if "--max-seg" in args:
        max_seg = float(args[args.index("--max-seg") + 1])
    if "--paso" in args:
        paso = int(args[args.index("--paso") + 1])
    out = os.path.join(AQUI, "verificador_indep_9p_v1.jsonl")
    hechos = {}
    if os.path.exists(out):
        for ln in open(out):
            x = json.loads(ln)
            hechos[x["g"]] = x
    t0 = time.time()
    cortado = False
    total = 0
    with open(out, "a") as fo:
        for g, r in leer():
            total += 1
            if g % paso or g in hechos:
                continue
            if max_seg and time.time() - t0 > max_seg:
                cortado = True
                continue
            if r.get("orden") != "012345" or r.get("tipo") != "9p":
                rec = {"g": g, "i": r.get("i"), "z3": "error",
                       "msg": "orden o tipo raro", "fam": {}, "invalidas": []}
            else:
                try:
                    rec = verificar(r)
                    rec.update({"g": g, "i": r["i"], "msg": ""})
                except Exception as e:
                    rec = {"g": g, "i": r.get("i"), "z3": "error",
                           "msg": repr(e), "fam": {}, "invalidas": []}
            fo.write(json.dumps(rec) + "\n")
            fo.flush()
            hechos[g] = rec
            if rec["z3"] != "unsat" or rec["invalidas"] or rec["msg"]:
                print("FALLA", g, rec["z3"], rec["msg"], rec["invalidas"][:3],
                      flush=True)
    fam = Counter()
    for x in hechos.values():
        fam.update(x["fam"])
    malos = [g for g, x in hechos.items() if x["z3"] != "unsat"
             or x["invalidas"] or x["msg"]]
    print("RESUMEN_9P lineas=%d hechas=%d unsat=%d fallas=%d construcciones=%s%s"
          % (total, len(hechos),
             sum(x["z3"] == "unsat" for x in hechos.values()), len(malos),
             dict(fam), " (cortado por tiempo)" if cortado else ""))
    if malos:
        print("FALLAS:", sorted(malos)[:50])


if __name__ == "__main__":
    main()
