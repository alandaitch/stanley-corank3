"""Medidas de la Fase I (rondas con al menos 2 niveles activos) de D original.
Devuelve: W' (desperdicio hasta el comienzo de la Fase II), x1' (mayor fila libre al comenzar la Fase II),
D_pares (suma alternada exacta), si la Fase I quedo dentro de la fase k, y si D termina."""
from bisect import bisect_left


def fase1(k, r, holes, nu_init):
    h_set = set(holes)
    free = sorted([k] * r + [l for l in range(1, k) if l not in h_set])
    nu = list(nu_init)
    p = len(nu) - 1
    W = 0
    todo_k = True
    t = 0
    while p >= 1:
        while p >= 1 and nu[p] == 0:
            p -= 1
        if p == 0:
            return dict(ok=True, fase2=False, W=W, todo_k=todo_k, t=t)
        if p == 1:
            x = sorted(free, reverse=True)
            N = len(x)
            Dp = sum(x[2 * j] - x[2 * j + 1] for j in range(N // 2)) + (x[-1] if N % 2 else 0)
            Se = sum(x[2 * j + 1] for j in range(N // 2))
            return dict(ok=(nu[1] <= Se), fase2=True, W=W, x1=(x[0] if x else 0), Dp=Dp, todo_k=todo_k, t=t,
                        mu=nu[1], Se=Se)
        t += 1
        if len(free) <= p:
            return dict(ok=False, fase2=False, W=W, todo_k=todo_k, t=t, razon="FILAS")
        for i in range(2, p + 1):
            if nu[i - 1] <= nu[i]:
                return dict(ok=False, fase2=False, W=W, todo_k=todo_k, t=t, razon="DESC")
        f = [free[-(i + 1)] for i in range(p + 1)]
        if f[p] < k:
            todo_k = False
        q = 0
        while q < p and nu[q + 1] >= f[q + 1]:
            q += 1
        if q >= 1:
            W += f[0] - f[1]
            for i in range(1, q + 1):
                nu[i] -= f[i]
            del free[len(free) - (q + 1):]
        for i in range(q + 1, p + 1):
            v = nu[i]
            for _ in range(2 if i == 1 else 1):
                pos = bisect_left(free, v)
                if pos >= len(free):
                    return dict(ok=False, fase2=False, W=W, todo_k=todo_k, t=t, razon="SALIDA")
                w = free[pos]
                del free[pos]
                W += w - v
            nu[i] = 0
        p = q
    return dict(ok=True, fase2=False, W=W, todo_k=todo_k, t=t)
