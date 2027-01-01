# Revision de regla_INFORME.md: conteo de camaras de gp5 (12.350), conteo "TP vale para algun r_1" (2.560)
# y relacion entre TP y las reglas tmin / diag_tmin (5.1, "Lecturas"). Programa propio.
# Uso: python3 revision_regla_conteo.py SEMILLA
import random
import sys
from collections import defaultdict
from revision_regla_lib import *
from revision_regla_r2 import enumerar_cfg, sigma_de, instancia, omega_regla

SEM = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = random.Random(SEM)


def es_extension(inst, om):
    """om (lista de ids, con libres) extiende ≺?  Devuelve True si para todo u≺v, u va antes que v."""
    pos = {u: i for i, u in enumerate(om)}
    g, suc = grafo_prec(inst)
    return all(pos[u] < pos[v] for u in suc for v in suc[u])


def main():
    print('semilla', SEM)
    cfgs = enumerar_cfg(5)
    print('configuraciones rotuladas de k=5 (= camaras con orden fijo):', len(cfgs))
    por_fus = defaultdict(int)
    tp_algun = defaultdict(int)
    for grupos, host in cfgs:
        nf = sum(1 for g in grupos if len(g) > 1)
        por_fus[nf] += 1
        aw = [10, 9, 8, 7, 6]
        cfg = dict(grupos=grupos, pg=[1 if h else 0 for h in host], libres=[1, 1])
        for r1 in range(5):
            inst = instancia(cfg, aw, sigma_de(5, aw, r1))
            if tp1(inst) and tp2(inst):
                tp_algun[nf] += 1
                break
    print('camaras por numero de fusiones:', dict(sorted(por_fus.items())))
    print('camaras donde TP1 y TP2 valen para algun r_1:', dict(sorted(tp_algun.items())), 'total', sum(tp_algun.values()))

    # relacion TP <-> reglas, k = 5 (todas las configuraciones, todo r_1, 2 vectores de pesos) y k = 6 al azar
    for k, fuente in ((5, 'todas las configuraciones de k=5, todo r_1'), (6, 'k=6 al azar, todo r_1')):
        n = 0
        tp_y = defaultdict(int)       # (TP, regla) -> cuentas
        ext_falla = defaultdict(int)
        if k == 5:
            lista = cfgs
        else:
            lista = []
            for _ in range(4000):
                grupos, host = grupos_azar(6, rng, rng.choice([0, 0.1, 0.3, 0.6]), 0.6)
                lista.append(([[(s - 1, t - 1) for s, t in g] for g in grupos], host))
        for grupos, host in lista:
            for _ in range(2):
                aw = sorted([rng.randint(1, 30) for _ in range(k)], reverse=True)
                cfg = dict(grupos=grupos, pg=[1 if h else 0 for h in host], libres=[1, 1])
                for r1 in range(k):
                    inst = instancia(cfg, aw, sigma_de(k, aw, r1))
                    tp = tp1(inst) and tp2(inst)
                    for rg in ('tmin', 'diag_tmin'):
                        om = omega_regla(inst, rg)
                        F = cond_F(inst, om)
                        tp_y[(tp, rg, F)] += 1
                        if tp:
                            ext_falla[(rg, es_extension(inst, om))] += 1
                    n += 1
        print('---', fuente, ': (config, r_1, pesos) =', n)
        for rg in ('tmin', 'diag_tmin'):
            print('  %s: TP vale y (F) vale: %d ; TP vale y (F) falla: %d ; TP falla y (F) vale: %d ; TP falla y (F) falla: %d' % (
                rg, tp_y[(True, rg, True)], tp_y[(True, rg, False)], tp_y[(False, rg, True)], tp_y[(False, rg, False)]))
            print('  %s cuando TP vale: extiende ≺ en %d casos, no la extiende en %d' % (
                rg, ext_falla[(rg, True)], ext_falla[(rg, False)]))


if __name__ == '__main__':
    main()
