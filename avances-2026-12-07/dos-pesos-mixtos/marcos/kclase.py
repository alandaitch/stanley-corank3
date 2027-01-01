"""Clases K dadas por desigualdades, como máscaras 4D sobre (H3, C, H, V).
K(beta, lam): cotas (a), (b), (c), (d), (f) de R, y la cota de carga
    3H3 + 4C + 2H + 2V + lam·H3 <= nm + beta(n, m) + lam·h3max(n, m, C, V),
fuera de X (Lema 6). Con beta = 0 y lam = 0 es R \\ X."""
import numpy as np
from comun import *


def mascara_K(n, m, beta, lam=0, sinX=True):
    K = m * (m - 1) // 2
    if n < 4 or m < 2:
        z = np.zeros((1, 1, 1, 1), bool)
        return z
    H3M = (n * m + beta) // 3 + 2
    HM = (n * m + beta) // 2 + 2
    H3 = np.arange(H3M + 1, dtype=np.int32).reshape(-1, 1, 1, 1)
    C = np.arange(K + 1, dtype=np.int32).reshape(1, -1, 1, 1)
    H = np.arange(HM + 1, dtype=np.int32).reshape(1, 1, -1, 1)
    V = np.arange(K + 1, dtype=np.int32).reshape(1, 1, 1, -1)
    carga = 3 * H3 + 4 * C + 2 * H + 2 * V
    hm = h3tabla(n, m).reshape(1, K + 1, 1, K + 1)
    M = np.broadcast_to((H3 >= 1) & (C >= 1), (H3M + 1, K + 1, HM + 1, K + 1)).copy()   # (a)
    M &= (C + V) <= K                                            # (b)
    M &= (2 * C + V) <= n * (m // 2)                             # (c)
    M &= (3 * H3 + C + H) <= n * (n - 1) // 2                    # (d)
    M &= H3 <= hm                                                # (f)
    M &= carga + lam * H3 <= n * m + beta + lam * hm             # (e) relajada
    if sinX:
        X = M & (carga == n * m) & (V == 0) & (H3 > m * o_de(n))
        M &= ~X
    return M


class FabricaK:
    def __init__(self, beta_fn, lam=0):
        self.beta_fn, self.lam, self.cache = beta_fn, lam, {}

    def __call__(self, n, m):
        if (n, m) not in self.cache:
            self.cache[(n, m)] = (mascara_K(n, m, self.beta_fn(n, m), self.lam), np.zeros(4, np.int64))
        return self.cache[(n, m)]
