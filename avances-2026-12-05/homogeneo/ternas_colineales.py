# Con ternas colineales en R, una clase puede llevar varias fichas. A pesos iguales, (F) pide el entrelazado de multiconjuntos:
# para todo segmento inicial P, |T_s ∩ P| - |T_{s+1} ∩ P| en {0, 1}, con T_s el multiconjunto de lugares de las fichas de la etapa s.
# Este programa busca (sigma, omega) de forma completa: arma sigma de atras hacia adelante y guarda los omega que siguen vivos.
# Uso: python3 ternas_colineales.py Q     (R = plano afin de orden Q primo; L = recta del infinito, Q + 1 lugares)
import itertools, sys, time
def gt(a, b):
    return all(a[i] <= b[i] <= a[i + 1] for i in range(len(b)))
def buscar(k, pos, lugares, tope):
    omegas = list(itertools.permutations(lugares)); rangos = [{c: i for i, c in enumerate(om)} for om in omegas]; nodos = [0]
    def rec(suf, vivos, prev):
        if len(suf) == k: return suf, omegas[vivos[0]]
        nodos[0] += 1
        if nodos[0] > tope: return None
        for v in range(k):
            if v in suf: continue
            T = [pos[v][t] for t in suf]; nv = []; np_ = {}
            for i in vivos:
                a = sorted(rangos[i][c] for c in T)
                if not suf or gt(a, prev[i]): nv.append(i); np_[i] = a
            if nv:
                r = rec([v] + suf, nv, np_)
                if r: return r
                if nodos[0] > tope: return None
        return None
    return rec([], list(range(len(omegas))), {}), nodos[0]
def plano_afin(q):
    pts = [(x, y) for x in range(q) for y in range(q)]
    def d(p, r):
        dx = (r[0] - p[0]) % q; dy = (r[1] - p[1]) % q
        return q if dx == 0 else (dy * pow(dx, -1, q)) % q
    k = len(pts)
    return k, [[None if i == j else d(pts[i], pts[j]) for j in range(k)] for i in range(k)], list(range(q + 1))
if __name__ == "__main__":
    q = int(sys.argv[1]); tope = 5000000; t0 = time.time(); k, pos, lug = plano_afin(q)
    r, nodos = buscar(k, pos, lug, tope)
    estado = "hallado %s" % (r,) if r else ("NO EXISTE (busqueda completa)" if nodos <= tope else "cortada por tope")
    print("plano afin de orden %d, %d puntos en R, %d lugares: %s; nodos %d (%.1f s)" % (q, k, len(lug), estado, nodos, time.time() - t0))
