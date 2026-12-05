# Barrido de TODAS las configuraciones N = L ∪ R con |R| = 5 en posicion general.
# Una configuracion es (M, S): M = puntos de L en dos rectas de R (pares de rectas disjuntas), S = rectas de R con un punto de L propio.
# Las demas rectas de R no tienen punto en L. Si hay menos de 2 puntos en L, se agregan puntos libres hasta tener 2.
# Se toma un representante por orbita del grupo simetrico de R, y una camara (orden de pesos de R) por orbita del estabilizador.
# Para cada camara corre cubrir_exacto.cubrir_config y guarda el certificado.
# Uso: python3 barrer_gp5.py TRABAJADOR CANTIDAD_DE_TRABAJADORES DIR_SALIDA [TOPE_SEG_POR_CAMARA] [todas|completos|incompletos]
import itertools, sys, os, json, time, gzip
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import cubrir_exacto as CE
K = 5
RECTAS = list(itertools.combinations(range(K), 2))
PERMS = list(itertools.permutations(range(K)))

def emparejamientos():
    """Conjuntos de pares de rectas disjuntas, sin repetir rectas."""
    aristas = [(l1, l2) for l1, l2 in itertools.combinations(RECTAS, 2) if not set(l1) & set(l2)]
    out = [()]
    def rec(i, act, usados):
        for j in range(i, len(aristas)):
            l1, l2 = aristas[j]
            if l1 in usados or l2 in usados: continue
            nuevo = act + (aristas[j],); out.append(nuevo); rec(j + 1, nuevo, usados | {l1, l2})
    rec(0, (), frozenset())
    return out

def imagen(conf, pm):
    M, S = conf; f = lambda l: tuple(sorted((pm[l[0]], pm[l[1]])))
    return (tuple(sorted(tuple(sorted((f(l1), f(l2)))) for l1, l2 in M)), tuple(sorted(f(l) for l in S)))

def configuraciones():
    vistos = set(); reps = []
    for M in emparejamientos():
        usadas = set(l for e in M for l in e); libres = [l for l in RECTAS if l not in usadas]
        for n in range(len(libres) + 1):
            for S in itertools.combinations(libres, n):
                conf = (tuple(sorted(tuple(sorted(e)) for e in M)), tuple(sorted(S)))
                if conf in vistos: continue
                orb = set(imagen(conf, pm) for pm in PERMS); vistos |= orb
                reps.append(min(orb))
    return sorted(reps, key=lambda c: (len(c[0]) + len(c[1]), len(c[0]), c))

def camaras(conf):
    G = [pm for pm in PERMS if imagen(conf, pm) == conf]; vistos = set(); reps = []
    for o in PERMS:
        if o in vistos: continue
        reps.append(o)
        for g in G: vistos.add(tuple(g[x] for x in o))
    return reps, len(G)

if __name__ == "__main__":
    w, nw, dirsal = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; tope = int(sys.argv[4]) if len(sys.argv) > 4 else 600
    modo = sys.argv[5] if len(sys.argv) > 5 else "todas"          # todas, completos (las 10 rectas con punto en L) o incompletos
    os.makedirs(dirsal, exist_ok=True)
    confs = configuraciones()
    if modo == "completos": confs = [c for c in confs if 2 * len(c[0]) + len(c[1]) == len(RECTAS)]
    if modo == "incompletos": confs = [c for c in confs if 2 * len(c[0]) + len(c[1]) < len(RECTAS)]
    registro = os.path.join(dirsal, "resumen_%d.jsonl" % w); hechas = set()
    if os.path.exists(registro):
        for l in open(registro):
            d = json.loads(l); hechas.add((d["conf"], d["orden"]))
    print("configuraciones (orbitas): %d; trabajador %d de %d" % (len(confs), w, nw), flush=True)
    for ci, conf in enumerate(confs):
        if ci % nw != w: continue
        M, S = conf; pos = [[e[0], e[1]] for e in M] + [[l] for l in S]; nfree = max(0, 2 - len(pos))
        reps, tamG = camaras(conf)
        for o in reps:
            orden = "".join(map(str, o)); clave = (json.dumps(conf), orden)
            if clave in hechas: continue
            t0 = time.time(); msgs = []
            ok, cons = CE.cubrir_config(K, pos, nfree, orden, tope, log=msgs.append, nombre="conf%d" % ci)
            cuenta = {}
            for c in cons: cuenta[c["familia"]] = cuenta.get(c["familia"], 0) + 1
            for c in cons: c.pop("muestra", None)
            with gzip.open(os.path.join(dirsal, "cert_%d_%s.json.gz" % (ci, orden)), "wt") as fh: json.dump({"conf": conf, "pos": pos, "nfree": nfree, "orden": orden, "construcciones": cons}, fh, default=str)
            with open(registro, "a") as fh:
                fh.write(json.dumps({"ci": ci, "conf": json.dumps(conf), "orden": orden, "estab": tamG, "ok": ok, "n": len(cons), "familias": cuenta, "seg": round(time.time() - t0, 1), "msg": msgs[-1] if (msgs and not ok) else ""}) + "\n")
            print("conf %d (%d fusiones, %d simples, %d libres) orden %s: %s, %d construcciones %s, %.1f s" % (ci, len(M), len(S), nfree, orden, "CUBIERTO" if ok else "NO CUBIERTO", len(cons), cuenta, time.time() - t0), flush=True)
    print("FIN trabajador %d" % w, flush=True)
