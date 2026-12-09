"""Cuarta ronda, tareas 4 y 6: el punto bueno forzado y las cotas de la §5.

Uso: python3 ronda4_cotas.py
Partes:
A. Los 36 vectores. Compara C + H con n(n - 3)/2. Cuenta los puntos buenos forzados por la suma.
   Corre además mi modelo por punto con "sin punto bueno": h_q + c_q <= n - 3 en todo q.
   Mi modelo sigue la descripción de CUADRADOS_UNO_TRES §5 y lo comparo con barrido.factible.
B. Cota del modelo con delta = 0 y H = 0: 3V3 + 2V <= 3(mu - 2). Para n <= 13 y 3 <= mu <= n - 1,
   mira los (V, V3) con 3V3 + 2V entre 3(mu - 2) - 1 y 3(mu - 2) + 2.
   Hasta la cota usa barrido.factible (caja negra). Por encima usa mi modelo, con 60 s por vector.
   En los vectores que alcanzan la cota: menor k con R-sat y k bandas, cotas, cuadrícula verificada.
   Con k >= 2, corre además mi modelo sin punto bueno.
"""
import time
import z3
import nucleo as N
import ronda4_bandas as B
from reduccion_r import factible   # es barrido.factible (busquedas_cuadrados)


def empaque_triangulos(m):
    """Máximo de triángulos de K_m sin aristas comunes (Spencer)."""
    v = (m * ((m - 1) // 2)) // 3
    if m % 6 == 5:
        v -= 1
    return max(v, 0)


def modelo(n, m, H, C, V, V3, sin_bueno=False, tope_ms=None):
    """Mi modelo por punto. Con sin_bueno, todo punto de Q cumple h_q + c_q <= n - 3.

    Rompe la simetría: c_q no crece con q, y lo mismo en P. Con tope_ms, devuelve None si z3 no decide.
    """
    if H + C > n * (n - 1) // 2 or C + V + 3 * V3 > m * (m - 1) // 2:
        return False
    if 2 * H + 4 * C + 2 * V + 3 * V3 > n * m or V3 > empaque_triangulos(m):
        return False
    s = z3.Solver()
    if tope_ms is not None:
        s.set('timeout', tope_ms)
    tope = n - 3 if sin_bueno else n - 1
    Q = [[z3.Int('q%d_%s' % (i, x)) for x in 'hkvt'] for i in range(n)]
    T = [[z3.Int('t%d_%s' % (i, x)) for x in 'hkvt'] for i in range(m)]
    for h, k, v, t in Q:
        s.add(h >= 0, k >= 0, v >= 0, t >= 0, h + 2 * k + 2 * v + 3 * t <= m)
        s.add(k <= C, h <= H, h + k <= tope)
    for h, k, v, t in T:
        s.add(h >= 0, k >= 0, v >= 0, t >= 0, 2 * h + 2 * k + v + t <= n, v + k + 2 * t <= m - 1)
    for X in (Q, T):
        for a, b in zip(X, X[1:]):
            s.add(a[1] >= b[1])
    for i, total in enumerate((2 * H, 2 * C, V, V3)):
        s.add(z3.Sum([q[i] for q in Q]) == total)
    for i, total in enumerate((H, 2 * C, 2 * V, 3 * V3)):
        s.add(z3.Sum([t[i] for t in T]) == total)
    r = s.check()
    if r == z3.unknown:
        if tope_ms is None:
            raise RuntimeError('z3 no decide')
        return None
    return r == z3.sat


def parte_A():
    print('A. punto bueno forzado en los 36 vectores', flush=True)
    print('   vector | C + H | n(n-3)/2 | puntos buenos forzados por la suma | modelo | modelo sin punto bueno',
          flush=True)
    resumen = {'suma': 0, 'modelo': 0, 'desacuerdo con barrido': 0}
    for v in B.VECTORES:
        n, m, H, C, V, V3 = v
        cota = n * (n - 3) // 2
        g = max(0, C + H - cota)
        mio_ok = modelo(*v)
        caja = factible(*v)
        sb = modelo(*v, sin_bueno=True)
        resumen['suma'] += g > 0
        resumen['modelo'] += (not sb)
        resumen['desacuerdo con barrido'] += (mio_ok != caja)
        print('   %s | %d | %d | %d | %s | %s' % (
            v, C + H, cota, g, 'factible' if mio_ok else 'NO factible',
            'factible' if sb else 'NO factible: hay un punto bueno'), flush=True)
    print('   vectores con punto bueno forzado: por la suma %d, por el modelo %d; '
          'desacuerdos de mi modelo con barrido.factible: %d' % (
              resumen['suma'], resumen['modelo'], resumen['desacuerdo con barrido']), flush=True)


def menor_k(v):
    n = v[0]
    for k in range(0, n // 2):
        if B.tuplas_k(*v, k):
            return k
    return None


def ceil_div(a, b):
    return -((-a) // b)


def parte_B():
    print('\nB. cota del modelo con delta = 0 y H = 0', flush=True)
    for n in (5, 7, 9, 11, 13):
        p = n // 2
        for mu in range(3, n):
            m = 2 * mu + 1
            C = p * mu + 1
            cota = 3 * (mu - 2)
            maximo, alcanzan, sin_decidir = None, [], []
            t1 = time.time()
            for V3 in range(1, cota // 3 + 2):
                for V in range(0, cota // 2 + 2):
                    x = 3 * V3 + 2 * V
                    if x < cota - 1 or x > cota + 2:
                        continue
                    if x <= cota:
                        ok = factible(n, m, 0, C, V, V3)
                    else:
                        ok = modelo(n, m, 0, C, V, V3, tope_ms=60000)
                        if ok is None:
                            sin_decidir.append((V, V3))
                            continue
                    if ok:
                        maximo = x if maximo is None else max(maximo, x)
                        if x == cota:
                            alcanzan.append((V, V3))
            linea = '   n %d mu %d (m %d): máximo factible de 3V3 + 2V en la ventana %s, cota %d%s (%.0f s)' % (
                n, mu, m, maximo, cota, ', sin decidir %s' % sin_decidir if sin_decidir else '', time.time() - t1)
            for V, V3 in alcanzan:
                v = (n, m, 0, C, V, V3)
                k = menor_k(v)
                nota = ceil_div(mu - 3, 2)
                infA = ceil_div(3 * V3 + 2 * V + 3 - m, 3)
                infB = 3 * V3 + 2 * V + 3 - 2 * mu - p
                inf = max(0, infA, infB)
                txt = 'k mínimo %s, (mu - 3)/2 redondeado %d, cota inferior propia %d' % (k, nota, inf)
                if k is not None:
                    tu = B.tuplas_k(*v, k)
                    pasan = 0
                    for tupla in tu:
                        pasan += B.construir(*v, k, tupla, caja=False)['ok']
                    bl = ' '.join(N.orden(p, p * mu + 1 - (C - k), 0, tu[0])[0])
                    txt += ', tuplas %d, pasan %d, bloques de la primera %s' % (len(tu), pasan, bl)
                    if k >= 2:
                        sb = modelo(*v, sin_bueno=True, tope_ms=120000)
                        txt += ', modelo sin punto bueno: %s' % {True: 'factible', False: 'NO factible',
                                                                 None: 'sin decidir'}[sb]
                linea += '\n      alcanza (V, V3) = (%d, %d): %s' % (V, V3, txt)
            print(linea, flush=True)


if __name__ == '__main__':
    t0 = time.time()
    parte_A()
    t1 = time.time()
    print('   (%.0f s)' % (t1 - t0), flush=True)
    parte_B()
    print('   (%.0f s)' % (time.time() - t1), flush=True)
