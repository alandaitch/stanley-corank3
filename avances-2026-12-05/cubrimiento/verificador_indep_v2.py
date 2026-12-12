"""verificador_indep_v2: solidez por muestreo con la biblioteca de la tercera IA.

Autor: Claude Opus 5.5 (IA). Ningún humano revisó este código.

Uso: python3 verificador_indep_v2.py TIPO DIR FRAC_PILAS [--max-seg N]
       [--k K] [--semilla S] [--frac-archivos F]
Por cada construcción elegida busca hasta K puntos enteros dentro de la
región y de la cámara. Pilas: check_1axis y, con masa <= 90,
full_check_1axis. D: full_check_3axis con masa <= 85 (todas las D).
Reanudable: guarda en verificador_indep_v2_<TIPO>_<DIR>.jsonl.
"""
import gzip
import json
import os
import random
import sys
import time
import zlib
from collections import Counter

import z3

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02",
                                "insercion"))
import verificador_indep_geo as G  # noqa: E402
import gp5_4_ag_lib as LIB  # noqa: E402

CAP1 = 90
CAP3 = 85


def muestrear(geo, f, orden, cap, k, rng, intentos_rech=400):
    """Hasta k puntos enteros distintos en región ∩ cámara con masa <= cap."""
    pts = geo.points
    cam = G.camara(orden)
    out = []
    vistos = set()
    # 1) rechazo
    for _ in range(intentos_rech):
        if len(out) >= k:
            return out
        top = rng.choice([4, 6, 9, 12])
        a = {p: rng.randint(1, top) for p in pts}
        Rord = [G.rn(int(c)) for c in orden]
        vals = sorted((a[p] for p in Rord), reverse=True)
        for p, v in zip(Rord, vals):
            a[p] = v
        if sum(a.values()) > cap:
            continue
        t = tuple(a[p] for p in pts)
        if t in vistos:
            continue
        if G.eval_f(f, a):
            vistos.add(t)
            out.append(a)
    # 2) z3 con cajas al azar
    V = {p: z3.Int(p) for p in pts}
    base = [V[p] >= 1 for p in pts] + [z3.Sum(list(V.values())) <= cap]
    base += [V[x] >= V[y] for x, y in cam]
    reg = G.to_z3(f, V)
    for intento in range(3 * k + 3):
        if len(out) >= k:
            break
        s = z3.Solver()
        s.set("timeout", 20000)
        s.set("random_seed", rng.randint(0, 10 ** 6))
        s.add(base)
        s.add(reg)
        for t in vistos:
            s.add(z3.Or([V[p] != v for p, v in zip(pts, t)]))
        if intento < 2 * k:
            for p in pts:
                if rng.random() < 0.5:
                    s.add(V[p] >= rng.randint(1, 6))
        r = s.check()
        if r != z3.sat:
            if intento >= 2 * k:
                break
            continue
        m = s.model()
        a = {p: m.eval(V[p]).as_long() for p in pts}
        t = tuple(a[p] for p in pts)
        vistos.add(t)
        out.append(a)
    return out


def chequear(geo, datos, a):
    """Devuelve (nivel, ok, msg). nivel: '1axis', 'full1', 'full3'."""
    n = sum(a.values())
    tipo, st = datos
    if tipo == "pila":
        ok, msg = LIB.check_1axis(geo, a, st)
        if not ok:
            return "1axis", False, msg
        if n <= CAP1:
            ok, msg = LIB.full_check_1axis(geo, a, st)
            return "full1", ok, msg
        return "1axis", True, ""
    if n > CAP3:
        return "sin_masa", True, ""
    ok, msg = LIB.full_check_3axis(geo, a, st)
    return "full3", ok, msg


