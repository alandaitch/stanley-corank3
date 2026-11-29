# Control de los pasos de la prueba de la Proposición 3 (cota del desperdicio), corrida por corrida.
#  (c1) Las rondas regulares con u_1 < x son a lo sumo floor(x/2).
#  (c2) En una ronda regular, f_i - u_i <= cantidad de reservas de largo estrictamente entre f_p y f_i.
#  (c3) En una salida con etiqueta v y fila w, todo largo de [v, w) es una reserva anterior.
#  (c4) Cada reserva h_l recibe a lo sumo max(J, z) - l cargos posibles. Si existe t_0, a lo sumo J - l.
#  (c5) W = suma de (u_0 - u_1) + suma de (f_i - u_i) + suma de (w - v).
# Un cargo posible a h es un par (h, f): f fila regular posterior con f_p < h < f, o fila de salida posterior con v <= h < w.
# Modos: catalogo M | azar N semilla | sinhip N semilla. Variante de D' por la variable de entorno VARIANTE.
import sys, random, bisect
from math import comb
from collections import Counter
from base import catalogo, azar, datos, VARIANTE

st = Counter()

def corrida(n, K, sec):
    k = n - K
    ms = [m - 1 for m in sec if m >= 3]
    if not ms:
        return
    J = max(ms) - 1
    if J > min(K - 2, k - 1):
        return
    need = [0] + [sum(max(0, m - i) for m in ms) for i in range(1, J + 1)]
    free = sorted([k]*K + list(range(1, k)))
    reservas = []            # (largo, ronda de creación, índice de creación)
    cargos = []              # cargos posibles por reserva
    t0 = []                  # primera ronda posterior con A_t <= p_t, o None
    W_u = W_reg = W_sal = 0
    regulares_bajas = 0
    p = J
    ronda = 0
    while p >= 1:
        if all(need[i] == 0 for i in range(1, p + 1)):
            break
        if VARIANTE == "recorte":
            while need[p] == 0:
                p -= 1
        if len(free) < p + 1:
            st["D' no termina"] += 1
            return
        ronda += 1
        f = free[::-1]
        fp = f[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        # t_0 de cada reserva: primera ronda posterior a su creación con A_t <= p_t
        for idx, (h, rc, _) in enumerate(reservas):
            if t0[idx] is None and ronda > rc:
                A = sum(1 for r in free if r > h)
                if A <= p:
                    t0[idx] = ronda
        q = 0
        while q < p and need[q + 1] >= u[q + 1]:
            q += 1
        if q > 0:
            if u[1] < k:
                regulares_bajas += 1
            W_u += u[0] - u[1]
            cortas = set(h for (h, rc, _) in reservas if h < k)
            libres_cortas = set(r for r in free if r < k)
            for i in range(0, q + 1):
                W_reg += f[i] - u[i]
                entre = [h for h in range(fp + 1, min(f[i], k)) if h not in libres_cortas]
                if any(h not in cortas for h in entre):
                    st["FALLA: largo no libre que no es reserva (c2)"] += 1
                if f[i] - u[i] > len(entre):
                    st["FALLA c2"] += 1
                for idx, (h, rc, _) in enumerate(reservas):
                    if fp < h < f[i] and h < k:
                        cargos[idx] += 1
                        if t0[idx] is None or t0[idx] > ronda:
                            st["FALLA: cargo regular antes de t_0"] += 1
            for i in range(1, q + 1):
                need[i] -= u[i]
            del free[len(free) - (q + 1):]
        for i in range(q + 1, p + 1):
            if need[i] > 0:
                v = need[i]
                need[i] = 0
                for _ in range(2 if i == 1 else 1):
                    j = bisect.bisect_left(free, v)
                    if j == len(free):
                        st["D' no termina"] += 1
                        return
                    w = free[j]
                    W_sal += w - v
                    cortas = set(h for (h, rc, _) in reservas if h < k)
                    if any(h not in cortas for h in range(v, min(w, k))):
                        st["FALLA c3"] += 1
                    for idx, (h, rc, _) in enumerate(reservas):
                        if v <= h < w and h < k:
                            cargos[idx] += 1
                    free.pop(j)
                    reservas.append((w, ronda, len(reservas) + 1))
                    cargos.append(0)
                    t0.append(None)
        p = q
    if any(need[1:]):
        st["D' no termina"] += 1
        return
    st["corridas"] += 1
    z = len(reservas)
    if z > J + 1:
        st["FALLA: z > J + 1"] += 1
    if regulares_bajas > k//2:
        st["FALLA c1"] += 1
    for idx in range(z):
        l = idx + 1
        tope = (J - l) if t0[idx] is not None else (z - l)
        if cargos[idx] > tope:
            st["FALLA c4"] += 1
    area = k*K + comb(k, 2)
    b = len(ms) + area - sum(comb(m + 1, 2) for m in ms)
    W = b - sum(free)
    if W != W_u + W_reg + W_sal:
        st["FALLA c5"] += 1
    if W_reg + W_sal > sum(cargos):
        st["FALLA: desperdicio mayor que los cargos posibles"] += 1
    if W > k//2 + comb(J + 1, 2):
        st["FALLA cota final"] += 1

modo = sys.argv[1]
if modo == "catalogo":
    for m, L in catalogo(4, int(sys.argv[2])):
        big = max(len(y) for y in L)
        for L0 in L:
            if len(L0) == big:
                K, x, sec, b, bext = datos(m, L, L0)
                corrida(m, K, sec)
elif modo == "azar":
    rng = random.Random(int(sys.argv[3]))
    for it in range(int(sys.argv[2])):
        q, sub, r = azar(rng, qs=(3, 5, 7, 11), nmin=6, nmax=45)
        if r is None:
            continue
        m, L = r
        big = max(len(y) for y in L)
        L0 = rng.choice([y for y in L if len(y) == big])
        K, x, sec, b, bext = datos(m, L, L0)
        corrida(m, K, sec)
else:
    rng = random.Random(int(sys.argv[3]))
    for it in range(int(sys.argv[2])):
        K = rng.randint(3, 30)
        k = rng.randint(2, 40)
        left = k*K + comb(k, 2)
        big = []
        tope = min(K, k + 1)
        estilo = rng.random()
        while True:
            if estilo < 0.3:
                m = rng.randint(3, max(3, tope))
            elif estilo < 0.6:
                m = rng.choice([3, 3, 4, 4, 5, tope])
            else:
                m = max(3, min(tope, int(rng.expovariate(0.5)) + 3))
            if comb(m, 2) > left or rng.random() < 0.02:
                break
            big.append(m)
            left -= comb(m, 2)
        if big:
            corrida(K + k, K, big)
for kk in sorted(st):
    print(kk, st[kk])
