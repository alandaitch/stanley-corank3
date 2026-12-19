import random
from valuativo import *
p = 2
random.seed(1)
a = [1, 2, 2, 2]; n = 7
casos = [([[1, 0, 2], [0, 3, 3], [3, 3, 1], [0, 3, 0]], (0, -3, 0))]
# reconstruir la realizacion exacta del experimento (misma semilla y orden de llamadas)
random.seed(1)
cnt = 0
for intento in range(25):
    E = [[random.randint(0, 3) for _ in range(3)] for _ in range(4)]
    V = [[p ** E[i][k] * (2 * random.randint(0, 40) + 1) for k in range(3)] for i in range(4)]
    h, L = hvec(V, a)
    if len(L) != 6: continue
    Kt = K_por_grado(V, a, L, n)
    for w1 in range(-4, 5):
        for w2 in range(-4, 5):
            ok, ini = ideal_inicial(Kt, (w1, w2, 0), p, n)
            if ok:
                c = controles(ini, h, n)
                if c != 'ok':
                    print('FALLA', E, (w1, w2), c)
                if not defecto(estandar(ini, n), n):
                    cnt += 1
                    if cnt == 1:
                        print('V =', V, 'w =', (w1, w2, 0))
                        print('estandar por grado:', {t: sorted(estandar(ini, n)[t]) for t in range(n - 2)})
print('puros verificados:', cnt)
