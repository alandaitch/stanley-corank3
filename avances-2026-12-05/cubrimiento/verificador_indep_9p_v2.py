"""verificador_indep_9p_v2: solidez por muestreo en el barrido de 9 puntos.

Autor: Claude Opus 5.5 (IA). Ningún humano revisó este código.

Uso: python3 verificador_indep_9p_v2.py FRAC_PILAS [--k K] [--max-seg N]
Todas las D y una fracción de las pilas OM. Hasta K puntos enteros por
construcción. Pilas: check_1axis y full_check_1axis (masa <= 90).
D: full_check_3axis (masa <= 85). Reanudable: verificador_indep_9p_v2.jsonl.
"""
import json
import os
import random
import sys
import time
import zlib
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import verificador_indep_geo as G  # noqa: E402
import verificador_indep_9p as V  # noqa: E402
import verificador_indep_v2 as V2  # noqa: E402


def main():
    args = sys.argv[1:]
    frac = float(args[0])
    k = int(args[args.index("--k") + 1]) if "--k" in args else 3
    max_seg = float(args[args.index("--max-seg") + 1]) \
        if "--max-seg" in args else None
    out = os.path.join(AQUI, "verificador_indep_9p_v2.jsonl")
    hechos = set()
    if os.path.exists(out):
        for ln in open(out):
            x = json.loads(ln)
            hechos.add((x["g"], x["j"]))
    t0 = time.time()
    cortado = False
    with open(out, "a") as fo:
        for g, r in V.leer():
            if max_seg and time.time() - t0 > max_seg:
                cortado = True
                break
            geo = None
            for j, cons in enumerate(r["construcciones"]):
                if (g, j) in hechos:
                    continue
                h = zlib.crc32(("9p#%d#%d" % (g, j)).encode()) % 100000
                if cons["familia"] != "D" and h >= frac * 100000:
                    continue
                if geo is None:
                    geo = V.geo_9p(r["largas"], r["pos"], r["nfree"])
                rng = random.Random(h)
                rec = {"g": g, "j": j, "fam": cons["familia"],
                       "conZ": bool(cons.get("Z")), "conX": bool(cons.get("X")),
                       "T": len(r["largas"])}
                try:
                    f, datos = G.construir(geo, cons)
                    cap = V2.CAP3 if cons["familia"] == "D" else V2.CAP1
                    pts = V2.muestrear(geo, f, r["orden"], cap, k, rng)
                    rec["puntos"] = []
                    for a in pts:
                        assert G.eval_f(f, a)
                        niv, ok, msg = V2.chequear(geo, datos, a)
                        rec["puntos"].append([niv, ok, msg,
                                              [a[p] for p in geo.points]])
                except (G.Invalida, KeyError) as e:
                    rec["error"] = str(e)
                fo.write(json.dumps(rec) + "\n")
                fo.flush()
                hechos.add((g, j))
                if any(not x[1] for x in rec.get("puntos", [])):
                    print("FALLA", g, j, rec["puntos"], flush=True)
    cnt = Counter()
    for ln in open(out):
        x = json.loads(ln)
        cnt[(x["fam"], "construcciones")] += 1
        if "error" in x:
            cnt[(x["fam"], "error")] += 1
            continue
        if not x["puntos"]:
            cnt[(x["fam"], "sin_punto")] += 1
        for niv, ok, msg, a in x["puntos"]:
            cnt[(x["fam"], niv)] += 1
            if x["fam"] == "D" and x["T"]:
                cnt[("D", niv + "_con_ternas_en_R")] += 1
            if not ok:
                cnt[(x["fam"], "FALLA")] += 1
    print("RESUMEN_9P_V2 %s%s" % (
        " ".join("%s:%s=%d" % (a, b, v) for (a, b), v in sorted(cnt.items())),
        " (cortado por tiempo)" if cortado else ""))


if __name__ == "__main__":
    main()
