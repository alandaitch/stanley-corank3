"""Busqueda propia: muestreo al azar y ascenso de colinas. Uso como modulo."""
import random
import time

from lib import gamma, check_cert


def hil(arr):
    n = sum(a for _, _, a in arr)
    g, _ = gamma(arr, n - 2)
    h = [0] * (n - 1)
    for e in g:
        h[sum(e)] += 1
    return h  # h[n-2] > 0 => no artiniano o grado de mas


def dist(h, target):
    if h[-1] > 0:
        return 1000
    hh = h[:-1]
    t = list(target) + [0] * (len(hh) - len(target))
    return sum(abs(x - y) for x, y in zip(hh, t))


def rand_comp(n, k):
    cuts = sorted(random.sample(range(1, n), k - 1))
    b = [0] + cuts + [n]
    return [b[i + 1] - b[i] for i in range(k)]


def rand_arr(n, G):
    k = random.randint(3, n)
    w = rand_comp(n, k)
    return [(random.randint(0, G), random.randint(0, G), w[i]) for i in range(k)]


def normalize(arr):
    d = {}
    for x, y, a in arr:
        d[(x, y)] = d.get((x, y), 0) + a
    return [(x, y, a) for (x, y), a in d.items()]


def neighbor(arr):
    arr = list(arr)
    r = random.random()
    i = random.randrange(len(arr))
    x, y, a = arr[i]
    if r < 0.45:
        dx, dy = random.choice([(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (2, 0), (0, 2), (-2, 0), (0, -2)])
        arr[i] = (x + dx, y + dy, a)
    elif r < 0.65:
        # poner el apice i sobre un rayo de otro apice j
        j = random.randrange(len(arr))
        if j != i:
            X, Y, _ = arr[j]
            t = random.randint(1, 4)
            arr[i] = random.choice([(X - t, Y, a), (X, Y - t, a), (X + t, Y + t, a)])
    elif r < 0.8 and len(arr) >= 2:
        j = random.randrange(len(arr))
        if j != i and a > 1:
            arr[i] = (x, y, a - 1)
            X, Y, b = arr[j]
            arr[j] = (X, Y, b + 1)
    elif r < 0.9 and a > 1:
        arr[i] = (x, y, a - 1)
        arr.append((x + random.randint(-3, 3), y + random.randint(-3, 3), 1))
    elif len(arr) > 3:
        j = random.randrange(len(arr))
        if j != i:
            X, Y, b = arr[j]
            arr[i] = (x, y, a + b)
            arr.pop(j)
    return normalize(arr)


def climb(target, n, seconds, seed=0, G=6):
    random.seed(seed)
    t0 = time.time()
    evals = 0
    while time.time() - t0 < seconds:
        cur = normalize(rand_arr(n, G))
        if len(cur) < 3:
            continue
        dc = dist(hil(cur), target)
        evals += 1
        stall = 0
        while stall < 300 and time.time() - t0 < seconds:
            nb = neighbor(cur)
            if len(nb) < 3:
                continue
            dn = dist(hil(nb), target)
            evals += 1
            if dn == 0:
                ok, info = check_cert(nb, target)
                if ok:
                    return nb, evals
            if dn <= dc or random.random() < 0.02:
                if dn < dc:
                    stall = 0
                else:
                    stall += 1
                cur, dc = nb, dn
            else:
                stall += 1
    return None, evals
