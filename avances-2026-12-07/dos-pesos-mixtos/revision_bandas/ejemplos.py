# Punto 5 de la revisión (BANDAS §6): la familia del Lema H0 y el exceso.
# Para cada vector: DS′ (se espera unsat), DS″ (se espera sat), constructor, cruce con z3
# y verificador propio para todo w >= a con el conjunto U de la solución.
# Además: menor |U| posible en DS″ y control con el buscador general de cuadrículas.
# Uso: python3 ejemplos.py SEG
import sys, signal, time, json
sys.path.insert(0, '.')
from lib_bandas import *
import z3

SEG = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
signal.alarm(SEG + 120)
t0 = time.time()

FAMILIA = [(5, 11, 0, 10, 0, 5), (7, 11, 0, 14, 0, 7), (7, 13, 0, 17, 1, 7), (7, 15, 0, 20, 2, 7),
           (7, 15, 0, 21, 0, 7), (9, 11, 0, 18, 0, 9), (9, 13, 0, 22, 1, 9), (9, 15, 0, 26, 2, 9),
           (9, 15, 0, 27, 0, 9), (11, 11, 0, 22, 0, 11), (11, 13, 0, 27, 1, 11), (11, 15, 0, 32, 2, 11),
           (11, 15, 0, 33, 0, 11)]
EXCESO = [(9, 11, 0, 22, 0, 1)]

# U y bandas de la tabla de BANDAS §6 (versión leída por la revisora)
TABLA = {(5, 11, 0, 10, 0, 5): ({0, 1, 2}, {0, 1}),
         (7, 11, 0, 14, 0, 7): ({2, 3, 4}, {1, 2}),
         (9, 11, 0, 18, 0, 9): ({0, 1, 2, 3, 4, 5}, {0, 1, 2}),
         (9, 11, 0, 22, 0, 1): ({0, 1, 2, 3, 4, 5, 6}, {0, 1, 2, 3}),
         (11, 11, 0, 22, 0, 11): ({0, 1, 2, 3, 6, 7}, {0, 1, 3})}


def bandas_de(sol):
    return {k for k in range(len(sol['b'])) if sol['b'][k]}


def min_U(n, m, H, C, V, V3, tiempo_ms=300000):
    """Menor |U| con z3 Optimize sobre el modelo de DS″."""
    S0, var, cnt = modelo_ds2(n, m, tiempo_ms=tiempo_ms)
    O = z3.Optimize()
    O.set('timeout', tiempo_ms)
    for f in S0.assertions():
        O.add(f)
    O.add(cnt['H'] == H, cnt['C'] == C, cnt['V'] == V, cnt['V3'] == V3)
    obj = z3.Sum([z3.If(var['U'][j], 1, 0) for j in range(n)])
    O.minimize(obj)
    r = O.check()
    if r != z3.sat:
        return str(r), None
    M = O.model()
    sol, val, U = extrae(n, m, M, var)
    return len(U), (sol, val, U)


salida = open('ejemplos.jsonl', 'w')
for vec in FAMILIA + EXCESO:
    n, m, H, C, V, V3 = vec
    t1 = time.time()
    r1 = resuelve(n, m, H, C, V, V3, tiempo_ms=600000, solo_ds1=True)
    ds1 = r1 if isinstance(r1, str) else 'sat'
    r2 = resuelve(n, m, H, C, V, V3, tiempo_ms=600000)
    rec = dict(v=vec, ds1=ds1)
    if isinstance(r2, str):
        print(vec, 'DS′', ds1, 'DS″', r2, '%.0fs' % (time.time() - t1))
        rec['ds2'] = r2
    else:
        sol, val, U = r2
        d, f, UU, us = comprueba(sol, val, U, (H, C, V, V3))
        modos = {k: modo(sol, k) for k in bandas_de(sol)}
        print(vec, 'DS′', ds1, 'DS″ sat', 'fallas', len(f), 'U', sorted(UU), 'usadas', sorted(us),
              'bandas (par: modo)', modos, '%.0fs' % (time.time() - t1))
        print('   ' + dibuja(d).replace('\n', '\n   '))
        rec.update(ds2='sat', fallas=f, U=sorted(UU), bandas=modos, sol={k: sol[k] for k in CLAVES})
        if vec in TABLA:
            Ut, Bt = TABLA[vec]
            # ¿admite DS″ una solución con exactamente las bandas y U de la tabla?
            def ex(var, Bt=Bt, Ut=Ut, n=n):
                p = n // 2
                out = [var['b'][k] == (1 if k in Bt else 0) for k in range(p)]
                out += [var['U'][j] if j in Ut else z3.Not(var['U'][j]) for j in range(n)]
                return out
            r3 = resuelve(n, m, H, C, V, V3, tiempo_ms=600000, extra=ex)
            if isinstance(r3, str):
                print('   tabla de la nota: U = %s, bandas %s -> %s' % (sorted(Ut), sorted(Bt), r3))
                rec['tabla'] = r3
            else:
                s3, v3, U3 = r3
                d3, f3, UU3, us3 = comprueba(s3, v3, U3, (H, C, V, V3))
                print('   tabla de la nota: U = %s, bandas %s -> sat, fallas %d' % (sorted(Ut), sorted(Bt), len(f3)))
                rec['tabla'] = 'sat' if not f3 else 'falla'
        k, info = min_U(n, m, H, C, V, V3, tiempo_ms=300000)
        print('   menor |U| en DS″:', k, 'con U =', sorted(info[2]) if info else None)
        rec['min_U'] = k
        if info:
            rec['U_min'] = sorted(info[2])
            dmin, fmin, Umin, usmin = comprueba(*info, vector=(H, C, V, V3))
            assert not fmin
    salida.write(json.dumps(rec) + '\n')
    salida.flush()
    sys.stdout.flush()
salida.close()
print('FIN %.0fs' % (time.time() - t0))
