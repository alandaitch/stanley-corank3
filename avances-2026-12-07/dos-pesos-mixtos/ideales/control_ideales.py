"""Control de punta a punta del Teorema 4 de INDUCCION.md con 7 <= m <= 12.

Copia extendida de mezcla.controlar_configuracion. Cambios:
- admite rectas solo de T con 3 o más puntos (tipos (0, s), s >= 3): "T no uniforme";
- usa cuadricula_pb.relajado_q (z3 pseudobooleano) con tope;
- controla antes la región (Lema 1) y los Lemas 5, 6 y 7 (no_realizables.motivo);
- controla G_Q^0 y G_T^0 por separado con controlar_ideal;
- con n > 2m + 3, arma también la cuadrícula inductiva: reduce con el Lema 3 hasta la base,
  toma la base con z3 y antepone los bloques (Lema 2).

No modifica archivos del repositorio. Correr con python3 -B.

Uso:
  python3 -B control_ideales.py CONFIGS.json INDICE      (una configuración; imprime una línea JSON)
"""
import json
import os
import sys
import time
from collections import Counter

DPM = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(DPM, 'segmentos'))
sys.path.insert(0, DPM)

import mezcla as mz                    # noqa: E402
import induccion as ind                # noqa: E402
import cuadricula_pb as cpb            # noqa: E402
import no_realizables as nr            # noqa: E402
import control_tres_mas_uno as ct      # noqa: E402

P_EJE = {(12, 11, 12, 24, 0, 0), (12, 11, 10, 25, 0, 1)}   # v_A y v_B: eje partido
MIXTOS = {(3, 1), (2, 2), (2, 1), (1, 2), (1, 1)}


def analizar(n, m, mixtas):
    """Rectas completas, tipos, vector y datos de Q y T. Exige el marco de MEZCLA, §1,
    con rectas solo de T de cualquier largo."""
    Q, T = list(range(n)), list(range(n, n + m))
    sQ, sT = set(Q), set(T)
    rectas = ct.completar_rectas(Q + T, [set(L) for L in mixtas])
    tipos = Counter((len(F & sQ), len(F & sT)) for F in rectas)
    for (r, s) in tipos:
        if r >= 1 and s >= 1:
            assert (r, s) in MIXTOS, ('tipo mixto fuera del marco', (r, s))
        elif s == 0:
            assert r <= 3, ('Q no es pavimento', r)
    v = (n, m, tipos[(3, 1)], tipos[(2, 2)], tipos[(2, 1)], tipos[(1, 2)])
    lQ = [len(F & sQ) for F in rectas if len(F & sQ) >= 2]
    lT = [len(F & sT) for F in rectas if len(F & sT) >= 2]
    assert max(lQ) < n, 'Q colineal'
    assert m <= 2 or max(lT) < m, 'T colineal'
    L3 = lQ.count(3)
    largos_T = sorted((x for x in lT if x >= 3), reverse=True)
    return rectas, tipos, v, L3, lQ, lT, largos_T


def motivo_config(v, rectas):
    """Como no_realizables.motivo(v), sin la programación dinámica de la cota (g):
    la configuración misma da los enteros d_q, e_q, h_q, v_q del Lema 7.
    Devuelve (motivo, testigo_g_ok, cotas por punto de T ok)."""
    n, m = v[0], v[1]
    sQ, sT = set(range(n)), set(range(n, n + m))
    tipo = lambda F: (len(F & sQ), len(F & sT))
    porq = {q: Counter() for q in sQ}
    port = {t: Counter() for t in sT}
    for F in rectas:
        k = tipo(F)
        if k in ((3, 1), (2, 2), (2, 1), (1, 2)):
            for p in F:
                (porq[p] if p in sQ else port[p])[k] += 1
    ok_g = all(2 * c[(2, 2)] + c[(3, 1)] + c[(2, 1)] + 2 * c[(1, 2)] <= m
               and c[(2, 2)] + 2 * c[(3, 1)] + c[(2, 1)] <= n - 1 for c in porq.values())
    ok_g &= (sum(c[(2, 2)] for c in porq.values()) == 2 * v[3]
             and sum(c[(3, 1)] for c in porq.values()) == 3 * v[2]
             and sum(c[(2, 1)] for c in porq.values()) == 2 * v[4]
             and sum(c[(1, 2)] for c in porq.values()) == v[5])
    ok_t = all(3 * c[(3, 1)] + 2 * c[(2, 2)] + 2 * c[(2, 1)] + c[(1, 2)] <= n
               and c[(2, 2)] + c[(1, 2)] <= m - 1 for c in port.values())
    if v == nr.V5:
        mot = 'Lema 5'
    elif nr.lema6(v):
        mot = 'Lema 6'
    elif ok_g:
        mot = None                  # el testigo cumple la cota (g): nr.cumple_g(v) es True
    else:
        mot = 'Lema 7' if not nr.cumple_g(v) else None
    return mot, ok_g, ok_t


def ideal_Q(n, L3, S, K):
    D = mz.patron_pavimento(n, L3, sorted(S), sorted(K))
    d = n - 3
    return {(i, j, k) for i in range(d + 1) for j in range(d + 1 - i)
            for k in range(d + 1 - i - j)} - D


def ideal_T(m, lT):
    if m <= 2 or max(lT) == m:
        return set()
    return ct.construir_ideal_dprima(m, lT)[3]


