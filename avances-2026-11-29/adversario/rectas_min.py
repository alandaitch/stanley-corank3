"""Para el mínimo de cada corrida: rectas finales con pila (A_L) y primeros centros con pila (A).

Búsqueda completa con plazo de 20 s por recta o por centro. Informa plazos agotados.
"""
import glob
import json
import os

from nucleo import AQUI, holgura_pref


def main():
    peor = None
    for f in sorted(glob.glob(os.path.join(AQUI, "registros", "adv_*.jsonl"))):
        arr = [json.loads(x) for x in open(f)]
        arr = [d for d in arr if not d.get("resumen")]
        if not arr:
            continue
        # rectas con pila en cada arranque registrado: el mínimo real de A_L
        for d in arr:
            R = [tuple(L) for L in d["R"]]
            h0 = holgura_pref(d["m"], R, d["a"], "L", 0, 20.0)
            d["rectas"] = h0
            if peor is None or h0[0] / h0[1] < peor[0]:
                peor = (h0[0] / h0[1], os.path.basename(f), d)
        b = min(arr, key=lambda d: d["rectas"][0] / d["rectas"][1])
        R = [tuple(L) for L in b["R"]]
        hA = holgura_pref(b["m"], R, b["a"], "A", 0 if False else 1, 20.0)
        print(os.path.basename(f), "arranques", len(arr), "min rectas con pila",
              "%d/%d (plazos %d)" % b["rectas"], "centros A %d/%d (plazos %d)" % hA,
              "tipo", b["tipo"], "m", b["m"], "a", b["a"], flush=True)
    if peor:
        print("PEOR", peor[1], json.dumps({k: peor[2][k] for k in ("tipo", "m", "R", "a", "rectas")}))


if __name__ == "__main__":
    main()
