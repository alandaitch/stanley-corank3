# Teorema 8 de MEZCLA.md (m = 2): construcción escrita desde el texto de la §7.
# Uso:
#   python3 m2.py barrido NMAX      todo vector con (N1) y 5 <= n <= NMAX
#   python3 m2.py contar NMAX       cantidad de vectores con (N1), para comparar con la nota
import sys
from collections import Counter
from nucleo import CERO, A, W, WA, W2, revisar, conteo_ok, texto


def construccion(n, H3, H):
    """Devuelve (d, S, K, problema). problema es None si las celdas caben sin choques."""
    beta = (n - 1) // 2
    k = max(0, H3 - beta)
    b = H3 - k
    x = min(1 + H, n - 1 - 2 * b)
    G = 2 * b + x
    t = 1 + H - x
    abajo = [CERO] * n
    arriba = [CERO] * n
    puesto = [False] * n          # celdas de arriba ya asignadas
    for p in range(b):
        abajo[2 * p] = W2
        abajo[2 * p + 1] = W
    for c in range(2 * b, G):
        if c >= n:
            return None, None, None, 'G > n'
        abajo[c] = W
    for q in range(k):
        for off, r in ((0, W2), (1, W), (2, CERO)):
            c = 4 * q + off
            if c >= n or puesto[c]:
                return None, None, None, 'terna fuera de lugar'
            arriba[c] = r
            puesto[c] = True
    s = 4 * k - 1 if k >= 1 else 0
    for r in range(t):
        c = s + 2 * r
        if c >= n or puesto[c]:
            return None, None, None, 'w libre fuera de lugar'
        arriba[c] = W
        puesto[c] = True
    for c, r in ((G - 1, WA), (G, A)):
        if c >= n or puesto[c]:
            return None, None, None, 'w+a o a fuera de lugar'
        arriba[c] = r
        puesto[c] = True
    d = [[arriba[j], abajo[j]] for j in range(n)]
    S = {2 * p for p in range(b)}
    K = {c for c in range(n - 2) if abajo[c] == W and abajo[c + 1] != CERO}
    return d, S, K, None


def vectores_m2(nmax, tope_entero):
    for n in range(5, nmax + 1):
        for H3 in range(1, (2 * n - 4) // 3 + 1):
            if tope_entero and H3 > 2 * ((n - 2) // 3):
                continue
            for H in range(0, (2 * n - 4 - 3 * H3) // 2 + 1):
                yield n, H3, H


def barrido(nmax):
    for tope in (True, False):
        c = Counter()
        ejemplos = []
        for n, H3, H in vectores_m2(nmax, tope):
            d, S, K, prob = construccion(n, H3, H)
            c['vectores'] += 1
            if prob:
                c['choque: ' + prob] += 1
                if len(ejemplos) < 5:
                    ejemplos.append((n, H3, H, prob))
                continue
            err, S2, K2, P2 = revisar(d, r3p=True)
            bien = (not err and conteo_ok(d, H3, 1, H, 0) and S2 == S and K2 <= K and
                    not (S & K) and len(S) <= H3 and max(S | K | {0}) <= n - 3 and not P2)
            if bien:
                c['válida'] += 1
                c['K de la nota igual al usado'] += (K2 == K)
            else:
                c['falla'] += 1
                if len(ejemplos) < 5:
                    ejemplos.append((n, H3, H, err, sorted(S), sorted(K), sorted(K2)))
        print('5 <= n <= %d, %s: %s' % (nmax, 'H3 <= 2 floor((n-2)/3)' if tope else 'todo (N1)', dict(c)))
        for e in ejemplos:
            print('  ', e)


def contar(nmax):
    a = sum(1 for _ in vectores_m2(nmax, False))
    b = sum(1 for _ in vectores_m2(nmax, True))
    print('vectores con (N1), 5 <= n <= %d: %d; con además H3 <= 2 floor((n-2)/3): %d' % (nmax, a, b))


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'barrido':
        barrido(int(sys.argv[2]))
    elif modo == 'contar':
        contar(int(sys.argv[2]))
    elif modo == 'ver':
        n, H3, H = map(int, sys.argv[2:5])
        d, S, K, prob = construccion(n, H3, H)
        print(prob or texto(d), S, K)


def negativos(nmax):
    """Controles negativos del barrido del Teorema 8."""
    c = Counter()
    for n, H3, H in vectores_m2(nmax, True):
        d, S, K, prob = construccion(n, H3, H)
        err, S2, K2, P2 = revisar(d, r3p=False)
        c['sin (R3\'): vectores'] += 1
        c['sin (R3\'): fallan'] += bool(err)
        beta = (n - 1) // 2
        if H3 > beta:
            # todas las ternas abajo: b = H3 no cabe
            c['k = 0 forzado: vectores'] += 1
            c['k = 0 forzado: fallan'] += (2 * H3 > n - 1 + 0) or (2 * H3 - 2 > n - 3)
            # w libres desde s = 4k en vez de 4k - 1
            k = H3 - beta
            t = 1 + H - (n - 1 - 2 * beta)
            if t >= 1:
                arriba = [x[0] for x in d]
                abajo = [x[1] for x in d]
                arriba2 = [CERO] * n
                for q in range(k):
                    arriba2[4 * q], arriba2[4 * q + 1] = W2, W
                ok = True
                for r in range(t):
                    cc = 4 * k + 2 * r
                    if cc >= n:
                        ok = False
                        break
                    arriba2[cc] = W
                G = n - 1
                if ok and arriba2[G - 1] == CERO and arriba2[G] == CERO:
                    arriba2[G - 1], arriba2[G] = WA, A
                    d2 = [[arriba2[j], abajo[j]] for j in range(n)]
                    e2, _, _, _ = revisar(d2, r3p=True)
                    bad = bool(e2)
                else:
                    bad = True
                c['s = 4k: vectores'] += 1
                c['s = 4k: fallan'] += bad
    print('controles negativos, 5 <= n <= %d: %s' % (nmax, dict(c)))


if __name__ == '__main__' and sys.argv[1] == 'negativos':
    negativos(int(sys.argv[2]))