def control_piezas(n, m, rectas, G_Q0, G_T0):
    """controlar_ideal sobre G_Q^0 y G_T^0 solos, con pesos 1 y las rectas restringidas."""
    sQ, sT = set(range(n)), set(range(n, n + m))
    rQ = [F & sQ for F in rectas if len(F & sQ) >= 2]
    ct.controlar_ideal(G_Q0, {q: 1 for q in sQ}, rQ)
    if m >= 3:
        rT = [F & sT for F in rectas if len(F & sT) >= 2]
        ct.controlar_ideal(G_T0, {t: 1 for t in sT}, rT)


def datos_grilla(n, m, filas):
    S = [j for j in range(n) if filas[m - 1][j] == 4]
    K = [j for j in range(n) if filas[m - 1][j] == 2 and j <= n - 3]
    return S, K


def cuadricula_inductiva(v, tope_s):
    """Lema 3 hasta n <= 2m + 3, base con z3, y Lema 2 de vuelta. Devuelve (filas, pasos, base)."""
    m = v[1]
    pasos, w = [], v
    while w[0] > 2 * m + 3:
        paso, w2 = ind.reducir(w)
        assert ind.en_region(w2), ('reducción fuera de la región', w, paso, w2)
        pasos.append(paso)
        w = w2
    r, filas = cpb.relajado_q(*w, tope_s=tope_s)
    if r != 'sat':
        return None, pasos, (w, r)
    ind.controla(w, filas)
    for paso in reversed(pasos):
        filas = ind.anteponer(paso, filas, m)
    ind.controla(v, filas)
    return filas, pasos, (w, r)


def controlar_ideales(n, m, filas, G_Q0, G_T0, rectas, pares):
    Q, T = range(n), range(n, n + m)
    pesos_base = {}
    tiempos = []
    for w, a in pares:
        t0 = time.time()
        G = mz.armar_ideal(n, m, filas, G_Q0, G_T0, w, a)
        pesos = {q: w for q in Q}
        pesos.update({t: a for t in T})
        ct.controlar_ideal(G, pesos, rectas)
        tiempos.append((w, a, len(G), round(time.time() - t0, 1)))
        del G
    return tiempos


def controlar(n, m, mixtas, pares=mz.PARES_PESOS, tope_s=500, inductiva=True):
    t0 = time.time()
    out = {'n': n, 'm': m}
    rectas, tipos, v, L3, lQ, lT, largos_T = analizar(n, m, mixtas)
    out.update(vector=v, L3=L3, largos_T=largos_T,
               rectas_Q3=tipos[(3, 0)], carga=3 * v[2] + 4 * v[3] + 2 * v[4] + 2 * v[5], nm=n * m,
               cono=n <= 2 * m + 3)
    # Lema 1 y Lemas 5, 6, 7: una configuración nunca cae fuera de la región ni en E u X.
    out['en_region'] = ind.en_region(v)
    out['motivo'], out['testigo_g'], out['cotas_T'] = motivo_config(v, rectas)
    out['en_P'] = v in P_EJE
    if not out['en_region'] or out['motivo'] or out['en_P'] or not out['testigo_g'] or not out['cotas_T']:
        out['resultado'] = 'HALLAZGO: vector fuera de la región, excluido por un lema o en P'
        out['tiempo'] = round(time.time() - t0, 1)
        return out
    # Cuadrícula relajada con z3.
    tz = time.time()
    r, filas = cpb.relajado_q(*v, tope_s=tope_s)
    out['z3'] = r
    out['t_z3'] = round(time.time() - tz, 1)
    if r != 'sat':
        out['resultado'] = f'HALLAZGO: z3 {r} en la cuadrícula relajada'
        out['tiempo'] = round(time.time() - t0, 1)
        return out
    ind.controla(v, filas)
    S, K = datos_grilla(n, m, filas)
    assert len(S) <= v[2] <= L3 and not set(S) & set(K)
    G_Q0 = ideal_Q(n, L3, S, K)
    G_T0 = ideal_T(m, lT)
    control_piezas(n, m, rectas, G_Q0, G_T0)
    out['S'], out['K'] = S, K
    out['filas'] = [''.join(mz.NOM[t][0] if t != 3 else 'A' for t in f) for f in filas]
    out['ideales_z3'] = controlar_ideales(n, m, filas, G_Q0, G_T0, rectas, pares)
    # Con n > 2m + 3: la cuadrícula inductiva del Teorema 4.
    if inductiva and n > 2 * m + 3:
        ti = time.time()
        f2, pasos, (w, rb) = cuadricula_inductiva(v, tope_s)
        out['pasos'] = pasos
        out['base'] = w
        out['z3_base'] = rb
        if f2 is None:
            out['resultado'] = f'HALLAZGO: z3 {rb} en la base {w} de la inducción'
            out['tiempo'] = round(time.time() - t0, 1)
            return out
        S2, K2 = datos_grilla(n, m, f2)
        G_Q2 = ideal_Q(n, L3, S2, K2)
        control_piezas(n, m, rectas, G_Q2, G_T0)
        out['ideales_inductiva'] = controlar_ideales(n, m, f2, G_Q2, G_T0, rectas, pares)
        out['t_inductiva'] = round(time.time() - ti, 1)
    out['pares'] = [list(p) for p in pares]
    out['resultado'] = 'aprobado'
    out['tiempo'] = round(time.time() - t0, 1)
    return out


if __name__ == '__main__':
    confs = json.load(open(sys.argv[1]))
    k = int(sys.argv[2])
    c = confs[k]
    try:
        res = controlar(c['n'], c['m'], c['mixtas'])
    except AssertionError as e:
        res = {'n': c['n'], 'm': c['m'], 'resultado': f'FALLA: {e!r}'}
    res['indice'] = k
    res['nombre'] = c.get('nombre', '')
    print('RESULTADO ' + json.dumps(res, ensure_ascii=False), flush=True)
