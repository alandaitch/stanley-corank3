"""revision_s6b_gamma: control del criterio exacto (§6.12) y del Teorema γ (§6.13).

Autor: Claude Opus 5.5 (IA). 5 de diciembre de 2026. Ningún humano lo revisó.
Generador propio de L ∪ R (revision_s6b_lib.config_LR). Para cada instancia:
  - pesos de R en cuatro modos (iguales, múltiplos, grandes, chicos) y gamma(R)
    por fuerza bruta sobre todas las sumas de subconjuntos;
  - a(L) = gamma (borde) o a(L) en [|L|, gamma], repartido al azar en L;
  - r_1 al azar, resto decreciente con desempates al azar;
  - muchos omega al azar (todos si hay <= 6 lugares).
Cada pila pasa check_1axis; con masa <= FULLMAX, full_check_1axis.
Además compara el criterio exacto (con bordes) contra check_1axis en pilas
sin la hipótesis. Control negativo: a(L) = gamma + 1.
Uso: python3 revision_s6b_gamma.py [semilla] [instancias]
"""
import random
import sys
import time
from itertools import permutations
from revision_s6b_lib import ag, config_LR, pila_recta_fija, criterio_exacto, gamma_R, masa

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 1
NINST = int(sys.argv[2]) if len(sys.argv) > 2 else 1500
FULLMAX = 90
OMEGAS = 25
rng = random.Random(SEED)


def pesos_R(R, modo):
    k = len(R)
    if modo == "iguales":
        w = rng.randint(2, 12)
        return {r: w for r in R}
    if modo == "multiplos":
        m = rng.randint(2, 6)
        return {r: m * rng.randint(1, 4) for r in R}
    if modo == "grandes":
        return {r: rng.randint(15, 120) for r in R}
    return {r: rng.randint(3, 14) for r in R}  # chicos: gamma suele ser chico


def reparto(L, T):
    """T >= |L| repartido en L con pesos >= 1."""
    a = {u: 1 for u in L}
    resto = T - len(L)
    if rng.random() < 0.3:
        a[rng.choice(L)] += resto
    else:
        for _ in range(resto):
            a[rng.choice(L)] += 1
    return a


def sigma_de(R, a):
    r1 = rng.choice(R)
    rest = [r for r in R if r != r1]
    rng.shuffle(rest)
    rest.sort(key=lambda r: -a[r])  # sort estable: desempate al azar
    return [r1] + rest


def omegas(lugares):
    if len(lugares) <= 6:
        return [list(p) for p in permutations(lugares)]
    out = []
    for _ in range(OMEGAS):
        o = lugares[:]
        rng.shuffle(o)
        out.append(o)
    return out


def instancia(neg=False):
    while True:
        k = rng.randint(4, 7)
        geo, L, R, virt = config_LR(k, rng, p_abs=rng.choice([0.0, 0.2, 0.4]),
                                    p_fus=rng.choice([0.3, 0.6, 0.9]))
        modo = rng.choice(["iguales", "multiplos", "grandes", "chicos"])
        aR = pesos_R(R, modo)
        g = gamma_R(list(aR.values()))
        T = g + 1 if neg else (g if rng.random() < 0.5 else rng.randint(len(L), g) if g >= len(L) else g)
        if T < len(L):
            continue
        a = dict(aR)
        a.update(reparto(L, T))
        return geo, L, R, virt, a, g, T, modo


t0 = time.time()
st = dict(inst=0, pilas=0, fallas=0, full=0, full_fallas=0, borde=0, crit_ok=0, crit_des=0)
contra = None
for i in range(NINST):
    geo, L, R, virt, a, g, T, modo = instancia()
    st["inst"] += 1
    st["borde"] += (T == g)
    lugares = list(L) + list(virt.values())
    sigma = sigma_de(R, a)
    full_hecho = False
    for om in omegas(lugares):
        stg = pila_recta_fija(geo, L, R, virt, a, sigma, om)
        ok, msg = ag.check_1axis(geo, a, stg)
        st["pilas"] += 1
        c = criterio_exacto(geo, L, R, virt, a, sigma, om)
        if c != ok:
            st["crit_des"] += 1
        if not ok:
            st["fallas"] += 1
            if contra is None:
                contra = (sigma, om, a, [sorted(l) for l in geo.lines if len(l) > 2], msg)
            continue
        if not full_hecho and masa(a, geo) <= FULLMAX:
            full_hecho = True
            st["full"] += 1
            okf, msgf = ag.full_check_1axis(geo, a, stg)
            if not okf:
                st["full_fallas"] += 1
                print("FALLA FULL", msgf, sigma, om, a)
print("HIPOTESIS gamma>=a(L):", st, "tiempo %.1fs" % (time.time() - t0))
if contra:
    print("CONTRAEJEMPLO", contra)

# criterio exacto fuera de la hipótesis: sigma y omega al azar, pesos chicos
t1 = time.time()
cs = dict(pilas=0, validas=0, desacuerdos=0)
for i in range(NINST // 2):
    k = rng.randint(4, 7)
    geo, L, R, virt = config_LR(k, rng)
    a = {p: rng.randint(1, 9) for p in geo.points}
    sigma = R[:]
    rng.shuffle(sigma)
    lug = list(L) + list(virt.values())
    for _ in range(5):
        rng.shuffle(lug)
        stg = pila_recta_fija(geo, L, R, virt, a, sigma, lug)
        ok = ag.check_1axis(geo, a, stg)[0]
        c = criterio_exacto(geo, L, R, virt, a, sigma, lug)
        cs["pilas"] += 1
        cs["validas"] += ok
        cs["desacuerdos"] += (ok != c)
print("CRITERIO EXACTO sin hipótesis:", cs, "tiempo %.1fs" % (time.time() - t1))

# control negativo: a(L) = gamma + 1
t2 = time.time()
ng = dict(inst=0, inst_con_falla=0, pilas=0, fallas=0)
ejemplo = None
for i in range(NINST // 3):
    geo, L, R, virt, a, g, T, modo = instancia(neg=True)
    ng["inst"] += 1
    sigma = sigma_de(R, a)
    lug = list(L) + list(virt.values())
    falla = False
    for om in omegas(lug):
        stg = pila_recta_fija(geo, L, R, virt, a, sigma, om)
        ok, msg = ag.check_1axis(geo, a, stg)
        ng["pilas"] += 1
        if not ok:
            ng["fallas"] += 1
            falla = True
            if ejemplo is None or masa(a, geo) < masa(ejemplo[3], geo_e):
                ejemplo = (sigma, om, sorted(l) if False else None, a, msg,
                           [sorted(l) for l in geo.lines if len(l) > 2], g)
                geo_e = geo
    ng["inst_con_falla"] += falla
print("NEGATIVO a(L)=gamma+1:", ng, "tiempo %.1fs" % (time.time() - t2))
if ejemplo:
    s, om, _, a, msg, lines, g = ejemplo
    print("EJEMPLO NEGATIVO de menor masa: gamma=%d sigma=%s omega=%s a=%s rectas_largas=%s %s"
          % (g, s, om, a, lines, msg))
