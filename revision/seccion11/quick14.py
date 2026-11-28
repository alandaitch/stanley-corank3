"""Sobrante de filas del Algoritmo G en parametros de planos proyectivos (linea 924 del informe)."""
import sys
sys.dont_write_bytecode = True
def leftover(K, k, mL):
    J = max(mL) - 1
    nu = [None] + [sum(max(0, m - j) for m in mL) for j in range(1, J + 1)]
    q = [None] + [0] * J
    chains = []; mark = False
    board = [k] * K + list(range(k - 1, 0, -1))
    for idx, v in enumerate(board):
        if not mark and all(x == 0 for x in nu[1:]):
            return len(board) - idx
        if mark:
            t1 = min(v, nu[1]); chains.append([t1]); nu[1] -= t1; q[1] += 1; mark = False
            continue
        avail = [j for j in range(1, J + 1) if nu[j] > 0 and (j == 1 or q[j] < q[j - 1])]
        if not avail:
            continue
        j = max(avail, key=lambda x: (nu[x], -x))
        if j == 1:
            mark = True
            continue
        ch = chains[q[j]]; p = ch[j - 2]
        lab = min(v, nu[j]) if (p == k and v == k) else min(v, nu[j], p - 1)
        if lab > 0:
            ch.append(lab); nu[j] -= lab; q[j] += 1
    return 0 if (not mark and all(x == 0 for x in nu[1:])) else -1
out = []
for q_ in list(range(2, 41)) + [50, 64, 81, 100, 128]:
    v = q_ * q_ + q_ + 1
    out.append((q_, leftover(q_ + 1, v - q_ - 1, [q_] * (v - 1))))
print("(q, filas sobrantes):", out)
print("minimo de sobrante/q para q >= 5:", min(l / q_ for q_, l in out if q_ >= 5), "| maximo:", max(l / q_ for q_, l in out if q_ >= 5), "| alguno sin sobrante:", [q_ for q_, l in out if l <= 0])
