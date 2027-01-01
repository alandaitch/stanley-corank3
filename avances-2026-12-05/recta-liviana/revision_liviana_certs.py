# Item 4: muestra de certificados del autor, controlada con mi geometria y mi Lema 4.
# Parte A: en 20 puntos enteros al azar por certificado (que cumplan la camara y la hipotesis), alguna construccion (sigma, omega) del certificado da pila anidada.
# Parte B (opcional, con z3): con MI formula del Lema 4 y mi geometria, las regiones de las construcciones del certificado cubren la camara con la hipotesis (unsat).
# Uso: python3 revision_liviana_certs.py N_MUESTRA SEMILLA [z3]
import gzip, json, sys, os, random, ast, collections, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revision_liviana_lib as B
AQUI = os.path.dirname(os.path.abspath(__file__))

def leer(paq, cota):
    for p in paq:
        for l in gzip.open(os.path.join(AQUI, p), "rt"):
            d = json.loads(l)
            if "datos" in d: c = d["datos"]; c["tipo"] = c.get("tipo") or "gp%d" % c["k"]; c["cota"] = cota; c["nombre"] = d["nombre"]; c["paq"] = p; yield c

def geo_de_cert(c):
    grupos = [[tuple(l) for l in g] for g in c["pos"]]
    return B.Geo(c["tipo"], grupos, c["nfree"])

def lugar(g, nombre):
    """nombre de lugar del certificado -> indice de lugar de MI geometria."""
    if nombre[0] == "u": return g.hosts[int(nombre[1:])] - g.k
    if nombre[0] == "f": return g.nh + int(nombre[1:])
    t = ast.literal_eval(nombre); assert t[0] == "v"
    rs = tuple(sorted(int(x[1:]) for x in t[1:])); assert rs in g.virtual, ("lugar virtual de una recta con anfitrion", nombre)
    return g.nL + g.virtual[rs]

def construcciones(g, c):
    out = []
    for cons in c["construcciones"]:
        sigma = [int(x[1:]) for x in cons["sigma"]]; om = [lugar(g, x) for x in cons["omega"]]
        assert sorted(om) == list(range(g.nplaces)), (c["nombre"], om)
        out.append((sigma, om))
    return out

def punto(g, c, rng):
    k = g.k; o = [int(ch) for ch in c["orden"]]; assert sorted(o) == list(range(k))
    esq = rng.randint(1, 9)
    ws = {1: lambda: [rng.randint(1, 3) for _ in range(k)], 2: lambda: [rng.randint(1, 6) for _ in range(k)], 3: lambda: [rng.randint(1, 12) for _ in range(k)],
          4: lambda: [rng.randint(1, 40) for _ in range(k)], 5: lambda: [rng.randint(1, 1000) for _ in range(k)], 6: lambda: [rng.choice([5, 10]) for _ in range(k)],
          7: lambda: [rng.randint(30, 33) for _ in range(k)], 8: lambda: [rng.choice([1, 2, 4, 8, 16, 32]) for _ in range(k)], 9: lambda: [6] * k}[esq]()
    ws.sort(reverse=True); a = [0] * g.np
    for pos, r in enumerate(o): a[r] = ws[pos]
    cota = ws[-1] if c["cota"] == "ultimo" else ws[min(1, k - 1)]
    for j in range(g.nL):
        if j < g.nh: a[k + j] = rng.choice([cota, cota, 1, rng.randint(1, cota)])
        else: a[k + j] = rng.choice([1, cota, rng.randint(1, 3 * max(ws)), rng.randint(1, 50 * max(ws))])
    return a

def parteA(muestra, rng, npuntos=20):
    tot = fal = esc = escfal = 0; por = collections.Counter()
    for c in muestra:
        g = geo_de_cert(c); cons = construcciones(g, c)
        for _ in range(npuntos):
            a = punto(g, c, rng); tot += 1
            hs = sorted(set(q for l in g.lineas for q in l if q >= g.k and len(l & set(range(g.k))) >= 2)); assert hs == g.hosts
            ws = sorted(a[:g.k], reverse=True)
            assert all(a[u] <= (ws[-1] if c["cota"] == "ultimo" else ws[min(1, g.k - 1)]) for u in hs)
            ok = None
            for i, (sg, om) in enumerate(cons):
                v, _ = B.pila_anidada(g, sg, om, a)
                if v: ok = (sg, om); break
            if ok is None:
                fal += 1; print("SIN CONSTRUCCION VALIDA:", c["nombre"], c["cota"], a)
            elif sum(a) <= 60:
                esc += 1
                if not B.pila_anidada_por_escaleras(g, ok[0], ok[1], a): escfal += 1; print("ESCALERA NO CONTENIDA", c["nombre"], a)
        por[c["tipo"]] += 1
    return tot, fal, esc, escfal, por

