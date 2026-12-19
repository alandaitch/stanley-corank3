"""Tercera ronda, tarea 3: DS′ y DS″ en los vectores que quedan.

Uso: python3 ronda3_ds.py [--parte I/K] [--extra] [LOG ...]
Lee las líneas "queda" de los registros de ronda3_residuo.py. Con --extra agrega los seis vectores del coordinador.
Con --parte I/K toma solo los vectores de índice I, I + K, I + 2K, ... (para repartir el cómputo).
Para cada vector con delta < 0 (exceso): solver exacto sin cota sobre s y reduccion_r.resolver_ds (pedido del
coordinador). Para cada vector con delta >= 0:
- hipótesis R-sat con delta libre (implementación propia);
- solver exacto propio de DS′ con smin = max(0, mu - delta); controla su solución con nucleo.control_completo;
- z3 (ds_prima.resolver2, tope 300 s); controla su solución igual;
- si ninguno halla DS′: reduccion_r.resolver_ds como caja negra. Esa función corre z3 otra vez y después
  bandas.resolver3 (DS″, tope 900 s), y verifica DS″ con bandas.verificar3. Anoto su respuesta, las bandas y U.
Con --extra corre además las cajas negras del residuo (R, modelo por punto, R′, R-es, R-ew) en los seis vectores.
"""
import io
import re
import sys
import time
import contextlib
import nucleo as N
import ds_exacto as D
import reduccion_r as R
import r_prima as RP
import reduccion_es as E
from ds_prima import resolver2

EXTRA = [(11, 11, 0, 26, 0, 3), (11, 11, 2, 24, 0, 7), (11, 11, 3, 25, 0, 5),
         (7, 15, 0, 20, 2, 7), (7, 15, 0, 21, 0, 7), (7, 15, 0, 21, 1, 6)]


def leer(logs):
    res = []
    for f in logs:
        for linea in open(f):
            m = re.match(r'\s+queda \((\d+), (\d+), (\d+), (\d+), (\d+), (\d+)\)', linea)
            if m:
                res.append(tuple(int(x) for x in m.groups()))
    return res


def controlar(sol, H, C, V, V3):
    try:
        P = N.armar_ds(sol)
        err, _ = N.control_completo(P, sol, H, C, V, V3)
    except N.Falla as e:
        err = ['armado: %s' % e]
    return err


def cajas_negras(v):
    n, m, H, C, V, V3 = v
    r = any(R.hipotesis(n, m, H, C, V, V3, F) for F in R.admitidas(m, V, V3))
    fac = R.factible(*v)
    rp = bool(RP.candidatas(*v))
    res = bool(E.admitidas(*v, 'es'))
    rew = bool(E.admitidas(*v, 'ew'))
    return 'R %s, modelo por punto %s, R′ %s, R-es %s, R-ew %s' % (r, fac, rp, res, rew)


def resumen(sol):
    return 's %s h %s t %s g %s es %d ew %d gl %d' % (sol['s'], sol['h'], sol['t'], sol['g'],
                                                     sol['es'], sol['ew'], sol['gl'])


def procesar(v, extra):
    n, m, H, C, V, V3 = v
    p, mu = n // 2, m // 2
    delta = p * mu + 1 - C
    hol = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
    print('vector', v, 'delta', delta, 'holgura', hol, 'm par' if m % 2 == 0 else 'm impar', flush=True)
    if extra:
        print('   cajas negras:', cajas_negras(v), flush=True)
    if delta < 0:
        # exceso: DS′ admite a lo sumo p mu + 1 cuadrados. Lo confirmo con el solver exacto sin cota sobre s,
        # y resolver_ds lo confirma con z3 antes de DS″.
        t0 = time.time()
        dp = D.resolver(*v, smin=0)
        txt = 'sin solución' if dp is None else 'SOLUCIÓN, errores %s, %s' % (controlar(dp, H, C, V, V3), resumen(dp))
        print('   exceso; solver exacto (smin = 0): %s, %.1f s' % (txt, time.time() - t0), flush=True)
        return ds_doble_prima(v)
    tu = N.tuplas_rsat(*v, dmax=None)
    print('   R-sat con delta libre: %d tuplas' % len(tu), flush=True)
    t0 = time.time()
    dp = D.resolver_delta(*v)
    txt = 'sin solución' if dp is None else 'solución, errores %s, %s' % (controlar(dp, H, C, V, V3), resumen(dp))
    print('   solver exacto (smin = %d): %s, %.1f s' % (max(0, mu - delta), txt, time.time() - t0), flush=True)
    t0 = time.time()
    r = resolver2(*v, tope=300)
    if r == 'tope':
        z3 = 'tope'
    elif r is None:
        z3 = 'sin solución'
    else:
        z3 = 'solución, errores %s, %s' % (controlar(r, H, C, V, V3), resumen(r))
    print('   z3 (tope 300 s): %s, %.1f s' % (z3, time.time() - t0), flush=True)
    hay_dp, hay_z3 = dp is not None, isinstance(r, dict)
    if r != 'tope' and hay_dp != hay_z3:
        print('   DISCREPANCIA solver exacto / z3', flush=True)
    if hay_dp or hay_z3:
        return 'DS′'
    return ds_doble_prima(v)


def ds_doble_prima(v):
    """reduccion_r.resolver_ds como caja negra. Captura su salida: allí están el resultado de DS′ (z3),
    las bandas y U de DS″."""
    t0 = time.time()
    salida = io.StringIO()
    try:
        with contextlib.redirect_stdout(salida):
            resp = R.resolver_ds(*v)
    except Exception as e:   # noqa: BLE001
        resp = 'EXCEPCIÓN %r' % (e,)
    texto = salida.getvalue()
    d1 = re.search(r"DS′ (\S+)", texto)
    b = re.search(r"bandas (\[[^\]]*\]|None)", texto)
    u = re.search(r"U (\{[^}]*\}|\[[^\]]*\]|None|set\(\))", texto)
    print('   resolver_ds: %s; DS′ por z3: %s; bandas %s; U %s; %.1f s' % (
        resp, d1.group(1) if d1 else '?', b.group(1) if b else '?', u.group(1) if u else '?', time.time() - t0),
        flush=True)
    for linea in texto.splitlines():
        print('      salida de resolver_ds:', linea.strip()[:200], flush=True)
    return resp


def main(args):
    parte, extra, logs = None, False, []
    i = 0
    while i < len(args):
        if args[i] == '--parte':
            a, k = args[i + 1].split('/')
            parte = (int(a), int(k))
            i += 2
        elif args[i] == '--extra':
            extra = True
            i += 1
        else:
            logs.append(args[i])
            i += 1
    vs = leer(logs)
    if extra:
        vs = vs + [v for v in EXTRA if v not in vs]
    if parte:
        vs = vs[parte[0]::parte[1]]
    t0 = time.time()
    cuenta = {}
    for v in vs:
        r = procesar(v, extra and v in EXTRA)
        cuenta[r] = cuenta.get(r, 0) + 1
    print('RESUMEN', dict(sorted(cuenta.items())), 'vectores', len(vs), flush=True)
    print('tiempo %.1f s' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
