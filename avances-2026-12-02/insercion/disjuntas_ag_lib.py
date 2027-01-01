# Verificadores propios de (F) y (NA). Trabajo de una IA.
# Configuración: m cuádruplas disjuntas y k privados.
# Puntos: cuádrupla i = (4i, 4i+1, 4i+2, 4i+3); rectas {4i,4i+1} y {4i+2,4i+3} con posición ('A', i).
# Privados: 4m, ..., 4m+k-1.

def config(m, k):
    pts = list(range(4 * m + k))
    def pos(x, y):
        if x > y:
            x, y = y, x
        if y < 4 * m and x // 4 == y // 4:
            i = x // 4
            b = 4 * i
            if (x, y) in ((b, b + 1), (b + 2, b + 3)):
                return ('A', i)
        return (x, y)
    return pts, pos


def all_positions(pts, pos):
    s = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            s.add(pos(pts[i], pts[j]))
    return s


def check(sigma, omega, pos, a, want_na=True):
    """Chequeo numérico. Devuelve None si vale todo, o una descripción de la falla."""
    idx = {u: i for i, u in enumerate(omega)}
    assert len(idx) == len(omega)
    n = len(sigma)
    L = len(omega)
    for s in range(n - 1):
        delta = [0] * (L + 1)
        for t in range(s + 1, n):
            delta[idx[pos(sigma[s], sigma[t])]] += a[sigma[t]]
        for t in range(s + 2, n):
            delta[idx[pos(sigma[s + 1], sigma[t])]] -= a[sigma[t]]
        pref = [0] * (L + 1)  # pref[k] = D(primeras k posiciones)
        for k in range(L):
            pref[k + 1] = pref[k] + delta[k]
        lim = a[sigma[s + 1]]
        for k in range(L + 1):
            if pref[k] < 0 or pref[k] > lim:
                return ('F', s, k, pref[k], lim)
        if want_na:
            for t in range(s + 2, n):
                k = idx[pos(sigma[s], sigma[t])]
                if pref[k] + a[sigma[t]] > lim:
                    return ('NA', s, t, pref[k], a[sigma[t]], lim)
    return None


def check_sym(sigma, omega, pos, want_na=True):
    """Chequeo simbólico en la cámara a(r_2) >= ... >= a(r_n) >= 0, a(r_1) libre."""
    idx = {u: i for i, u in enumerate(omega)}
    n = len(sigma)
    L = len(omega)

    def ok(c):
        if c[0] != 0:
            return False
        acc = 0
        for x in c[1:]:
            acc += x
            if acc < 0:
                return False
        return True

    for s in range(n - 1):
        delta = [[0] * n for _ in range(L)]
        for t in range(s + 1, n):
            delta[idx[pos(sigma[s], sigma[t])]][t] += 1
        for t in range(s + 2, n):
            delta[idx[pos(sigma[s + 1], sigma[t])]][t] -= 1
        pref = [[0] * n]
        for k in range(L):
            pref.append([pref[-1][i] + delta[k][i] for i in range(n)])
        for k in range(L + 1):
            c = pref[k]
            if not ok(c):
                return ('F>=0', s, k)
            c2 = [-x for x in c]
            c2[s + 1] += 1
            if not ok(c2):
                return ('F<=', s, k)
        if want_na:
            for t in range(s + 2, n):
                k = idx[pos(sigma[s], sigma[t])]
                c2 = [-x for x in pref[k]]
                c2[s + 1] += 1
                c2[t] -= 1
                if not ok(c2):
                    return ('NA', s, t)
    return None


def ins(sigma, omega, pos, e, j):
    """Lema INS: inserta e después de sigma[j-1] (j >= 1, 1-indexado como en RESULTADO.md).
    Supone que las posiciones f_x = pos(e, x) son nuevas."""
    n = len(sigma)
    B = [pos(e, sigma[i]) for i in range(j)]
    before = {}
    if j < n:
        rj = sigma[j - 1]
        for t in range(j, n):
            before[pos(rj, sigma[t])] = pos(e, sigma[t])
    new = list(B)
    for u in omega:
        if u in before:
            new.append(before[u])
        new.append(u)
    return sigma[:j] + [e] + sigma[j:], new
