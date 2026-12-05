"""verificador_indep: V1. Cubrimiento de cada cámara por las regiones.

Autor: Claude Opus 5.5 (IA). Ningún humano revisó este código.

Uso: python3 verificador_indep.py TIPO DIR_CERTS [FRACCION] [--max-seg N]
  TIPO: gp5, c3a, c3b, c4, c5, gp4, k1, c4r4, gp3, c3, gp2, r1, o auto.
  auto: toma el tipo del campo tipo de cada archivo.
  FRACCION: parte de los archivos a mirar (selección fija por crc32). 1 = todos.
  --max-seg: corta la corrida al pasar N segundos. Volver a correr reanuda.
Guarda un resultado por archivo en verificador_indep_v1_<TIPO>_<DIR>.jsonl.
Imprime una línea final de resumen.
"""
import gzip
import json
import os
import sys
import time
import zlib
from collections import Counter

import z3

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verificador_indep_geo as G  # noqa: E402


def norm_recta(l):
    return tuple(sorted(l))


def control_conf(tipo, c):
    """pos y nfree deben salir de conf = [M, S]."""
    M, S = c["conf"]
    grupos = sorted([tuple(sorted(norm_recta(l) for l in par)) for par in M]
                    + [(norm_recta(l),) for l in S])
    dados = sorted(tuple(sorted(norm_recta(l) for l in g)) for g in c["pos"])
    if grupos != dados:
        return "pos no coincide con conf"
    if c["nfree"] != max(0, 2 - len(M) - len(S)):
        return "nfree no coincide con conf"
    if tipo != "gp5" and c.get("tipo") != tipo:
        return "tipo del archivo distinto"
    if tipo == "gp5" and c.get("tipo") not in (None, "gp5"):
        return "tipo del archivo distinto"
    return ""


def verificar_cert(tipo, c, quitar=None, alterar=None, timeout_ms=300000):
    """Devuelve dict con el resultado. quitar: índice de construcción a omitir.

    alterar: función cons -> cons para modificar construcciones (control).
    """
    res = {"fam": Counter(), "invalidas": [], "msg": ""}
    m = control_conf(tipo, c)
    if m:
        res["msg"] = m
    geo = G.geo_desde_cert(tipo, c["pos"], c["nfree"])
    V = {p: z3.Real(p) for p in geo.points}
    regiones = []
    for i, cons in enumerate(c["construcciones"]):
        if quitar is not None and i == quitar:
            continue
        if alterar is not None:
            cons = alterar(i, cons)
        res["fam"][cons["familia"]] += 1
        try:
            f, _ = G.construir(geo, cons)
        except (G.Invalida, KeyError) as e:
            res["invalidas"].append((i, str(e)))
            continue
        regiones.append(f)
    s = z3.Solver()
    s.set("timeout", timeout_ms)
    for p in geo.points:
        s.add(V[p] > 0)
    for x, y in G.camara(c["orden"]):
        s.add(V[x] >= V[y])
    s.add(z3.Not(z3.Or([G.to_z3(f, V) for f in regiones])))
    r = s.check()
    res["z3"] = str(r)
    if r == z3.sat:
        mod = s.model()
        res["contra"] = {p: str(mod.eval(V[p])) for p in geo.points}
    return res


def elegido(nombre, frac):
    return frac >= 1 or (zlib.crc32(nombre.encode()) % 10000) < frac * 10000


def main():
    args = [a for a in sys.argv[1:]]
    max_seg = None
    if "--max-seg" in args:
        i = args.index("--max-seg")
        max_seg = float(args[i + 1])
        del args[i:i + 2]
    tipo, d = args[0], args[1].rstrip("/")
    frac = float(args[2]) if len(args) > 2 else 1.0
    aqui = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(aqui, "verificador_indep_v1_%s_%s.jsonl"
                       % (tipo, os.path.basename(d)))
    hechos = {}
    if os.path.exists(out):
        for ln in open(out):
            r = json.loads(ln)
            hechos[r["archivo"]] = r
    archivos = sorted(f for f in os.listdir(d) if f.startswith("cert_")
                      and f.endswith(".json.gz"))
    archivos = [f for f in archivos if elegido(f, frac)]
    t0 = time.time()
    cortado = False
    with open(out, "a") as fo:
        for f in archivos:
            if f in hechos:
                continue
            if max_seg and time.time() - t0 > max_seg:
                cortado = True
                break
            t1 = time.time()
            try:
                c = json.load(gzip.open(os.path.join(d, f)))
                t = c["tipo"] if tipo == "auto" else tipo
                r = verificar_cert(t, c)
                rec = {"archivo": f, "tipo": t, "z3": r["z3"], "fam": dict(r["fam"]),
                       "invalidas": r["invalidas"], "msg": r["msg"],
                       "contra": r.get("contra"),
                       "seg": round(time.time() - t1, 2)}
            except Exception as e:  # registrar y seguir
                rec = {"archivo": f, "z3": "error", "fam": {},
                       "invalidas": [], "msg": repr(e), "seg": 0}
            fo.write(json.dumps(rec) + "\n")
            fo.flush()
            hechos[f] = rec
            if rec["z3"] != "unsat" or rec["invalidas"] or rec["msg"]:
                print("FALLA", f, rec["z3"], rec["msg"], rec["invalidas"][:3],
                      flush=True)
    sel = [hechos[f] for f in archivos if f in hechos]
    fam = Counter()
    for r in sel:
        fam.update(r["fam"])
    nunsat = sum(r["z3"] == "unsat" for r in sel)
    malos = [r["archivo"] for r in sel if r["z3"] != "unsat" or r["invalidas"]
             or r["msg"]]
    print("RESUMEN tipo=%s dir=%s elegidos=%d hechos=%d unsat=%d fallas=%d "
          "construcciones=%s pendientes=%d%s"
          % (tipo, os.path.basename(d), len(archivos), len(sel), nunsat,
             len(malos), dict(fam), len(archivos) - len(sel),
             " (cortado por tiempo)" if cortado else ""))
    if malos:
        print("FALLAS:", " ".join(malos[:50]))


if __name__ == "__main__":
    main()
