# (biblioteca) Control propio de la reduccion por simetria (item 1b) y de que los paquetes de certificados cubren TODAS las orbitas (configuracion, camara).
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

