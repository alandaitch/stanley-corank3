# Revision de regla_INFORME.md: afirmacion PREV (5.4). Programa propio.
# PREV dice: en los casos de G1, G2, D (INS) y RH7 (HOM) existe (sigma, omega) con (F), para todo peso de L.
# Control: busqueda en profundidad de omega con (F) por su definicion (sin los programas de INS ni de HOM).
# Uso: python3 revision_regla_prev.py SEMILLA
import itertools
import random
import sys
from revision_regla_lib import nueva, fichas, cond_F, lema4

SEM = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = random.Random(SEM)


def resolver_F(inst, tope=300000):
    """Busca omega (solo lugares con pares) con (F). Devuelve (orden|None, 'ok'|'no'|'tope')."""
    k, a, P = inst['k'], inst['a'], inst['P']
    c = [[0] * (k - 1) for _ in range(P)]
    for s in range(1, k):
        f1 = fichas(inst, s)
        f2 = fichas(inst, s + 1) if s + 1 < k else {}
        for u in range(P):
            c[u][s - 1] = f1.get(u, 0) - f2.get(u, 0)
    A = [a[s + 1] for s in range(1, k)]
    full = (1 << P) - 1
    muerto = set()
    cuenta = [0]
    orden = []

    def dfs(mask, D):
        if mask == full:
            return True
        if mask in muerto:
            return False
        cuenta[0] += 1
        if cuenta[0] > tope:
            raise TimeoutError
        for u in range(P):
            if mask >> u & 1:
                continue
            cu = c[u]
            nD = [D[i] + cu[i] for i in range(k - 1)]
            if all(0 <= nD[i] <= A[i] for i in range(k - 1)):
                orden.append(u)
                if dfs(mask | (1 << u), nD):
                    return True
                orden.pop()
        muerto.add(mask)
        return False

    try:
        r = dfs(0, [0] * (k - 1))
    except TimeoutError:
        return None, 'tope'
    return (list(orden), 'ok') if r else (None, 'no')


def pesos(k, rng, iguales=False):
    if iguales:
        return [rng.randint(1, 30)] * k
    reg = rng.choice(['chicos', 'medios', 'anchos', 'casi'])
    if reg == 'chicos':
        return [rng.randint(1, 3) for _ in range(k)]
    if reg == 'medios':
        return [rng.randint(1, 12) for _ in range(k)]
    if reg == 'anchos':
        return [rng.randint(1, 60) for _ in range(k)]
    b = rng.randint(10, 40)
    return [b + rng.randint(0, 3) for _ in range(k)]


def instancia_pos(k, aw, grupos_lab, host, r1):
    """sigma = (r1, resto por peso decreciente); etiquetas 1..k."""
    resto = sorted([i for i in range(1, k + 1) if i != r1], key=lambda i: (-aw[i - 1], i))
    sig = [r1] + resto
    pos = {lab: p + 1 for p, lab in enumerate(sig)}
    grupos = [[tuple(sorted((pos[i], pos[j]))) for (i, j) in g] for g in grupos_lab]
    return nueva(k, [aw[l - 1] for l in sig], grupos, [1 if h else 0 for h in host], [1, 1])


def instancia_sig(k, aw, grupos_lab, host, sig):
    pos = {lab: p + 1 for p, lab in enumerate(sig)}
    grupos = [[tuple(sorted((pos[i], pos[j]))) for (i, j) in g] for g in grupos_lab]
    return nueva(k, [aw[l - 1] for l in sig], grupos, [1 if h else 0 for h in host], [1, 1])


def patron_fusiones(k, m, disjuntas=False):
    """m fusiones de dos rectas; el resto, lugares propios. disjuntas: cuadruplas disjuntas (Teorema D)."""
    pares = [(s, t) for s in range(1, k + 1) for t in range(s + 1, k + 1)]
    usados = set()
    grupos = []
    puntos_fus = set()
    intentos = 0
    while len(grupos) < m and intentos < 200:
        intentos += 1
        q = rng.sample(range(1, k + 1), 4)
        if disjuntas and puntos_fus & set(q):
            continue
        e = tuple(sorted(q[:2]))
        f = tuple(sorted(q[2:]))
        if e in usados or f in usados:
            continue
        usados |= {e, f}
        puntos_fus |= set(q)
        grupos.append([e, f])
    if len(grupos) < m:
        return None
    host = [True] * len(grupos)
    for p in pares:
        if p not in usados:
            grupos.append([p])
            host.append(rng.random() < 0.6)
    return grupos, host


