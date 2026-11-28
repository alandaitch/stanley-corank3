# Variante comprimida D' (informe, secciones 2-4) sobre un perfil numérico.
# Entrada: K, k y las masas secundarias (las de masa < 3 no influyen).
# Salida: pisos (espesor 1, composición) o None con el motivo.
import bisect

def profile(G):
    """Perfil numérico de una geometría ponderada: recta principal de masa máxima."""
    ws = sorted((G.wl(L) for L in G.lines), reverse=True)
    K = ws[0]
    n = G.n
    sec = [m for m in ws[1:] if m >= 3]
    return n, K, sec

def bprime(n, K, sec):
    k = n - K
    from math import comb
    return K*k + comb(k, 2) - sum(comb(m, 2) - 1 for m in sec)

def dprime_chains(n, K, sec):
    k = n - K
    J = max([m - 2 for m in sec], default=0)
    if J == 0:
        return [], "ok"
    if J >= k:
        return None, "J>=k"
    R = [0]*(J+2)
    for i in range(1, J+1):
        R[i] = sum(max(m - 1 - i, 0) for m in sec)
    free = sorted([k]*K + list(range(1, k)))  # ascendente
    need = R[:]
    p = J
    chains = []
    while True:
        while p > 0 and need[p] == 0:
            p -= 1
        if p == 0:
            if any(need[1:]):
                return None, "necesidad suelta"
            return chains, "ok"
        if len(free) < p + 1:
            return None, "sin f_p"
        f = free[::-1]  # descendente
        fp = f[p]
        u = [min(k, fp + p - i) for i in range(p+1)]
        q = 0
        while q < p and need[q+1] >= u[q+1]:
            q += 1
        chain = []
        if q > 0:
            for i in range(1, q+1):
                need[i] -= u[i]
                chain.append(u[i])
            # retirar f_0..f_q
            for r in f[:q+1]:
                free.remove(r)
        for i in range(q+1, p+1):
            if need[i] > 0:
                lab = need[i]
                need[i] = 0
                chain.append(lab)
                for _ in range(2 if i == 1 else 1):
                    j = bisect.bisect_left(free, lab)
                    if j == len(free):
                        return None, "salida sin fila"
                    free.pop(j)
        if chain:
            chains.append(chain)
        p = q

def chains_to_floors(n, K, chains):
    """Sección 4: composiciones anidadas con espesor uno."""
    k = n - K
    floors = []
    # piso 1: ladrillos en orden de cadenas, luego unidades
    def bsize(ch, s):
        return 1 + sum(1 for l in ch if l >= s)
    alive = [i for i, ch in enumerate(chains) if ch[0] >= 1]
    comp = [('b', i, bsize(chains[i], 1)) for i in alive]
    W = n - 1
    units = W - sum(c[2] for c in comp)
    if units < 0:
        return None
    comp += [('u', None, 1)]*units
    floors.append(comp)
    for s in range(1, k):
        # paso de s a s+1
        newcomp = []
        losers = [idx for idx, c in enumerate(comp) if c[0] == 'b' and chains[c[1]].count(s) > 0]
        for ch in chains:
            # etiquetas repetidas sólo en k
            pass
        if losers:
            last = losers[-1]
            for idx, c in enumerate(comp):
                if c[0] == 'b' and idx in losers:
                    ns = c[2] - 1
                    if ns == 1:
                        newcomp.append(('u', None, 1))
                    else:
                        newcomp.append(('b', c[1], ns))
                    if idx != last:
                        newcomp.append(('u', None, 1))
                else:
                    newcomp.append(c)
        else:
            # quitar una unidad suelta (la última)
            j = max(idx for idx, c in enumerate(comp) if c[0] == 'u')
            newcomp = comp[:j] + comp[j+1:]
        comp = newcomp
        floors.append(comp)
    out = []
    for c in floors:
        sizes = [x[2] for x in c]
        out.append((1, sizes))
    return out

def dprime_floors(n, K, sec):
    ch, why = dprime_chains(n, K, sec)
    if ch is None:
        return None, why
    fl = chains_to_floors(n, K, ch)
    if fl is None:
        return None, "capacidad"
    for s, (a, comp) in enumerate(fl, start=1):
        if sum(comp) != n - s or len(comp) < 2:
            return None, "piso mal formado"
    return fl, "ok"
