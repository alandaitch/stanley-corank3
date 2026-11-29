# Ataque numérico al Lema 9.2′ de PU (sostiene V1 y W(b)): perfiles al azar con (H1)-(H3); D′ propio.
import sys, random, time
from math import comb
from rev_dprima import dprima, propiedades

def hip(K, k, ms):
    J = max(ms) - 2
    R = lambda i: sum(max(m - 1 - i, 0) for m in ms)
    beta = lambda i: sum(1 for m in ms if m >= i + 2)
    H1 = J < k and K >= J + 2
    H2 = all(not (R(i) > k) or R(i) - k < beta(i) + (i + 1) * comb(beta(i), 2) for i in range(2, J + 1))
    bp = K * k + comb(k, 2) - sum(comb(m, 2) - 1 for m in ms)
    H3 = bp >= k // 2 + comb(J, 2) + J - 1
    return H1, H2, H3, bp

def main(N, seed, sesgo):
    rnd = random.Random(seed)
    st = dict(prob=0, hip=0, falla=0, bp_justo=0)
    t0 = time.time()
    for _ in range(N):
        if time.time() - t0 > 150: break
        k = rnd.randint(2, 25)
        J = rnd.randint(1, k - 1)
        K = J + 2 + (rnd.randint(0, 3) if sesgo else rnd.randint(0, 15))
        cnt = rnd.randint(1, 30)
        ms = [J + 2] + [rnd.randint(3, J + 2) for _ in range(cnt - 1)]
        if sesgo:
            # empujar b' hacia la cota: agregar masas hasta que H3 casi falle
            while True:
                H1, H2, H3, bp = hip(K, k, ms)
                m = rnd.randint(3, J + 2)
                H1b, H2b, H3b, bp2 = hip(K, k, ms + [m])
                if not (H1b and H2b and H3b): break
                ms.append(m)
        st['prob'] += 1
        H1, H2, H3, bp = hip(K, k, ms)
        if not (H1 and H2 and H3): continue
        st['hip'] += 1
        if bp - (k // 2 + comb(J, 2) + J - 1) <= 2: st['bp_justo'] += 1
        cad = dprima(K, k, ms)
        e = ['termina mal'] if cad is None else propiedades(cad, K, k, ms)
        if e:
            st['falla'] += 1
            if st['falla'] <= 5: print('FALLA 9.2′', K, k, sorted(ms, reverse=True), bp, e[:2])
    print('seed=%d sesgo=%d' % (seed, sesgo), st, '%.0fs' % (time.time() - t0))

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
