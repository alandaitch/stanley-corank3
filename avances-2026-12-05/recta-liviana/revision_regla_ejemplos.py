# Ejemplos concretos para la revision: TP vale y tmin (o diag_tmin) viola (F); TP falla y la regla cumple (F).
import random
from revision_regla_lib import *
from revision_regla_r2 import enumerar_cfg, sigma_de, instancia, omega_regla

def mostrar(inst, om, aw):
    g = lugares_pares(inst)
    print('   sigma-posiciones; pesos a_1..a_k =', aw)
    print('   lugares (pares):', {u: g[u] for u in sorted(g) if len(g[u]) > 1}, '(solo fusionados; el resto, un par por lugar)')

rng = random.Random(5)
cfgs = enumerar_cfg(5)
vistos = 0
print('== k=5: TP1 y TP2 valen y tmin viola (F), pocas fusiones primero')
cand = []
for grupos, host in cfgs:
    nf = sum(1 for g in grupos if len(g) > 1)
    if nf == 0:
        continue
    for r1 in range(5):
        aw = [10, 9, 8, 7, 6]
        cfg = dict(grupos=grupos, pg=[1 if h else 0 for h in host], libres=[1, 1])
        inst = instancia(cfg, aw, sigma_de(5, aw, r1))
        if tp1(inst) and tp2(inst):
            om = omega_regla(inst, 'tmin')
            if not cond_F(inst, om):
                cand.append((nf, [g for g in grupos if len(g) > 1], r1, inst, om, aw))
cand.sort(key=lambda x: x[0])
nf, fus, r1, inst, om, aw = cand[0]
g = lugares_pares(inst)
print('  fusiones (en posiciones de sigma):', [sorted(v) for v in g.values() if len(v) > 1], 'pesos', aw)
print('  omega de tmin (lugar: pares):', [sorted(g[u]) for u in om if u in g])
print('  (F) falla:', not cond_F(inst, om), '; extiende ≺:', all(om.index(u) < om.index(v) for u, vs in grafo_prec(inst)[1].items() for v in vs))
print('  Lema 4 exacto con anfitriones de peso 1 (instancia concreta; True = la pila igual vale):', lema4(inst, om))

print('== k=5: instancias donde R2 solo funciona con r_1 = el 4.o mas pesado (rango 3), hipotesis cumplida')
from revision_regla_r2 import probar, pesos_R, pesos_L
rng2 = random.Random(3)
hallados = []
for grupos, host in cfgs:
    for _ in range(40):
        v, reg = pesos_R(5, rng2)
        aw = sorted(v, reverse=True)
        pg, libres = pesos_L(rng2, host, min(aw))
        cfg = dict(grupos=grupos, pg=pg, libres=libres)
        r = probar(cfg, aw, 5)
        if r and r[0] == 3:
            hallados.append((sum(1 for g in grupos if len(g) > 1), grupos, host, aw, pg, libres, r))
            break
hallados.sort(key=lambda x: x[0])
for h in hallados[:2]:
    print('  fusiones:', h[0], '| grupos de pares (etiquetas 0..4, 0 = el mas pesado):', h[1])
    print('  anfitrion (True) o virtual (False) por grupo:', h[2], '| pesos R:', h[3], '| pesos de grupos:', h[4], '| libres:', h[5], '| primer exito:', h[6])
print('  configuraciones distintas halladas:', len(hallados))
