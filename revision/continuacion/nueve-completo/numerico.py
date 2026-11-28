# Control numérico de las muestras exportadas por el verificador.
# Para cada muestra (espacio, orden, tipo) prueba vectores de pesos del cono del orden.
# Pesos: todos iguales (borde), con empates (borde), estrictos (interior) y muy desparejos.
# Para cada vector:
#   - arma las escaleras E_s y comprueba E_(s+1) ⊆ E_s como conjuntos;
#   - arma el multicomplejo Γ como conjunto de monomios;
#   - comprueba cierre por divisores y pureza (maximales de grado n-3);
#   - compara la cuenta por grado con h de M = N*, calculado desde los independientes de M.
# Uso: python3 numerico.py muestras*.txt
import random, sys
from itertools import combinations

def es_recta_total(S, rectas):
    return any(S & ~H == 0 for H in rectas)

def h_por_definicion(m, rectas, a):
    # rectas: todas las rectas (máscaras); a: pesos por punto.
    n = sum(a)
    # número de conjuntos generadores de N por tamaño
    gen = [0] * (n + 1)
    for S in range(1, 1 << m):
        if bin(S).count('1') < 3 or es_recta_total(S, rectas):
            continue
        poly = [1]
        for p in range(m):
            if S >> p & 1:
                q = [0] * (a[p] + 1)
                c = 1
                for k in range(a[p] + 1):
                    q[k] = c
                    c = c * (a[p] - k) // (k + 1)
                q[0] -= 1  # (1+x)^a - 1
                np_ = [0] * (len(poly) + a[p])
                for i, u in enumerate(poly):
                    if u:
                        for j, v in enumerate(q):
                            np_[i + j] += u * v
                poly = np_
        for t, c in enumerate(poly):
            gen[t] += c
    r = n - 3
    # independientes de M de tamaño i = generadores de N de tamaño n - i
    f = [gen[n - i] for i in range(r + 1)]
    # sum_i f_i (t-1)^(r-i) = sum_i h_i t^(r-i)
    coef = [0] * (r + 1)  # coef[k] = coeficiente de t^k
    for i in range(r + 1):
        e = r - i
        c = 1
        for k in range(e + 1):  # (t-1)^e = sum C(e,k) t^k (-1)^(e-k)
            coef[k] += f[i] * c * (-1) ** (e - k)
            c = c * (e - k) // (k + 1)
    h = [coef[r - i] for i in range(r + 1)]
    return h

def escalera(pesos_clases):
    W = sum(pesos_clases)
    pts = set()
    l = 0
    for i in range(len(pesos_clases) - 1):
        l += pesos_clases[i]
        for u in range(W - l):
            for v in range(l):
                pts.add((u, v))
    return pts

def control(m, largas, orden, tipo, a):
    rectas = list(largas)
    for x in range(m):
        for y in range(x + 1, m):
            if not any((H >> x & 1) and (H >> y & 1) for H in largas):
                rectas.append((1 << x) | (1 << y))
    peso = lambda X: sum(a[p] for p in range(m) if X >> p & 1)
    n = sum(a)
    Gamma = set()
    c = 0
    Eprev = None
    for (j, clases) in tipo:
        E = escalera([peso(X) for X in clases])
        if Eprev is not None and not E <= Eprev:
            return 'escaleras no anidadas'
        for (u, v) in E:
            for z in range(c, c + a[j]):
                Gamma.add((u, v, z))
        c += a[j]
        Eprev = E
    # cierre por divisores
    for (u, v, z) in Gamma:
        for w in ((u - 1, v, z), (u, v - 1, z), (u, v, z - 1)):
            if min(w) >= 0 and w not in Gamma:
                return 'no es ideal'
    # pureza
    for (u, v, z) in Gamma:
        maximal = all(w not in Gamma for w in ((u + 1, v, z), (u, v + 1, z), (u, v, z + 1)))
        if maximal and u + v + z != n - 3:
            return 'no es puro'
    cuenta = [0] * (n - 2)
    for (u, v, z) in Gamma:
        cuenta[u + v + z] += 1
    h = h_por_definicion(m, rectas, a)
    if cuenta != h:
        return 'h distinto %s %s' % (cuenta, h)
    return ''

def pesos_para(orden, m, rng):
    # orden[i] = punto de rango i; los pesos no crecen a lo largo del orden.
    vecs = []
    vecs.append(('iguales', [1] * m))
    vecs.append(('iguales2', [2] * m))
    for clase in ('estricto', 'empates', 'desparejo'):
        for _ in range(2):
            if clase == 'estricto':
                vals = sorted(rng.sample(range(1, m + 6), m), reverse=True)
            elif clase == 'empates':
                vals = sorted([rng.randint(1, 3) for _ in range(m)], reverse=True)
            else:
                vals = sorted([rng.randint(1, 2) for _ in range(m - 1)] + [rng.randint(6, 12)], reverse=True)
            vecs.append((clase, vals))
    out = []
    for nombre, vals in vecs:
        a = [0] * m
        for i, p in enumerate(orden):
            a[p] = vals[i]
        out.append((nombre, a))
    return out

def main():
    rng = random.Random(7)
    total = 0
    fallas = 0
    por_clase = {}
    for fn in sys.argv[1:]:
        for linea in open(fn):
            partes = linea.split('|')
            m, idx = map(int, partes[0].split())
            largas = [int(x) for x in partes[1].split()]
            orden = [int(x) for x in partes[2].split()[1:]]
            tipo = []
            for tok in partes[3].split()[1:]:
                j, cl = tok.split(':')
                tipo.append((int(j), [int(x) for x in cl.split(',')]))
            for nombre, a in pesos_para(orden, m, rng):
                e = control(m, largas, orden, tipo, a)
                total += 1
                por_clase[nombre] = por_clase.get(nombre, 0) + 1
                if e:
                    fallas += 1
                    print('FALLA', m, idx, orden, a, e)
    print('vectores controlados', total, 'fallas', fallas, 'por clase', por_clase)

main()
