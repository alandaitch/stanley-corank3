# Tablas minimas: para cada clase de patron, un conjunto chico de patrones en indices de sigma (filas) con su omega,
# tal que todo orden de pesos queda cubierto por alguna fila (eligiendo f).
import itertools, sys, json
from fichas import hosts_from_groups
from fichas2 import rlines_from_triples, merge_patterns
from simb_np import solve_symbolic_np

def idx_pattern(rl, pat, sg):
    """Patron en indices de sigma (1-based): cada fusion = frozenset de pares."""
    pos = {p: i + 1 for i, p in enumerate(sg)}
    return frozenset(frozenset(tuple(sorted(pos[x] for x in rl[i])) for i in g) for g in pat)

def fmt(ip):
    return " ; ".join("=".join("".join(map(str, e)) for e in sorted(g)) for g in sorted(ip, key=lambda g: sorted(g)))

def main(k):
    rl = rlines_from_triples(k, [])
    pats = merge_patterns(rl)
    def canon(pat):
        best = None
        for pm in itertools.permutations(range(k)):
            img = tuple(sorted(tuple(sorted(tuple(sorted(pm[x] for x in rl[i])) for i in g)) for g in pat))
            if best is None or img < best: best = img
        return best
    classes = {}
    for p in pats:
        classes.setdefault(canon(p), []).append(p)
    ident = tuple(range(k))
    out = {}
    for c in sorted(classes, key=lambda z: (len(z), z)):
        if len(c) > 2: continue
        # filas candidatas: patrones en indices (sigma = identidad) con solucion simbolica
        rows = {}
        for p in classes[c]:
            host, nh = hosts_from_groups(len(rl), p)
            om = solve_symbolic_np(k, rl, host, nh, ident)
            if om is not None:
                names = []
                for h in om:
                    ls = ["".join(str(x + 1) for x in sorted(rl[i])) for i in range(len(rl)) if host[i] == h]
                    names.append("=".join(ls))
                rows[idx_pattern(rl, p, ident)] = names
        # cobertura: para un patron etiquetado representante y cada orden de pesos, los patrones-indice alcanzables por f
        rep = classes[c][0]
        need = []
        for perm in itertools.permutations(range(k)):
            opts = set()
            for f in range(k):
                sg = tuple([f] + [p for p in perm if p != f])
                ip = idx_pattern(rl, rep, sg)
                if ip in rows: opts.add(ip)
            need.append(opts)
        assert all(need), "orden sin fila"
        # cubrimiento voraz
        chosen = []
        rem = list(range(len(need)))
        while rem:
            best = max(rows, key=lambda ip: sum(1 for i in rem if ip in need[i]))
            chosen.append(best)
            rem = [i for i in rem if best not in need[i]]
        print("== clase", c, "| filas solubles:", len(rows), "de", len(classes[c]), "| filas elegidas:", len(chosen))
        for ip in chosen:
            print("   fusiones:", fmt(ip) if ip else "(ninguna)", "| omega:", " < ".join(rows[ip]))
        out[str(c)] = [(fmt(ip), rows[ip]) for ip in chosen]
    return out

if __name__ == "__main__":
    for k in (4, 5):
        print("######## k =", k)
        main(k)
