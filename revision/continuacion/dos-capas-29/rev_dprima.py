# D′ (variante comprimida de INF, sección 2), implementación propia del revisor.
import bisect

def dprima(K, k, masas):
    """masas: lista de 'masas' m (=|L| en INF). R_i = sum (m-1-i)^+, J = max m - 2.
    Devuelve lista de cadenas (listas de etiquetas por nivel) o None si falla."""
    masas = [m for m in masas if m >= 3]
    if not masas: return []
    J = max(masas) - 2
    nu = [0] + [sum(max(m - 1 - i, 0) for m in masas) for i in range(1, J + 1)]
    filas = sorted([k] * K + list(range(1, k)), reverse=True)
    p = J
    cadenas = []
    while True:
        if all(nu[i] == 0 for i in range(1, p + 1)): break
        if p >= len(filas): return None
        fp = filas[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q + 1 <= p and nu[q + 1] >= u[q + 1]: q += 1
        cad = []
        if q > 0:
            for i in range(1, q + 1):
                nu[i] -= u[i]; cad.append(u[i])
            del filas[:q + 1]
        for i in range(q + 1, p + 1):
            if nu[i] > 0:
                lab = nu[i]
                need = 2 if i == 1 else 1
                for _ in range(need):
                    # menor fila libre >= lab
                    asc = sorted(filas)
                    j = bisect.bisect_left(asc, lab)
                    if j >= len(asc): return None
                    filas.remove(asc[j])
                cad.append(lab); nu[i] = 0
        if cad: cadenas.append(cad)
        p = q
        if p == 0: break
    if any(nu[1:]): return None
    return cadenas

def propiedades(cadenas, K, k, masas):
    """Controla las tres propiedades de la Proposición 4 de INF y el encaje en filas."""
    masas = [m for m in masas if m >= 3]
    J = max(masas) - 2 if masas else 0
    err = []
    for c in cadenas:
        for a, b in zip(c, c[1:]):
            if not (a > b or a == b == k): err.append('no decrece %s' % c)
        if any(l < 1 or l > k for l in c): err.append('etiqueta fuera %s' % c)
    for i in range(1, J + 1):
        R = sum(max(m - 1 - i, 0) for m in masas)
        s = sum(c[i - 1] for c in cadenas if len(c) >= i)
        if s != R: err.append('nivel %d suma %d != %d' % (i, s, R))
    for j in range(1, k + 1):
        tot = sum(1 + sum(1 for l in c if l >= j) for c in cadenas if c[0] >= j)
        if tot > K + k - j: err.append('no cabe piso %d' % j)
    return err
