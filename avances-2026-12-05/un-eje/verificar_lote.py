# Corre el verificador (verificar.py) sobre todos los certificados de una carpeta, con una muestra chica por certificado.
# Uso: python3 verificar_lote.py DIR MUESTRAS TRABAJADOR CANTIDAD SALIDA.jsonl
import sys, os, gzip, json, random, glob
import z3
import verificar as VF

def verificar(path, nmu, rng):
    cert = json.load(gzip.open(path, "rt"))
    M, S = VF.BL.configuraciones(5)[cert["ci"]]
    pos = [[e[0], e[1]] for e in M] + [[l] for l in S]; nfree = max(0, 2 - len(pos))
    g = VF.Geo(5, pos, nfree); V = {p: z3.Real(p) for p in g.points}
    pilas = []; malas = 0
    for c in cert["construcciones"]:
        for pila in VF.expandir(g, c):
            ok, _ = VF.check_stack_classes(g, list(zip(*pila)))
            if ok: pilas.append(pila)
            else: malas += 1
    sol = z3.Solver(); sol.set("timeout", 1800 * 1000)
    for p in g.points: sol.add(V[p] > 0)
    o = [g.R[int(ch)] for ch in cert["orden"]]
    for i in range(len(o) - 1): sol.add(V[o[i]] >= V[o[i + 1]])
    anf = [u for u in g.L if u.startswith("u")]
    if cert.get("restriccion") == "tercero": sol.add(z3.Or([V[u] >= V[o[2]] for u in anf]))
    for pila in pilas: sol.add(z3.Not(VF.region(pila, V)))
    r = str(sol.check()); dentro = completos = fallas = 0
    for _ in range(nmu):
        m = rng.choice((8, 15, 40)); wR = sorted((rng.randint(1, m) for _ in o), reverse=True); a = dict(zip(o, wR))
        for u in g.L: a[u] = rng.randint(1, 3 * m)
        if cert.get("restriccion") == "tercero" and not any(a[u] >= wR[2] for u in anf): continue
        hit = next((p for p in pilas if VF.vale(p, a)), None)
        if hit is None:
            if r == "unsat": fallas += 1
            continue
        dentro += 1
        ok, _ = VF.check_1axis(g, a, list(zip(*hit)))
        if not ok: fallas += 1; continue
        if sum(a.values()) <= 110:
            ok, _ = VF.full_check_1axis(g, a, list(zip(*hit))); completos += 1
            if not ok: fallas += 1
    return {"archivo": os.path.basename(path), "ci": cert["ci"], "orden": cert["orden"], "estado_cert": cert["estado"], "z3": r,
            "construcciones": len(cert["construcciones"]), "pilas": len(pilas), "clases_mal": malas, "puntos": dentro, "ideales": completos, "fallas": fallas}

if __name__ == "__main__":
    d, nmu, w, nw, sal = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    rng = random.Random(11 + w); hechos = set()
    if os.path.exists(sal):
        for l in open(sal): hechos.add(json.loads(l)["archivo"])
    for i, p in enumerate(sorted(glob.glob(os.path.join(d, "cert_*.json.gz")))):
        if i % nw != w or os.path.basename(p) in hechos: continue
        res = verificar(p, nmu, rng)
        with open(sal, "a") as fh: fh.write(json.dumps(res) + "\n")
        print(json.dumps(res), flush=True)
    print("FIN", flush=True)
