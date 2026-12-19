# Revision: cada regla sola (tmin, diag_tmin), con r_1 cualquiera, sobre las 12.350 configuraciones de k=5.
# El informe dice: tmin sola deja 651 camaras sin cubrir; diag_tmin sola, 6. Aqui se cuentan configuraciones con
# al menos un vector de pesos donde la regla sola no da pila (cota inferior: es un muestreo).
import random, sys
from collections import defaultdict
from revision_regla_r2 import enumerar_cfg, probar, pesos_R, pesos_L

VECES = int(sys.argv[1])
rng = random.Random(21)
cfgs = enumerar_cfg(5)
mal = {'tmin': set(), 'diag_tmin': set(), 'R2': set()}
for ci, (grupos, host) in enumerate(cfgs):
    for _ in range(VECES):
        v, reg = pesos_R(5, rng)
        aw = sorted(v, reverse=True)
        pg, libres = pesos_L(rng, host, min(aw))
        cfg = dict(grupos=grupos, pg=pg, libres=libres)
        for nom, rg in (('tmin', ('tmin',)), ('diag_tmin', ('diag_tmin',)), ('R2', ('tmin', 'diag_tmin'))):
            if probar(cfg, aw, 5, reglas=rg) is None:
                mal[nom].add(ci)
print('k=5, %d vectores de pesos por configuracion, r_1 cualquiera' % VECES)
for nom in ('tmin', 'diag_tmin', 'R2'):
    print('  %s sola: configuraciones con alguna instancia sin pila: %d de %d' % (nom, len(mal[nom]), len(cfgs)))
