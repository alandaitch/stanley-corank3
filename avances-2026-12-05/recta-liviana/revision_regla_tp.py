# Revision de regla_INFORME.md: Teorema TP (5.1) y Lema de bordes (5.2). Programa propio.
# Uso: python3 revision_regla_tp.py SEMILLA
import random
import sys
from revision_regla_lib import *

SEM = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = random.Random(SEM)


def pesos_R(k, rng, decreciente=True):
    reg = rng.choice(['iguales', 'chicos', 'medios', 'anchos', 'casi'])
    if reg == 'iguales':
        v = [rng.randint(1, 20)] * k
    elif reg == 'chicos':
        v = [rng.randint(1, 3) for _ in range(k)]
    elif reg == 'medios':
        v = [rng.randint(1, 12) for _ in range(k)]
    elif reg == 'anchos':
        v = [rng.randint(1, 60) for _ in range(k)]
    else:
        b = rng.randint(10, 40)
        v = [b + rng.randint(0, 3) for _ in range(k)]
    if decreciente:
        v = [v[0]] + sorted(v[1:], reverse=True)   # a_1 libre, a_2>=...>=a_k
    return v


def armar(k, rng, p_fusion, p_host, a, pesoL):
    grupos, host = grupos_azar(k, rng, p_fusion, p_host)
    pg = [pesoL() if h else 0 for h in host]
    libres = [pesoL() for _ in range(rng.randint(0, 3))]
    inst = nueva(k, a, grupos, pg, libres)
    while inst['n'] - inst['P'] + sum(1 for x in pg if x > 0) < 2:
        libres.append(pesoL())
        inst = nueva(k, a, grupos, pg, libres)
    return inst


def pesoL_azar(rng):
    modo = rng.choice(['chico', 'medio', 'ancho'])
    hi = {'chico': 3, 'medio': 15, 'ancho': 60}[modo]
    return lambda: rng.randint(1, hi)


