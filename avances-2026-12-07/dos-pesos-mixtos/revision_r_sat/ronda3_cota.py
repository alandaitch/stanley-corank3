"""Tercera ronda, tarea 4: la cota mu <= n con 0 <= delta <= p en el modelo por punto.

Uso: python3 ronda3_cota.py
La prueba usa h_q + c_q <= n - 1 en cada punto q de Q. barrido.factible la impone en la línea
"hq[k] + cq[k] <= n - 1", y su primer filtro pide H + C <= n(n - 1)/2. Las dos dan 2H + 2C <= n(n - 1).
Control:
- con mu = n + 1 (m = 2n + 2 y m = 2n + 3) y 0 <= delta <= p: ningún vector es factible;
- con mu = n (m = 2n y m = 2n + 1) y n <= 9: busca un vector factible, para ver si la cota se alcanza.
n en {5, 7, 9, 11, 13}. V3 >= 1 y holgura >= 0.
"""
import time
import nucleo  # noqa: F401  (fija las rutas)
import reduccion_r as R


def vectores(n, m, p, mu):
    for delta in range(0, p + 1):
        C = p * mu + 1 - delta
        base = n * m - 4 * C
        if base < 0:
            continue
        for H in range(0, base // 2 + 1):
            for V in range(0, (base - 2 * H) // 2 + 1):
                for V3 in range(1, (base - 2 * H - 2 * V) // 3 + 1):
                    yield (n, m, H, C, V, V3), delta


def main():
    t0 = time.time()
    for n in (5, 7, 9, 11, 13):
        p = n // 2
        for mu in ((n + 1, n) if n <= 9 else (n + 1,)):
            for m in (2 * mu, 2 * mu + 1):
                total, fact, ejemplo = 0, 0, None
                for v, delta in vectores(n, m, p, mu):
                    total += 1
                    if mu == n and ejemplo is not None:
                        continue            # con mu = n basta un ejemplo
                    n_, m_, H, C, V, V3 = v
                    assert mu == n or 2 * H + 2 * C > n * (n - 1)   # la cuenta de la prueba
                    if R.factible(*v):
                        fact += 1
                        ejemplo = ejemplo or (v, delta)
                txt = ('factibles %d' % fact) if mu == n + 1 else ('ejemplo factible %s' % (ejemplo,))
                print('n', n, 'mu', mu, 'm', m, 'vectores', total, txt, '(%.0f s)' % (time.time() - t0), flush=True)
    print('tiempo %.1f s' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
