"""Control de la Proposición 3.3 (matroide uniforme, tipo de intervalos).

(a) El tipo de intervalos de un orden pi certifica la uniforme con pesos a (Hilbert contra h propia).
(b) Para palabras al azar, los tipos de los prefijos forman pasos tropicales válidos:
    existe una firma monótona sigma con t + e_sigma(t) en T_nuevo para toda cara vieja,
    y las caras sobrantes cumplen la regla de la recta.
Dos lecturas de pi: 'aparicion' (orden de primera aparición en la palabra) y 'fijo' (pi al azar).
"""
import itertools
import random
import sys
from rev_geom import hvec


def uniforme(m):
    return m, [frozenset(p) for p in itertools.combinations(range(m), 2)]


def tipo(pi, a):
    """pi: lista de puntos presentes; a: dict de pesos."""
    T = []
    m = len(pi)
    for i in range(1, m - 1):
        for j in range(i + 1, m):
            A, B, C = pi[:i], pi[i:j], pi[j:]
            T.append((sum(a[p] for p in A) - 1, sum(a[p] for p in C) - 1, sum(a[p] for p in B) - 1))
    return T


def clausura(T):
    G = set()
    for t in T:
        G.update(itertools.product(*(range(x + 1) for x in t)))
    return G


def hilb(G):
    d = max(sum(m) for m in G)
    h = [0] * (d + 1)
    for m in G:
        h[sum(m)] += 1
    return h


def monotona(sig):
    for t, i in sig.items():
        for u, j in sig.items():
            if j != i and u[i] >= t[i] and all(u[k] <= t[k] for k in range(3) if k != i):
                return False
    return True


def regla(tn, sig):
    for t, i in sig.items():
        if tn[i] - 1 >= t[i] and all(tn[k] <= t[k] for k in range(3) if k != i):
            return False
    return True


def paso_valido(Tv, Tn):
    Tn = set(Tn)
    cand = []
    for t in Tv:
        c = [i for i in range(3) if tuple(t[k] + (k == i) for k in range(3)) in Tn]
        if not c:
            return False
        cand.append(c)
    for elec in itertools.product(*cand):
        sig = dict(zip(Tv, elec))
        imgs = {tuple(t[k] + (k == i) for k in range(3)) for t, i in sig.items()}
        if len(imgs) != len(Tv):
            continue
        if not monotona(sig):
            continue
        if all(regla(tn, sig) for tn in Tn - imgs):
            return True
    return False


def main():
    rng = random.Random(int(sys.argv[1]))
    casos = int(sys.argv[2])
    malcert = 0
    res = {'aparicion': [0, 0], 'fijo': [0, 0]}
    ej = None
    for _ in range(casos):
        m = rng.randint(4, 7)
        a = [rng.randint(1, 4) for _ in range(m)]
        g = uniforme(m)
        pi = rng.sample(range(m), m)
        T = tipo(pi, dict(enumerate(a)))
        if hilb(clausura(T)) != hvec(g, a):
            malcert += 1
        w = [p for p in range(m) for _ in range(a[p])]
        while True:
            rng.shuffle(w)
            if len(set(w[:3])) == 3:
                break
        for modo in res:
            if modo == 'aparicion':
                orden = list(dict.fromkeys(w))
            else:
                orden = pi
            ok = True
            for L in range(4, len(w) + 1):
                cv = {p: w[:L - 1].count(p) for p in set(w[:L - 1])}
                cn = {p: w[:L].count(p) for p in set(w[:L])}
                Tv = tipo([p for p in orden if p in cv], cv)
                Tn = tipo([p for p in orden if p in cn], cn)
                if not paso_valido(Tv, Tn):
                    ok = False
                    if modo == 'fijo' and ej is None:
                        ej = (orden, w, L)
                    break
            res[modo][0] += 1
            res[modo][1] += ok
    print('certificado: fallas', malcert, 'de', casos)
    print('pasos:', res, 'ejemplo de falla (fijo):', ej)


if __name__ == '__main__':
    main()