def main():
    print('semilla', SEM)
    # ---- 0. sanidad del motor propio: Lema 4 por cortes = Lema de nucleos; (F) implica Lema 4 ----
    n0 = dif0 = Fimp = Fn = 0
    for _ in range(4000):
        k = rng.randint(3, 8)
        a = pesos_R(k, rng, decreciente=rng.random() < 0.7)
        inst = armar(k, rng, rng.random() * 0.8, rng.random(), a, pesoL_azar(rng))
        om = list(range(inst['n']))
        rng.shuffle(om)
        x, y = lema4(inst, om), lema4(inst, om, nucleos=True)
        n0 += 1
        dif0 += (x != y)
        if cond_F(inst, om):
            Fn += 1
            Fimp += (not x)
    print('S0 sanidad: pares', n0, 'cortes!=nucleos', dif0, '| con (F):', Fn, 'sin Lema 4:', Fimp)

    # ---- 1. Lema de bordes: equivale al Lema 4 exacto (sin hipotesis, omega al azar) ----
    n1 = dif1 = anid = 0
    for _ in range(6000):
        k = rng.randint(3, 8)
        a = pesos_R(k, rng, decreciente=rng.random() < 0.5)
        inst = armar(k, rng, rng.random() * 0.8, rng.random(), a, pesoL_azar(rng))
        om = list(range(inst['n']))
        rng.shuffle(om)
        x, y = lema4(inst, om), bordes_criterio(inst, om)
        n1 += 1
        anid += x
        dif1 += (x != y)
    print('B1 Lema de bordes vs Lema 4 directo: casos', n1, 'anidadas', anid, 'no anidadas', n1 - anid, 'discrepancias', dif1)

    # ---- 1b. "clase pegada": con la hipotesis, e <= a(u) para toda clase con exceso ----
    n1b = viol = 0
    for _ in range(3000):
        k = rng.randint(3, 8)
        a = pesos_R(k, rng, decreciente=True)
        cota = min(a)
        pg_max = cota
        grupos, host = grupos_azar(k, rng, rng.random() * 0.8, rng.random())
        pg = [rng.randint(1, pg_max) if h else 0 for h in host]
        inst = nueva(k, a, grupos, pg, [rng.randint(1, 60) for _ in range(2)])
        for s in range(1, k):
            f = fichas(inst, s)
            for u in range(inst['P']):
                aX = inst['w'][u] + f.get(u, 0)
                e = aX - inst['a'][s + 1]
                if e > 0:
                    n1b += 1
                    if not (e <= inst['w'][u] <= cota):
                        viol += 1
    print('B1b clases con exceso bajo la hipotesis:', n1b, 'con e<=a(u)<=min R violada:', viol)
    # control negativo: sigma no decreciente
    n1c = viol_c = 0
    for _ in range(3000):
        k = rng.randint(3, 8)
        a = pesos_R(k, rng, decreciente=False)
        cota = min(a)
        grupos, host = grupos_azar(k, rng, rng.random() * 0.8, rng.random())
        pg = [rng.randint(1, cota) if h else 0 for h in host]
        inst = nueva(k, a, grupos, pg, [rng.randint(1, 60) for _ in range(2)])
        for s in range(1, k):
            f = fichas(inst, s)
            for u in range(inst['P']):
                aX = inst['w'][u] + f.get(u, 0)
                e = aX - inst['a'][s + 1]
                if e > 0:
                    n1c += 1
                    if not (e <= inst['w'][u]):
                        viol_c += 1
    print('B1c (negativo, sigma no decreciente): clases con exceso', n1c, 'con e>a(u):', viol_c)

    # ---- 2. Teorema TP ----
    acept = 0
    con_fus = 0
    ok_F = ok_L4 = 0
    fallos = []
    intentos = 0
    ext_distintas = 0
    while acept < 2000:
        intentos += 1
        k = rng.randint(3, 10)
        pf = rng.choice([0, 0.05, 0.1, 0.2, 0.35, 0.5])
        a = pesos_R(k, rng, decreciente=True)
        inst = armar(k, rng, pf, rng.random(), a, pesoL_azar(rng))
        if not (tp1(inst) and tp2(inst)):
            continue
        acept += 1
        nf = sum(1 for ps in lugares_pares(inst).values() if len(ps) > 1)
        con_fus += (nf > 0)
        # tres extensiones lineales al azar por instancia
        for _ in range(3):
            om = omega_tp(inst, rng)
            f = cond_F(inst, om)
            l = lema4(inst, om)
            ok_F += f
            ok_L4 += l
            if not (f and l):
                fallos.append((k, a, inst['pp'], om))
    print('T1 TP: instancias con TP1 y TP2:', acept, '(de', intentos, 'sorteadas); con >=1 fusion:', con_fus,
          '; ordenes probados', 3 * acept, '; (F) ok', ok_F, '; Lema 4 ok', ok_L4, '; fallas', len(fallos))
    for f in fallos[:3]:
        print('  FALLA', f)

    # ---- 2b. TP con fusiones forzadas y TP1/TP2 cumplidas: se exige >=1 fusion ----
    acept = fall = 0
    intentos = 0
    nfus_hist = defaultdict(int)
    while acept < 1000:
        intentos += 1
        k = rng.randint(4, 12)
        a = pesos_R(k, rng, decreciente=True)
        inst = armar(k, rng, rng.choice([0.3, 0.5, 0.7]), 0.5, a, pesoL_azar(rng))
        nf = sum(1 for ps in lugares_pares(inst).values() if len(ps) > 1)
        if nf == 0 or not (tp1(inst) and tp2(inst)):
            continue
        acept += 1
        nfus_hist[nf] += 1
        om = omega_tp(inst, rng)
        if not (cond_F(inst, om) and lema4(inst, om)):
            fall += 1
    print('T2 TP con >=1 fusion obligada:', acept, 'instancias (de', intentos, 'sorteadas), fallas', fall,
          '; fusiones por instancia', dict(sorted(nfus_hist.items())))

    # ---- 3. Controles negativos de TP ----
    # (a) cuando TP1 o TP2 falla, un orden "casi topologico" (topologico de la parte aciclica / al azar) rompe (F)?
    neg_n = neg_F = neg_L4 = 0
    for _ in range(3000):
        k = rng.randint(4, 8)
        a = pesos_R(k, rng, decreciente=True)
        inst = armar(k, rng, 0.5, 0.5, a, pesoL_azar(rng))
        if tp1(inst) and tp2(inst):
            continue
        om = list(range(inst['n']))
        rng.shuffle(om)
        neg_n += 1
        neg_F += (not cond_F(inst, om))
        neg_L4 += (not lema4(inst, om))
    print('N1 control negativo (TP falla, omega al azar): casos', neg_n, '(F) falla en', neg_F, 'Lema 4 falla en', neg_L4)
    # (b) hipotesis TP rota: sigma creciente (a_2<=...<=a_k estricto)
    neg_n = neg_F = 0
    for _ in range(3000):
        k = rng.randint(4, 8)
        a = pesos_R(k, rng, decreciente=True)
        a = [a[0]] + list(reversed(a[1:]))
        if len(set(a[1:])) == 1:
            continue
        inst = armar(k, rng, 0.1, 0.5, a, pesoL_azar(rng))
        if not (tp1(inst) and tp2(inst)):
            continue
        om = omega_tp(inst, rng)
        neg_n += 1
        neg_F += (not cond_F(inst, om))
    print('N2 control negativo (TP1,TP2 ok pero sigma creciente): casos', neg_n, '(F) falla en', neg_F)
    # (c) orden que NO extiende ≺ con TP1,TP2 ciertos
    neg_n = neg_F = 0
    for _ in range(3000):
        k = rng.randint(4, 8)
        a = pesos_R(k, rng, decreciente=True)
        inst = armar(k, rng, 0.1, 0.5, a, pesoL_azar(rng))
        if not (tp1(inst) and tp2(inst)):
            continue
        om = list(range(inst['n']))
        rng.shuffle(om)
        neg_n += 1
        neg_F += (not cond_F(inst, om))
    print('N3 control negativo (TP ok, omega al azar que no extiende ≺): casos', neg_n, '(F) falla en', neg_F)


if __name__ == '__main__':
    main()
