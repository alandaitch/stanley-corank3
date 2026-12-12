# GP_k con a lo sumo 2 fusiones (grupos de 2 o 3 aristas disjuntas): para cada clase de patron y cada orden
# estricto de pesos (modulo el estabilizador), buscar f y omega con solucion simbolica de (F) en toda la camara.
import itertools, sys, time, json
from fichas import hosts_from_groups
from fichas2 import rlines_from_triples
from simb_np import solve_symbolic_np

def main(k, maxf):
    rl = rlines_from_triples(k, [])
    n = len(rl)
    idx = {l: i for i, l in enumerate(rl)}
    groups = []
    for size in (2, 3):
        for c in itertools.combinations(range(n), size):
            if all(not (rl[a] & rl[b]) for a, b in itertools.combinations(c, 2)):
                groups.append(c)
    pats = [()]
    for g in groups: pats.append((g,))
    if maxf >= 2:
        for g1, g2 in itertools.combinations(groups, 2):
            if not set(g1) & set(g2): pats.append((g1, g2))
    perms = list(itertools.permutations(range(k)))
    def act(pm, pat):
        return tuple(sorted(tuple(sorted(idx[frozenset(pm[x] for x in rl[i])] for i in g)) for g in pat))
    classes = {}
    for p in pats:
        c = min(act(pm, p) for pm in perms)
        classes.setdefault(c, []).append(p)
    print("k", k, "patrones etiquetados", len(pats), "clases", len(classes)); sys.stdout.flush()
    t0 = time.time(); total_bad = 0; cert = {}
    for c in sorted(classes, key=lambda z: (len(z), z)):
        pat = list(c)
        host, nh = hosts_from_groups(n, pat)
        stab = [pm for pm in perms if act(pm, c) == tuple(sorted(c))]
        seen = set(); reps = []
        for o in perms:
            if o in seen: continue
            reps.append(o)
            for g in stab: seen.add(tuple(g[x] for x in o))
        bad = 0; rows = []
        for o in reps:
            ok = False
            for f in o[::-1]:      # probar primero los livianos como r_1
                sg = tuple([f] + [p for p in o if p != f])
                om = solve_symbolic_np(k, rl, host, nh, sg)
                if om is not None:
                    ok = True; rows.append([list(sg), om]); break
            if not ok: bad += 1
        total_bad += bad
        desc = [[tuple(sorted(rl[i])) for i in g] for g in pat]
        print(len(pat), "fusiones", desc, "anfitriones", nh, "estab", len(stab), "camaras", len(reps), "sin solucion", bad, "seg %.0f" % (time.time() - t0)); sys.stdout.flush()
        cert[json.dumps(desc)] = {"anfitrion": host, "filas": rows, "sin": bad}
    print("TOTAL camaras sin solucion simbolica:", total_bad)
    json.dump({"k": k, "rectas": [sorted(l) for l in rl], "clases": cert}, open("tabla_gp%d.json" % k, "w"))

if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 2)