def patron_emparejamientos(k):
    pares = [(s, t) for s in range(1, k + 1) for t in range(s + 1, k + 1)]
    rng.shuffle(pares)
    grupos = []
    pf = rng.choice([0.1, 0.3, 0.5, 0.8, 1.0])
    for p in pares:
        if grupos and rng.random() < pf:
            cand = [g for g in grupos if all(p[0] not in q and p[1] not in q for q in g)]
            if cand:
                rng.choice(cand).append(p)
                continue
        grupos.append([p])
    host = [len(g) > 1 or rng.random() < 0.6 for g in grupos]
    return grupos, host


def correr(titulo, N, gen, kmin, kmax, iguales=False, todos_r1=False, tope=300000):
    ok = no = top = 0
    r1_falla_alguno = 0
    ejemplos = []
    hecho = 0
    while hecho < N:
        k = rng.randint(kmin, kmax)
        pat = gen(k)
        if pat is None:
            continue
        grupos, host = pat
        aw = pesos(k, rng, iguales)
        hecho += 1
        res = []
        if iguales:
            # con pesos iguales sigma es una permutacion cualquiera: se recorren en orden al azar hasta hallar (F)
            sigs = list(itertools.permutations(range(1, k + 1)))
            rng.shuffle(sigs)
            if todos_r1:
                # un sigma por cada primer punto (el primero que sirva) para ver si "cualquier punto puede ir primero"
                por_r1 = {}
                for sg in sigs:
                    if sg[0] not in por_r1:
                        por_r1[sg[0]] = []
                    por_r1[sg[0]].append(sg)
                orden_sigs = []
                for r1 in range(1, k + 1):
                    orden_sigs.append(por_r1[r1])
            else:
                orden_sigs = [sigs]
        else:
            orden_sigs = [None] * k
        for idx, lote in enumerate(orden_sigs):
            if lote is None:
                inst = instancia_pos(k, aw, grupos, host, idx + 1)
                om, est = resolver_F(inst, tope)
            else:
                est = 'no'
                for sg in lote:
                    inst = instancia_sig(k, aw, grupos, host, sg)
                    om, e2 = resolver_F(inst, tope)
                    if e2 == 'ok':
                        est = 'ok'
                        break
                    if e2 == 'tope':
                        est = 'tope'
            if False:
                pass
            if est == 'ok':
                # (F) por definicion y Lema 4 directo con pesos de L al azar (los anfitriones pueden pesar cualquier cosa)
                full = om + list(range(inst['P'], inst['n']))
                assert cond_F(inst, full)
                for _ in range(3):
                    inst2 = dict(inst)
                    inst2['w'] = [(rng.randint(1, 60) if (u >= inst['P'] or inst['w'][u] > 0) else 0)
                                  for u in range(inst['n'])]
                    assert lema4(inst2, full), 'F pero Lema 4 falla'
            res.append(est)
            if est == 'ok' and not todos_r1:
                break
        if 'ok' in res:
            ok += 1
            if todos_r1 and any(x != 'ok' for x in res):
                r1_falla_alguno += 1
        elif 'tope' in res:
            top += 1
            ejemplos.append((k, aw, grupos, host, 'tope'))
        else:
            no += 1
            ejemplos.append((k, aw, grupos, host, 'no'))
    print('%s: instancias %d; con (F) para algun r_1: %d; sin (F) con ningun r_1: %d; sin decidir (tope): %d%s' % (
        titulo, N, ok, no, top, ('; con algun r_1 sin (F): %d' % r1_falla_alguno) if todos_r1 else ''))
    for e in ejemplos[:2]:
        print('   EJEMPLO', e)


def main():
    print('semilla', SEM)
    correr('G1 (una fusion de 2 rectas), k=4..9', 500, lambda k: patron_fusiones(k, 1), 4, 9)
    correr('G2 (a lo sumo 2 fusiones de 2 rectas), k=4..8', 500,
           lambda k: patron_fusiones(k, rng.choice([0, 1, 2])), 4, 8)
    correr('D (m=2 fusiones sobre cuadruplas disjuntas), k=8..9', 150,
           lambda k: patron_fusiones(k, 2, disjuntas=True), 8, 9)
    correr('D (m=3 fusiones sobre cuadruplas disjuntas), k=12', 30,
           lambda k: patron_fusiones(k, 3, disjuntas=True), 12, 12, tope=400000)
    correr('RH7 (pesos de R iguales, emparejamientos cualesquiera), k=4..6, todos los r_1', 400,
           lambda k: patron_emparejamientos(k), 4, 6, iguales=True, todos_r1=True)
    correr('RH7 (pesos de R iguales), k=7, algun r_1', 120,
           lambda k: patron_emparejamientos(k), 7, 7, iguales=True, tope=1500000)
    print('--- fuera de PREV (control de que la busqueda puede fallar): pesos distintos y emparejamientos cualesquiera, k=6..7')
    correr('emparejamientos al azar, pesos distintos, k=6..7', 200,
           lambda k: patron_emparejamientos(k), 6, 7, iguales=False, tope=600000)


if __name__ == '__main__':
    main()
