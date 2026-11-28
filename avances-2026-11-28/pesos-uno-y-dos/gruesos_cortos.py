# Construcción G: m pisos gruesos al fondo, con partes 1 y 2, que pagan rectas
# secundarias de masa 3 (parte 1) y 4 (parte 2). Arriba, D' fino sobre el perfil residual.
from math import comb
from dprima import dprime_floors, bprime

def residual(n, K, sec, m):
    """Devuelve (pisos gruesos, perfil residual) o None si faltan rectas cortas."""
    l3 = sum(1 for x in sec if x == 3)
    l4 = sum(1 for x in sec if x == 4)
    thick = []
    T3 = T4 = 0
    for j in range(1, m + 1):
        W = n - 2*j
        v, u = W // 2, W % 2
        # si faltan rectas de masa 4, usar unos para rectas de masa 3
        while v > 0 and T4 + v > l4:
            v -= 1; u += 2
        if T4 + v > l4 or T3 + u > l3 or v + u < 2:
            return None
        T3 += u; T4 += v
        thick.append((2, [2]*v + [1]*u))
    rest = list(sec)
    for _ in range(T4): rest.remove(4)
    for _ in range(T3): rest.remove(3)
    return thick, (n - 2*m, K, rest), T3, T4

def hyp_numeric(n, K, sec):
    """Hipótesis del lema D' numérico: J<k, K>=J+2, vida (V) y presupuesto."""
    k = n - K
    J = max([x - 2 for x in sec], default=0)
    if J == 0:
        return k >= 1
    if not (J < k and K >= J + 2):
        return False
    R = lambda i: sum(max(x - 1 - i, 0) for x in sec)
    beta = lambda i: sum(1 for x in sec if x - 1 > i)
    for i in range(2, J + 1):
        b = beta(i)
        if R(i) > k and not (R(i) - k < b + (i + 1)*comb(b, 2)):
            return False
    return bprime(n, K, sec) >= k//2 + comb(J, 2) + J - 1

def build_G(n, K, sec, m):
    r = residual(n, K, sec, m)
    if r is None:
        return None, "sin rectas cortas", False
    thick, (n2, K2, sec2), T3, T4 = r
    if n2 - K2 == 0:
        return (thick, "ok", True) if not sec2 else (None, "resto sin pisos", False)
    hyp = hyp_numeric(n2, K2, sec2)
    fl, why = dprime_floors(n2, K2, sec2)
    if fl is None:
        return None, why, hyp
    return thick + fl, "ok", hyp
