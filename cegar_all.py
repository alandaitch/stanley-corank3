"""Corre la prueba CEGAR sobre todo el catalogo de m puntos y guarda los certificados."""
import json
import pickle
import sys
import time
from catalog3 import all_lines, load_catalog
from cegar import Z3, invalid_formula
from nested import search


def prove_keep(m, lines, max_iter=20000, limit=10**7):
    z = Z3(m)
    types = []
    for it in range(max_iter):
        r, a = z.check()
        if r == "unsat":
            z.close()
            return "PROBADO", types, None
        if r != "sat":
            z.close()
            return "Z3:" + r, types, None
        try:
            tr = search(m, lines, a, limit=limit)
        except TimeoutError:
            z.close()
            return "LIMITE-BUSQUEDA", types, a
        if tr is None:
            z.close()
            return "CONTRAEJEMPLO", types, a
        types.append(tr)
        z.send("(assert %s)" % invalid_formula(tr))
    z.close()
    return "LIMITE", types, None


if __name__ == "__main__":
    m = int(sys.argv[1])
    lo = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    hi = int(sys.argv[3]) if len(sys.argv) > 3 else None
    cat = load_catalog(m)
    hi = len(cat) if hi is None else hi
    out = []
    t0 = time.time()
    worst = 0
    for idx in range(lo, hi):
        big = cat[idx]
        lines = all_lines(m, list(big))
        t1 = time.time()
        st, types, cx = prove_keep(m, lines)
        dt = time.time() - t1
        worst = max(worst, len(types))
        out.append({"m": m, "idx": idx, "big": [list(H) for H in big], "status": st,
                    "ntypes": len(types), "sec": round(dt, 2),
                    "types": [[[j, [list(c) for c in cls]] for j, cls in T] for T in types],
                    "counterexample": cx})
        if st != "PROBADO":
            print("ATENCION", m, idx, big, st, cx, flush=True)
        # guardar despues de cada matroide: un corte no pierde el lote
        json.dump(out, open("logs/cert_m%d_%d_%d.json" % (m, lo, hi), "w"))
    ok = sum(1 for o in out if o["status"] == "PROBADO")
    print("m =", m, "rango", lo, hi, "probados:", ok, "de", len(out), "max tipos:", worst, "seg:", round(time.time() - t0, 1), flush=True)
