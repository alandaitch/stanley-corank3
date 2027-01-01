# Errores sembrados para control_coordinador_fase2a.py (sesión coordinadora).
# Intercambia dos clases vecinas en una etapa con tres clases o más, o dos puntos vecinos del orden.
import random, sys, glob
sys.path.insert(0, sys.argv[1])
import control_coordinador_fase2a as c
N, d = 11, sys.argv[2]
rng = random.Random(7)
rectas = c.geometria(N)
lineas = [l.split() for r in sorted(glob.glob(d + '/c*.txt')) for l in open(r) if not l.startswith('SIN')]
rech = {'clases': 0, 'orden': 0}; tot = {'clases': 0, 'orden': 0}
for v in rng.sample(lineas, 600):
    i = v.index('orden'); orden = tuple(int(x) for x in v[i+1:i+1+N]); et = c.leer_tipo(v, N)
    # mutación 1: intercambiar dos clases vecinas en una etapa al azar con >= 3 clases (t >= 1)
    cand = [t for t in range(len(et)) if len(et[t][1]) >= 3]
    if cand:
        t = rng.choice(cand); cl = list(et[t][1]); j = rng.randrange(len(cl) - 1); cl[j], cl[j+1] = cl[j+1], cl[j]
        et2 = et[:t] + [(et[t][0], cl)] + et[t+1:]
        tot['clases'] += 1
        cu = dict(cortes=0, dominancia=0, lema_e=0, selecciones=0)
        if c.controlar(orden, et2, rectas, N, cu): rech['clases'] += 1
    # mutación 2: intercambiar dos puntos vecinos del orden
    o = list(orden); j = rng.randrange(N - 1); o[j], o[j+1] = o[j+1], o[j]
    tot['orden'] += 1
    cu = dict(cortes=0, dominancia=0, lema_e=0, selecciones=0)
    if c.controlar(tuple(o), et, rectas, N, cu): rech['orden'] += 1
print('originales: ver corrida completa (0 errores)')
for k in tot: print(k, 'rechazados', rech[k], 'de', tot[k])
