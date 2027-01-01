"""verificador_indep_v3: completitud de la enumeración (configuración, orden).

Autor: Claude Opus 5.5 (IA). Ningún humano revisó este código.

Uso: python3 verificador_indep_v3.py TIPO DIR1 [DIR2 ...]
Enumera por cuenta propia las configuraciones (M, S) y los 120 órdenes.
Reduce por simetría. Cruza con los certificados de las carpetas dadas y con
el resultado de V1 (verificador_indep_v1_<TIPO>_<DIR>.jsonl).
"""
import gzip
import json
import os
import sys
from itertools import combinations, permutations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verificador_indep_geo as G  # noqa: E402


def grupo(tipo):
    largas = {frozenset(l) for l in G.TIPOS[tipo]}
    out = []
    for g in permutations(range(G.K[tipo])):
        if {frozenset(g[i] for i in l) for l in largas} == largas:
            out.append(g)
    return out


def ap_recta(g, l):
    return tuple(sorted(g[i] for i in l))


def clave_conf(g, M, S):
    Mk = tuple(sorted(tuple(sorted(ap_recta(g, l) for l in par)) for par in M))
    Sk = tuple(sorted(ap_recta(g, l) for l in S))
    return (Mk, Sk)


def ap_orden(g, orden):
    return "".join(str(g[int(c)]) for c in orden)


def canon_par(Gr, M, S, orden):
    return min((clave_conf(g, M, S), ap_orden(g, orden)) for g in Gr)


def configuraciones(tipo):
    lineas = G.rectas_R(tipo)
    disj = [(a, b) for a, b in combinations(lineas, 2) if not set(a) & set(b)]
    out = []

    def rec(i, usadas, M):
        if i == len(disj):
            resto = [l for l in lineas if l not in usadas]
            for k in range(len(resto) + 1):
                for S in combinations(resto, k):
                    out.append((list(M), list(S)))
            return
        rec(i + 1, usadas, M)
        a, b = disj[i]
        if a not in usadas and b not in usadas:
            rec(i + 1, usadas | {a, b}, M + [(a, b)])
    rec(0, frozenset(), [])
    return out


def main():
    tipo = sys.argv[1]
    dirs = [d.rstrip("/") for d in sys.argv[2:]]
    Gr = grupo(tipo)
    confs = configuraciones(tipo)
    clases = {}
    for M, S in confs:
        k = min(clave_conf(g, M, S) for g in Gr)
        clases.setdefault(k, (M, S))
    pares = set()
    for k, (M, S) in clases.items():
        for o in permutations(range(G.K[tipo])):
            pares.add(canon_par(Gr, M, S, "".join(map(str, o))))
    print("tipo=%s |grupo|=%d configuraciones=%d clases=%d pares=%d"
          % (tipo, len(Gr), len(confs), len(clases), len(pares)))
    aqui = os.path.dirname(os.path.abspath(__file__))
    cubiertos = {}
    raros = []
    nf = 0
    for d in dirs:
        v1 = {}
        for tt in (tipo, "auto"):
            p = os.path.join(aqui, "verificador_indep_v1_%s_%s.jsonl"
                             % (tt, os.path.basename(d)))
            if os.path.exists(p):
                for ln in open(p):
                    r = json.loads(ln)
                    if r.get("tipo", tipo) == tipo:
                        v1[r["archivo"]] = r
        for f in sorted(os.listdir(d)):
            if not (f.startswith("cert_") and f.endswith(".json.gz")):
                continue
            c = json.load(gzip.open(os.path.join(d, f)))
            if c.get("tipo", "gp5") != tipo:
                continue
            nf += 1
            M, S = c["conf"]
            M = [tuple(tuple(sorted(l)) for l in par) for par in M]
            S = [tuple(sorted(l)) for l in S]
            k = canon_par(Gr, M, S, c["orden"])
            if k not in pares:
                raros.append(f)
                continue
            r = v1.get(f)
            ok = (r is not None and r["z3"] == "unsat" and not r["invalidas"]
                  and not r["msg"])
            prev = cubiertos.get(k)
            cubiertos[k] = (prev or False) or ok
    sin_cert = [k for k in pares if k not in cubiertos]
    sin_unsat = [k for k in pares if k in cubiertos and not cubiertos[k]]
    print("archivos=%d pares_con_cert=%d pares_con_cert_unsat=%d faltan_cert=%d "
          "cert_sin_unsat_V1=%d archivos_fuera_de_enumeracion=%d"
          % (nf, len(cubiertos), sum(cubiertos.values()), len(sin_cert),
             len(sin_unsat), len(raros)))
    # faltantes por configuración
    porconf = {}
    for k in sin_cert:
        porconf.setdefault(k[0], 0)
        porconf[k[0]] += 1
    print("configuraciones con pares sin cert: %d" % len(porconf))
    for k, v in sorted(porconf.items())[:20]:
        print("  falta", v, "ordenes de conf", k)
    if raros:
        print("fuera:", raros[:20])
    print("RESUMEN_V3 tipo=%s pares=%d faltan=%d sin_unsat=%d"
          % (tipo, len(pares), len(sin_cert), len(sin_unsat)))


if __name__ == "__main__":
    main()
