# Control propio de la reduccion por simetria (item 1b) y de que los paquetes de certificados cubren TODAS las orbitas (configuracion, camara).
# Cuenta las configuraciones etiquetadas por mi cuenta; chamaras esperadas = (#configuraciones etiquetadas) * k! / |Aut(tipo)|, porque Aut actua libremente sobre los ordenes.
# Luego toma las claves (tipo, conf, orden) de los paquetes, calcula la forma canonica de cada una (minimo sobre Aut) y compara.
import itertools, gzip, json, sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revision_liviana_lib as B
AQUI = os.path.dirname(os.path.abspath(__file__))

def fl(l, pm): return tuple(sorted(pm[x] for x in l))
def aut(tipo):
    k, largas = B.TIPOS[tipo]; rR = set(B.rectas_R(tipo))
    return [pm for pm in itertools.permutations(range(k)) if set(fl(l, pm) for l in rR) == rR]
def configs_etiquetadas(tipo):
    rR = B.rectas_R(tipo); disj = [(l, m) for l, m in itertools.combinations(rR, 2) if not set(l) & set(m)]; out = []
    def rec(i, act, usadas):
        for j in range(i, len(disj)):
            l, m = disj[j]
            if l in usadas or m in usadas: continue
            nuevo = act + [(l, m)]; yield nuevo; yield from rec(j + 1, nuevo, usadas | {l, m})
    for M in [[]] + list(rec(0, [], frozenset())):
        usadas = set(x for e in M for x in e); libres = [l for l in rR if l not in usadas]
        for n in range(len(libres) + 1):
            for S in itertools.combinations(libres, n): yield (tuple(sorted(tuple(sorted(e)) for e in M)), tuple(sorted(S)))
def actuar(conf, pm):
    M, S = conf
    return (tuple(sorted(tuple(sorted((fl(l, pm), fl(m, pm)))) for l, m in M)), tuple(sorted(fl(l, pm) for l in S)))
def canon(tipo, conf, orden, G):
    return min((actuar(conf, pm), tuple(pm[int(c)] for c in orden)) for pm in G)

esperado = {}
for tipo in B.TIPOS:
    k = B.TIPOS[tipo][0]; G = aut(tipo); nl = sum(1 for _ in configs_etiquetadas(tipo))
    import math
    esperado[tipo] = (nl, len(G), nl * math.factorial(k) // len(G))
    # orbitas de configuraciones
    vistos = set(); norb = 0
    for c in configs_etiquetadas(tipo):
        if c in vistos: continue
        norb += 1; vistos |= set(actuar(c, pm) for pm in G)
    esperado[tipo] += (norb,)
    print("tipo %-5s |R|=%d |Aut|=%3d  configuraciones etiquetadas %7d  orbitas de configuracion %4d  camaras esperadas %6d" % (tipo, k, len(G), nl, norb, esperado[tipo][2]), flush=True)
print("total camaras esperadas: %d" % sum(v[2] for v in esperado.values()))

def claves(paquetes):
    ks = collections.defaultdict(list)
    for p in paquetes:
        for l in gzip.open(os.path.join(AQUI, p), "rt"):
            d = json.loads(l)
            if "datos" not in d: continue
            c = d["datos"]; tipo = c.get("tipo") or "gp%d" % c["k"]
            conf = ((tuple(tuple(sorted((tuple(e[0]), tuple(e[1])))) for e in c["conf"][0])), tuple(tuple(x) for x in c["conf"][1]))
            ks[tipo].append((conf, c["orden"], c["estado"]))
    return ks
def comprobar(nombre, paquetes, tipos):
    ks = claves(paquetes); ok_total = True
    print("== %s" % nombre)
    for tipo in tipos:
        G = aut(tipo); L = ks[tipo]; dist = set((c, o) for c, o, _ in L)
        formas = set(canon(tipo, c, o, G) for c, o in dist)
        # cada conf debe ser una configuracion valida (apareamiento de rectas disjuntas, simples distintas)
        rR = set(B.rectas_R(tipo)); validas = True
        for c, o in dist:
            M, S = c; usadas = [x for e in M for x in e] + list(S)
            if len(set(usadas)) != len(usadas) or not set(usadas) <= rR or any(set(l) & set(m) for l, m in M) or sorted(o) != [str(i) for i in range(B.TIPOS[tipo][0])]: validas = False
        todos_unsat = all(e == "unsat" for _, _, e in L)
        bien = len(formas) == esperado[tipo][2] and validas and todos_unsat
        ok_total &= bien
        print("  %-5s claves distintas %6d (con repeticiones %6d); formas canonicas distintas %6d; esperadas %6d; todas validas %s; todas unsat %s -> %s" % (tipo, len(dist), len(L), len(formas), esperado[tipo][2], validas, todos_unsat, "OK" if bien else "FALLA"), flush=True)
    return ok_total
ok1 = comprobar("hipotesis RL5 (certs_liviano_gp + certs_liviano_rl)", ["certs_liviano_gp.jsonl.gz", "certs_liviano_rl.jsonl.gz"], list(B.TIPOS))
ok2 = comprobar("hipotesis RL4+ (certs_segundo_chicos)", ["certs_segundo_chicos.jsonl.gz"], ["r1", "gp2", "gp3", "c3", "gp4", "k1", "c4r4", "c4", "c5"])
print("RESULTADO: RL5 %s; RL4+ %s" % ("OK" if ok1 else "FALLA", "OK" if ok2 else "FALLA"))
