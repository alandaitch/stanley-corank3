"""Búsqueda adversaria para la prueba de a=3 (UNA_CLASE_TRIPLE.md).

D'' depende sólo de (K, k, R_1..R_J). El balance b'=e queda determinado:
    e = K k + C(k,2) - R_1 - sum_i R_i.
Generamos perfiles abstractos que cumplen EXACTAMENTE las desigualdades que la
prueba escrita usa (y ninguna otra):
  J<k, K>=J+2, e >= floor(k/2)+C(J,2), R_1-R_2=delta>=3, R_2=k+S,
  beta_j (j>=2) no creciente y >=1, cotas de incidencia de los niveles i>=3,
  R_j<k para j>=delta+2, y las cotas de S según la principal contenga o no a p.
Si D'' falla en uno de ellos, la deducción escrita tiene un hueco.
Uso: python3 adversario_triple.py SEMILLA ENSAYOS
"""
import sys, random
from math import comb
from collections import Counter
from nucleo import dprime, Falla

def sample(rng):
    k = rng.randint(6, 70)
    J = rng.randint(2, k-1)
    K = rng.randint(J+2, J+2+rng.choice([0, 1, 3, 10, 40]))
    caso = rng.choice(['p_en_L0', 'p_fuera'])
    delta = rng.randint(3, 12)
    # beta_j, j=2..J, no creciente >=1
    b = []
    top = rng.randint(1, 30)
    for j in range(2, J+1):
        top = rng.randint(1, top) if rng.random() < 0.3 else top
        b.append(top)
    R = [0]*(J+1)  # R[i], i=1..J
    acc = 0
    for j in range(J, 1, -1):
        acc += b[j-2]; R[j] = acc
    if J >= 2:
        S = R[2]-k
        if S < 0:
            return None
    else:
        return None
    R[1] = R[2]+delta
    # cotas de incidencia i>=3
    for i in range(3, J+1):
        z = R[i-1]-R[i]
        lim = comb(z, 2)-(i-2)*z if caso == 'p_en_L0' else comb(z, 2)-i*z+2*(z-1)
        if R[i]-k > lim:
            return None
    for j in range(delta+2, J+1):
        if R[j] >= k:
            return None
    if caso == 'p_en_L0':
        if S > k+comb(delta, 2)-2*delta:
            return None
    else:
        if S > K+k-2*delta-4+comb(delta-1, 2) or S > delta*(K-3):
            return None
    e = K*k+comb(k, 2)-R[1]-sum(R[1:])
    if e < k//2+comb(J, 2):
        return None
    return K, k, R[1:], caso, delta, S, e

def main():
    seed = int(sys.argv[1]); n = int(sys.argv[2])
    rng = random.Random(seed); st = Counter(); malos = []
    for _ in range(n):
        s = sample(rng)
        if s is None:
            st['descartado'] += 1; continue
        K, k, R, caso, delta, S, e = s
        st['perfiles'] += 1
        if S > delta+3*comb(delta, 2):
            st['vida usual excedida'] += 1
        try:
            dprime(K, k, R, poda=True)
            st['D2 ok'] += 1
        except Falla as ex:
            st['D2 FALLA ' + str(ex).split(' en ronda')[0]] += 1
            if len(malos) < 10:
                malos.append((K, k, R, caso, delta, S, e, str(ex)))
    print(dict(st))
    for m in malos:
        print(m)

if __name__ == '__main__':
    main()
