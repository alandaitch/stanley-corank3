"""Proposición O: cuentas de los umbrales, con las cotas del Lema C (no los máximos exactos).
1. Recalcula cada umbral de la prueba y lo compara con la fórmula de CONO.md, §3.5.
2. Para cada m y cada celda (s, V) de T1 o T2, controla que toda condición necesaria de carga falle.
3. Variante sin tope de ancho: cota L2_k <= km + 2k - 2 (k >= 2), L2_1 <= 2, L1_1 <= m + 1, L1_2 <= 2m + 2.
Uso: python3 umbrales_rev.py MMAX"""
import sys

R4 = {1: 0, 2: 2, 3: 3, 4: 4}


def cotaL2(k, m):
    return (m - 2) * R4[k] + 4 * k - 2 if k <= 4 else k * m + 2 * k - 2


def cotaL1(k, m):
    return {1: m + 1, 2: 2 * m + 2}.get(k, 10 ** 9)     # sin cota probada para k >= 3


def pasa(n, m, s, V, KMAX):
    """Lista de movimientos cuya condición necesaria de carga se cumple."""
    out = []
    if m - 1 >= 2 and s >= n:
        out.append(1)
    for h in range(2, m - 1):
        if any(s + 2 * t >= n * h for t in range(0, min(V, n * (h // 2)) + 1)):
            out.append(2)
    for k in range(1, KMAX + 1):
        tope = min(cotaL1(k, m), cotaL2(k, m) + 2 * V)
        if n - k >= 2 * m + 1 and k * m - s <= tope:
            out.append(3)
        if m - 1 >= 2 and n - k >= 2 * (m - 1) + 1 and (n - k) + k * m - s <= tope:
            out.append(4)
        for h in range(2, m - 1):
            if n - k >= 2 * (m - h) + 1 and h * (n - k) + k * m - s <= cotaL2(k, m) + 2 * V:
                out.append(5)
    return out


MMAX = int(sys.argv[1])
malos = 0
for m in range(3, MMAX + 1):
    # --- 1. umbrales en 2V + s (o en s) recalculados
    n = 2 * m + 1
    u4 = [(n - k) + k * m - cotaL1(k, m) for k in (1, 2)]                      # en s
    u5 = [2 * (n - k) + k * m - cotaL2(k, m) for k in (1, 2, 3, 4)]            # en 2V + s, h = 2
    okA = u4 == [2 * m - 1, 2 * m - 3] and u5 == [5 * m - 2, 4 * m - 4, 4 * m - 8, 4 * m - 12]
    n = 2 * m + 2
    u3 = m - cotaL2(1, m)
    v4 = [(n - k) + k * m - cotaL2(k, m) for k in (1, 2, 3)]
    v5 = [2 * (n - k) + k * m - cotaL2(k, m) for k in (1, 2, 3, 4)]
    okB = u3 == m - 2 and v4 == [3 * m - 1, 2 * m - 2, 2 * m - 5] and min(v5) == 4 * m - 10 and min(v4 + v5 + [u3]) == m - 2
    # --- 2. T1 y T2 celda por celda, ancho <= 4
    okT = True
    n = 2 * m + 1
    for s in range(0, 2 * m - 3):
        for V in range(0, (4 * m - 13 - s) // 2 + 1):
            if pasa(n, m, s, V, 4):
                okT = False
    # justeza: la primera celda fuera de T1 pasa alguna condición
    j1 = bool(pasa(n, m, 2 * m - 3, 0, 4)) if m >= 4 else None
    j2 = bool(pasa(n, m, 0, (4 * m - 12 + 1) // 2, 4)) if m >= 4 else None
    n = 2 * m + 2
    for s in range(0, m - 2):
        for V in range(0, (m - 3 - s) // 2 + 1):
            if pasa(n, m, s, V, 4):
                okT = False
    j3 = bool(pasa(n, m, m - 2, 0, 4))
    # --- 3. sin tope de ancho: mayor u con "s <= 2m - 4 y 2V + s <= u" libre de movimientos
    def libre(n, u, smax):
        return all(not pasa(n, m, s, V, 2 * m + 3) for s in range(0, smax + 1) for V in range(0, max(-1, (u - s) // 2) + 1))
    u1 = max((u for u in range(-1, 4 * m) if libre(2 * m + 1, u, min(u, 2 * m - 4))), default=None)
    u2 = max((u for u in range(-1, 4 * m) if libre(2 * m + 2, u, u)), default=None)
    ok = okA and okB and okT
    malos += not ok
    if m <= 12 or m % 10 == 0 or not ok:
        print(f'm={m}: umbrales n=2m+1 {u4} {u5} ok={okA}; n=2m+2 {u3} {v4} {v5} ok={okB}; T1 y T2 sin movimiento: {okT}; '
              f'bordes pasan: {j1} {j2} {j3}; sin tope de ancho: 2V+s <= {u1} (4m-13={4 * m - 13}, m-1={m - 1}) y {u2} (m-3={m - 3})', flush=True)
print('valores de m con desacuerdo:', malos)
