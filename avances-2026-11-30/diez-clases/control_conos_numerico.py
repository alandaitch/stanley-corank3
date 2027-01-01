# Control numérico de la fase 2: ideales explícitos en pesos concretos.
# Para cada certificado toma vectores enteros de pesos del cono del orden:
# todos iguales, estrictos, con empates y muy desparejos.
# Ubica la hoja del árbol que contiene el vector y toma su tipo.
# Arma las escaleras y el multicomplejo Γ como conjunto de monomios.
# Comprueba: escaleras anidadas, cierre por divisores, pureza y cuenta por grado igual a h(M), M = N*.
# h(M) sale de los independientes de M (complementos de los generadores de N), sin Tutte ni Lemas 1 a 3.
# Las funciones h_por_definicion y escalera siguen a revision/continuacion/nueve-completo/numerico.py.
# Uso: python3 control_conos_numerico.py catalogo_10.txt certificados.jsonl [vectores_por_certificado]
import json, random, sys
from itertools import combinations

N = 10


def cargar(fn):
    out = []
    for linea in open(fn):
        t = list(map(int, linea.split()))
        if t[1] == 1 and t[2] == 2 ** N - 1:
            continue
        out.append(t[2:])
    return out


def rectas_de(largas):
    r = list(largas)
    for x, y in combinations(range(N), 2):
        if not any((H >> x & 1) and (H >> y & 1) for H in largas):
            r.append((1 << x) | (1 << y))
    return r


def h_por_definicion(rectas, a):
    n = sum(a)
    gen = [0] * (n + 1)
    for S in range(1, 1 << N):
        if bin(S).count('1') < 3 or any(S & ~H == 0 for H in rectas):
            continue
        poly = [1]
        for p in range(N):
            if S >> p & 1:
                q = [0] * (a[p] + 1)
                c = 1
                for k in range(a[p] + 1):
                    q[k] = c
                    c = c * (a[p] - k) // (k + 1)
                q[0] -= 1
                nuevo = [0] * (len(poly) + a[p])
                for i, u in enumerate(poly):
                    if u:
                        for j, v in enumerate(q):
                            nuevo[i + j] += u * v
                poly = nuevo
        for t, c in enumerate(poly):
            gen[t] += c
    r = n - 3
    f = [gen[n - i] for i in range(r + 1)]
    coef = [0] * (r + 1)
    for i in range(r + 1):
        e = r - i
        c = 1
        for k in range(e + 1):
            coef[k] += f[i] * c * (-1) ** (e - k)
            c = c * (e - k) // (k + 1)
    return [coef[r - i] for i in range(r + 1)]


def escalera(pc):
    W = sum(pc)
    pts = set()
    l = 0
    for i in range(len(pc) - 1):
        l += pc[i]
        for u in range(W - l):
            for v in range(l):
                pts.add((u, v))
    return pts


def hoja_de(arbol, d):
    nodo = arbol
    while 'tipo' not in nodo:
        val = sum(x * y for x, y in zip(nodo['h'], d))
        nodo = nodo['mayor'] if val >= 0 else nodo['menor']
    return nodo


def controlar(rectas, tipo, a):
    peso = lambda X: sum(a[p] for p in range(N) if X >> p & 1)
    n = sum(a)
    G = set()
    c = 0
    Eprev = None
    for j, clases in tipo:
        E = escalera([peso(X) for X in clases])
        if Eprev is not None and not E <= Eprev:
            return 'escaleras no anidadas'
        for (u, v) in E:
            for z in range(c, c + a[j]):
                G.add((u, v, z))
        c += a[j]
        Eprev = E
    for (u, v, z) in G:
        for w in ((u - 1, v, z), (u, v - 1, z), (u, v, z - 1)):
            if min(w) >= 0 and w not in G:
                return 'no es ideal'
    for (u, v, z) in G:
        if all(w not in G for w in ((u + 1, v, z), (u, v + 1, z), (u, v, z + 1))) and u + v + z != n - 3:
            return 'no es puro'
    cuenta = [0] * (n - 2)
    for (u, v, z) in G:
        cuenta[u + v + z] += 1
    if cuenta != h_por_definicion(rectas, a):
        return 'h distinto'
    return ''


def vectores(rng, k):
    vs = [[1] * N, [2] * N]
    while len(vs) < k:
        clase = len(vs) % 3
        if clase == 0:
            vals = sorted(rng.sample(range(1, N + 8), N), reverse=True)
        elif clase == 1:
            vals = sorted([rng.randint(1, 3) for _ in range(N)], reverse=True)
        else:
            vals = sorted([rng.randint(1, 2) for _ in range(N - 2)] + [rng.randint(5, 9), rng.randint(5, 12)], reverse=True)
        vs.append(vals)
    return vs


def main():
    esp = cargar(sys.argv[1])
    k = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    rng = random.Random(11)
    tot = fallas = 0
    for linea in open(sys.argv[2]):
        if not linea.strip():
            continue
        c = json.loads(linea)
        rectas = rectas_de(esp[c['espacio']])
        orden = c['orden']
        for vals in vectores(rng, k):
            a = [0] * N
            for i, p in enumerate(orden):
                a[p] = vals[i]
            d = [vals[i] - (vals[i + 1] if i + 1 < N else 0) for i in range(N)]
            h = hoja_de(c['arbol'], d)
            e = controlar(rectas, h['tipo'], a)
            tot += 1
            if e:
                fallas += 1
                print('FALLA espacio %d orden %s pesos %s: %s' % (c['espacio'], orden, a, e))
    print('vectores controlados %d fallas %d' % (tot, fallas))


if __name__ == '__main__':
    main()
