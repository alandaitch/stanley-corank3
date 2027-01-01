# Corre el verificador (verificar.py) sobre todos los certificados de una carpeta, con una muestra chica por certificado.
# Uso: python3 verificar_lote.py DIR MUESTRAS TRABAJADOR CANTIDAD SALIDA.jsonl
import sys, os, gzip, json, random, glob
import z3
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cubrimiento"))
import verificar as VF

def verificar(path, nmu, rng):
    cert = json.load(gzip.open(path, "rt"))
    tipo = cert.get("tipo", "gp5")
    if tipo == "gp5": M, S = VF.BL.configuraciones(5)[cert["ci"]]; largas = []
    else:
        import cubrir_rl
        _, largas, reps, _ = cubrir_rl.configuraciones(tipo); M, S = reps[cert["ci"]]
    pos = [[e[0], e[1]] for e in M] + [[l] for l in S]; nfree = max(0, 2 - len(pos))
    g = VF.Geo(5, pos, nfree, largas); V = {p: z3.Real(p) for p in g.points}
    # extensibilidad (Lema F y Lema de puntos libres): OM, P1, o pila que empieza por un punto de L
    noext = 0
    for c in cert["construcciones"]:
        if c["familia"] in ("OM", "P1"): continue
        o = c.get("orden_completo") or c.get("P") or c.get("orden")
        if o[0].startswith("r"): noext += 1
        elif c["familia"] == "G1":
            f0 = c["filas_en_muestra"][0]; esL = lambda cl: any(not x.startswith("r") for x in cl)
            if not (esL(f0[0]) or esL(f0[-1])): noext += 1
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
    IDX = {"segundo": 1, "tercero": 2, "cuarto": 3}
    res = cert.get("restriccion")
    if res: sol.add(z3.Or([V[u] >= V[o[IDX[res]]] for u in anf]))
    for pila in pilas: sol.add(z3.Not(VF.region(pila, V)))
    r = str(sol.check()); dentro = completos = fallas = 0
    for _ in range(nmu):
        m = rng.choice((8, 15, 40)); wR = sorted((rng.randint(1, m) for _ in o), reverse=True); a = dict(zip(o, wR))
        for u in g.L: a[u] = rng.randint(1, 3 * m)
        if res and not any(a[u] >= wR[IDX[res]] for u in anf): continue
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
            "tipo": tipo, "no_extensibles": noext, "construcciones": len(cert["construcciones"]), "pilas": len(pilas), "clases_mal": malas, "puntos": dentro, "ideales": completos, "fallas": fallas}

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