def main():
    args = sys.argv[1:]
    opts = {"--max-seg": None, "--k": "3", "--semilla": "1",
            "--frac-archivos": "1"}
    for o in list(opts):
        if o in args:
            i = args.index(o)
            opts[o] = args[i + 1]
            del args[i:i + 2]
    tipo, d, frac = args[0], args[1].rstrip("/"), float(args[2])
    k = int(opts["--k"])
    fa = float(opts["--frac-archivos"])
    max_seg = float(opts["--max-seg"]) if opts["--max-seg"] else None
    out = os.path.join(AQUI, "verificador_indep_v2_%s_%s.jsonl"
                       % (tipo, os.path.basename(d)))
    hechos = set()
    if os.path.exists(out):
        for ln in open(out):
            r = json.loads(ln)
            hechos.add((r["archivo"], r["i"]))
    archivos = sorted(f for f in os.listdir(d) if f.startswith("cert_")
                      and f.endswith(".json.gz"))
    archivos = [f for f in archivos
                if fa >= 1 or zlib.crc32(f.encode()) % 10000 < fa * 10000]
    t0 = time.time()
    cortado = False
    with open(out, "a") as fo:
        for f in archivos:
            if max_seg and time.time() - t0 > max_seg:
                cortado = True
                break
            c = None
            for i in range(10 ** 4):
                if c is None:
                    c = json.load(gzip.open(os.path.join(d, f)))
                    t = c["tipo"] if tipo == "auto" else tipo
                    geo = G.geo_desde_cert(t, c["pos"], c["nfree"])
                if i >= len(c["construcciones"]):
                    break
                if (f, i) in hechos:
                    continue
                cons = c["construcciones"][i]
                fam = cons["familia"]
                h = zlib.crc32(("%s#%d#%s" % (f, i, opts["--semilla"]))
                               .encode()) % 10000
                if fam != "D" and h >= frac * 10000:
                    continue
                rng = random.Random(h)
                rec = {"archivo": f, "i": i, "fam": fam, "tipo": t,
                       "conZ": bool(cons.get("Z")), "conX": bool(cons.get("X"))}
                try:
                    fr, datos = G.construir(geo, cons)
                    cap = CAP3 if fam == "D" else CAP1
                    pts = muestrear(geo, fr, c["orden"], cap, k, rng)
                    res = []
                    for a in pts:
                        assert G.eval_f(fr, a)
                        niv, ok, msg = chequear(geo, datos, a)
                        res.append([niv, ok, msg,
                                    [a[p] for p in geo.points]])
                    rec["puntos"] = res
                except (G.Invalida, KeyError) as e:
                    rec["error"] = str(e)
                fo.write(json.dumps(rec) + "\n")
                fo.flush()
                hechos.add((f, i))
                if any(not x[1] for x in rec.get("puntos", [])):
                    print("FALLA", f, i, fam, rec["puntos"], flush=True)
    resumir(out, tipo, os.path.basename(d), cortado)


def resumir(out, tipo, dname, cortado=False):
    cnt = Counter()
    fallas = []
    for ln in open(out):
        r = json.loads(ln)
        fam = r["fam"]
        cnt[(fam, "construcciones")] += 1
        if "error" in r:
            cnt[(fam, "error")] += 1
            continue
        if not r["puntos"]:
            cnt[(fam, "sin_punto")] += 1
        for niv, ok, msg, a in r["puntos"]:
            cnt[(fam, niv)] += 1
            if fam == "D" and niv == "full3":
                cnt[("D", "full3_" + ("Z" if r["conZ"] else "") +
                     ("X" if r["conX"] else ""))] += 1
            if not ok:
                cnt[(fam, "FALLA")] += 1
                fallas.append((r["archivo"], r["i"], msg))
    print("RESUMEN_V2 tipo=%s dir=%s %s%s" % (
        tipo, dname, " ".join("%s:%s=%d" % (a, b, v)
                              for (a, b), v in sorted(cnt.items())),
        " (cortado por tiempo)" if cortado else ""))
    if fallas:
        print("FALLAS_V2:", fallas[:30])


if __name__ == "__main__":
    main()