def parteB(muestra):
    import z3
    res = collections.Counter(); malos = []; t0 = time.time()
    for c in muestra:
        g = geo_de_cert(c); cons = construcciones(g, c); k = g.k
        V = [z3.Real("p%d" % i) for i in range(g.np)]; s = z3.Solver(); s.set("timeout", 600000)
        for v in V: s.add(v > 0)
        o = [int(ch) for ch in c["orden"]]
        for i in range(k - 1): s.add(V[o[i]] >= V[o[i + 1]])
        cota = V[o[-1]] if c["cota"] == "ultimo" else V[o[min(1, k - 1)]]
        for u in g.hosts: s.add(V[u] <= cota)
        regs = []
        for sg, om in cons:
            et = None
            # etapas simbolicas: pesos = suma de variables de los puntos de la clase
            Q = set(range(g.np)); filas = []; rango = {p: i for i, p in enumerate(om)}
            for cc in sg:
                d = {}
                for l in g.lineas:
                    if cc in l:
                        cl = (l & Q) - {cc}
                        if cl: d[g.lugar_de_linea[l]] = z3.Sum([V[q] for q in cl])
                filas.append([d[p] for p in sorted(d, key=lambda x: rango[x])]); Q.discard(cc)
            conj = []
            for st in range(k - 1):
                cs = []; acc = z3.RealVal(0)
                for w in filas[st][:-1]: acc = acc + w; cs.append(acc)
                ct = []; acc = z3.RealVal(0)
                for w in filas[st + 1][:-1]: acc = acc + w; ct.append(acc)
                for lp in ct: conj.append(z3.Or([z3.And(lp <= l, l <= lp + V[sg[st + 1]]) for l in cs]) if cs else z3.BoolVal(False))
            regs.append(z3.And(conj) if conj else z3.BoolVal(True))
        s.add(z3.Not(z3.Or(regs)))
        r = str(s.check()); res[(c["tipo"], r)] += 1
        if r != "unsat": malos.append((c["nombre"], c["cota"], r))
    return res, malos, time.time() - t0

if __name__ == "__main__":
    n, semilla = int(sys.argv[1]), int(sys.argv[2]); conz3 = "z3" in sys.argv; rng = random.Random(semilla)
    todos = list(leer(["certs_liviano_gp.jsonl.gz", "certs_liviano_rl.jsonl.gz"], "ultimo"))
    vistos = set(); unicos = []
    for c in todos:
        clave = (c["tipo"], json.dumps(c["conf"]), c["orden"])
        if clave in vistos: continue
        vistos.add(clave); unicos.append(c)
    chicos = list(leer(["certs_segundo_chicos.jsonl.gz"], "segundo"))
    print("certificados RL5 distintos: %d; certificados RL4+: %d" % (len(unicos), len(chicos)))
    # muestra: mitad al azar, mitad entre los de mas construcciones
    mitad = n // 2; azar = rng.sample(unicos, mitad); dificiles = sorted(unicos, key=lambda c: -len(c["construcciones"]))[:2000]; dif = rng.sample(dificiles, n - mitad)
    muestra = azar + dif
    if "estrat" in sys.argv:
        por_t = collections.defaultdict(list)
        for c in unicos: por_t[c["tipo"]].append(c)
        muestra = [c for t in sorted(por_t) for c in rng.sample(por_t[t], min(len(por_t[t]), n // len(por_t)))]
    nch_ = 0; nch = min(len(chicos), max(60, n // 5)); muestra_ch = rng.sample(chicos, nch)
    print("muestra RL5: %d (mitad al azar, mitad de los 2000 con mas construcciones); muestra RL4+: %d" % (len(muestra), len(muestra_ch)))
    for nombre, m in (("RL5", muestra), ("RL4+", muestra_ch)):
        tot, fal, esc, escfal, por = parteA(m, rng)
        print("PARTE A %s: certificados %d; puntos enteros %d; puntos SIN construccion valida %d; pilas controladas tambien por inclusion de escaleras (masa <= 60): %d, fallas %d" % (nombre, len(m), tot, fal, esc, escfal))
        print("  por tipo:", dict(sorted(por.items())), flush=True)
    if conz3:
        for nombre, m in (("RL5", muestra), ("RL4+", muestra_ch)):
            res, malos, t = parteB(m)
            print("PARTE B %s (z3, mi formula del Lema 4): %s; no unsat: %d %s; %.0f s" % (nombre, dict(sorted(res.items())), len(malos), malos[:5], t), flush=True)
