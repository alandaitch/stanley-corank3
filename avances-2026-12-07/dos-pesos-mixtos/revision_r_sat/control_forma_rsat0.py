"""Forma equivalente del criterio de R-sat0 con la holgura.

Uso: python3 control_forma_rsat0.py
Con C = p mu + 1 vale la identidad holgura = 2p - 2H - X. Luego el criterio
H <= p y max(0, X) <= min(V3, H + 1, p - H) equivale a
H <= p, V + V3 <= mu - 2, 3 V3 + 2 V <= m - 3 + H y holgura >= p - H.
Controla la identidad y la equivalencia en todo H, V, V3 >= 0 de un rango amplio (holgura de cualquier signo).
"""
import nucleo as N

malos = cuenta = 0
for n in range(5, 41, 2):
    for m in range(5, 41, 2):
        p, mu = n // 2, m // 2
        C = p * mu + 1
        for H in range(0, p + 6):
            for V in range(0, 2 * mu + 2):
                for V3 in range(0, mu + 3):
                    X = N.demanda_X(m, V, V3)
                    D = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
                    assert D == 2 * p - 2 * H - X
                    a = N.criterio_rsat0(n, m, H, V, V3)
                    b = H <= p and V + V3 <= mu - 2 and 3 * V3 + 2 * V <= m - 3 + H and D >= p - H
                    cuenta += 1
                    malos += (a != b)
print('casos', cuenta, 'distintos', malos)
