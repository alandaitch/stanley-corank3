# Para las mutaciones que el control acepta, busca pesos concretos que violen el Lema 4.
# Si el control fuera laxo, aparecería un peso sin testigo.
import random, sys, glob
sys.path.insert(0, sys.argv[1])
import control_coordinador_fase2a as c
N, d = 11, sys.argv[2]
rng = random.Random(7)
rectas = c.geometria(N)
lineas = [l.split() for r in sorted(glob.glob(d + '/c*.txt')) for l in open(r) if not l.startswith('SIN')]
def anidado(orden, et, a):
    for t in range(1, len(et)):
        prev = c.cortes(et[t-1][1])
        for L2, U2 in c.cortes(et[t][1]):
            aL2, aU2 = sum(a[x] for x in L2), sum(a[x] for x in U2)
            if not any(sum(a[x] for x in L1) >= aL2 and sum(a[x] for x in U1) >= aU2 for L1, U1 in prev):
                return False
    return True
def pesos(orden):
    dd = [0 if rng.random() < 0.4 else rng.randint(1, 6) for _ in range(N)]
    dd[-1] = max(dd[-1], 1)
    a = {}; s = 0
    for k in range(N - 1, -1, -1):
        s += dd[k]; a[orden[k]] = s
    return a
aceptadas = violadas = 0
for v in rng.sample(lineas, 600):
    i = v.index('orden'); orden = tuple(int(x) for x in v[i+1:i+1+N]); et = c.leer_tipo(v, N)
    muts = []
    cand = [t for t in range(len(et)) if len(et[t][1]) >= 3]
    if cand:
        t = rng.choice(cand); cl = list(et[t][1]); j = rng.randrange(len(cl) - 1); cl[j], cl[j+1] = cl[j+1], cl[j]
        muts.append((orden, et[:t] + [(et[t][0], cl)] + et[t+1:]))
    o = list(orden); j = rng.randrange(N - 1); o[j], o[j+1] = o[j+1], o[j]
    muts.append((tuple(o), et))
    muts.append((orden, et))  # original
    for oo, ee in muts:
        cu = dict(cortes=0, dominancia=0, lema_e=0, selecciones=0)
        if c.controlar(oo, ee, rectas, N, cu) is None:
            aceptadas += 1
            for _ in range(300):
                if not anidado(oo, ee, pesos(oo)):
                    violadas += 1; print('LAXO', oo); break
print('aceptadas', aceptadas, 'con peso violado', violadas)
