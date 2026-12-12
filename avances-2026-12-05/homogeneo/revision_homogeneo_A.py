"""Revisión A: todas las particiones de los pares de k puntos en emparejamientos.
Para cada una busca (sigma, omega) con (E1) por la definición. Sin y con primer punto obligado.
Uso: python3 revision_homogeneo_A.py K [procesos]"""
import sys, time, multiprocessing as mp
import revision_homogeneo_lib as L


def trabajo(args):
    chunk, k = args
    res = {"libre_sin": 0, "primero_sin": [0] * k, "casos": 0, "verif_fallas": 0, "intentos": 0, "max_intentos": 0}
    for pat in chunk:
        bp = L.to_pairs(pat, k)
        res["casos"] += 1
        sg, om, t = L.find_sigma(bp, k)
        res["intentos"] += t
        res["max_intentos"] = max(res["max_intentos"], t)
        if sg is None:
            res["libre_sin"] += 1
        elif not L.check_E1_def(bp, sg, om):
            res["verif_fallas"] += 1
        for v in range(k):
            sg, om, t = L.find_sigma(bp, k, first=v)
            if sg is None:
                res["primero_sin"][v] += 1
            else:
                assert sg[0] == v
                if not L.check_E1_def(bp, sg, om):
                    res["verif_fallas"] += 1
    return res


def main():
    k = int(sys.argv[1])
    nproc = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    t0 = time.time()
    pats = list(L.enum_patterns(k))
    print(f"k={k}: patrones etiquetados enumerados = {len(pats)}", flush=True)
    size = max(1, len(pats) // (nproc * 40))
    chunks = [(pats[i:i + size], k) for i in range(0, len(pats), size)]
    tot = {"libre_sin": 0, "primero_sin": [0] * k, "casos": 0, "verif_fallas": 0, "intentos": 0, "max_intentos": 0}
    with mp.Pool(nproc) as pool:
        for r in pool.imap_unordered(trabajo, chunks):
            tot["libre_sin"] += r["libre_sin"]
            tot["casos"] += r["casos"]
            tot["verif_fallas"] += r["verif_fallas"]
            tot["intentos"] += r["intentos"]
            tot["max_intentos"] = max(tot["max_intentos"], r["max_intentos"])
            for v in range(k):
                tot["primero_sin"][v] += r["primero_sin"][v]
    print(f"  sin primer punto obligado: casos={tot['casos']} sin orden={tot['libre_sin']}")
    print(f"  intentos de sigma (promedio)={tot['intentos']/tot['casos']:.3f}  maximo={tot['max_intentos']}")
    print(f"  con primer punto obligado: casos(patron,punto)={tot['casos']*k} sin orden por punto={tot['primero_sin']} total={sum(tot['primero_sin'])}")
    print(f"  fallas del control por definicion sobre los ordenes hallados: {tot['verif_fallas']}")
    print(f"  tiempo {time.time()-t0:.1f} s", flush=True)


if __name__ == "__main__":
    main()
