# Proceso de paquetes: decide (F) con pesos cualesquiera para un patron y un orden sigma (busqueda completa con memoria).
# Sitio s (1..k-1): capacidad a(r_{s+1}). El par (r_s, r_t), s < t, lleva un paquete de tamano a(r_t) del sitio s-1 al sitio s
# cuando dispara su lugar. (F) vale si y solo si, despues de cada disparo, cada sitio queda entre 0 y su capacidad.
# Uso: python3 paquetes.py      -> controla el patron de 7 puntos del revisor (RESULTADO.md, seccion 5)
import itertools, sys
def hay_omega(k, bloques, sigma, a):
    """a: pesos por punto. Devuelve un orden de bloques con (F), o None."""
    pos = {v: i + 1 for i, v in enumerate(sigma)}; cap = [0] + [a[sigma[s]] for s in range(1, k)]     # cap[s] = a(r_{s+1})
    efecto = []
    for b in bloques:
        d = [0] * (k + 1)
        for x, y in b:
            s, t = (pos[x], y) if pos[x] < pos[y] else (pos[y], x)
            d[s] += a[t]; d[s - 1] -= a[t]
        efecto.append(d)
    m = len(bloques); vistos = set()
    def rec(usados, e):
        if usados == (1 << m) - 1: return []
        if usados in vistos: return None
        vistos.add(usados)
        for i in range(m):
            if usados >> i & 1: continue
            e2 = [e[s] + efecto[i][s] for s in range(k + 1)]
            if all(0 <= e2[s] <= cap[s] for s in range(1, k)):
                r = rec(usados | (1 << i), e2)
                if r is not None: return [i] + r
        return None
    return rec(0, [0] * (k + 1))
if __name__ == "__main__":
    # patron de la clase 0 del revisor: dos cuadrangulos tipo Fano que comparten el punto 0 y un cuadrado latino ciclico
    B = [[(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2)], [(0, 4), (5, 6)], [(0, 5), (4, 6)], [(0, 6), (4, 5)],
         [(1, 4), (2, 5), (3, 6)], [(1, 5), (2, 6), (3, 4)], [(1, 6), (2, 4), (3, 5)]]
    for x in (1, 6, 11, 12, 13, 24):
        a = {v: 12 for v in range(7)}; a[0] = x; n = 0; primero0 = 0
        for sigma in itertools.permutations(range(7)):
            if hay_omega(7, B, sigma, a) is not None:
                n += 1; primero0 += (sigma[0] == 0)
        print("punto 0 de peso %d, los demas de peso 12: ordenes sigma con (F): %d de 5040; con el punto 0 primero: %d" % (x, n, primero0), flush=True)
