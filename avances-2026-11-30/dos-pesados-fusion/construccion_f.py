"""Construccion F (fusion con unidades guardadas) para dos puntos pesados v1, v2.

Orden de borrado: fase A (puntos fuera de L_0 u M), fase B (puntos unitarios de M), piso grueso final (v2).
  - Fase A, pisos finos 1..k_A: items cadenas, arena libre, bloque [v1][v2] al final.
  - Fase B, pisos finos k_A+1..k (k = k_A + g_M): el bloque se fusiona en un item F de ancho a1 + a2 + (k - s).
  - Piso grueso final (grosor a2): composicion (1^{K-1}, a1).
Fusion: en el piso k_A el bloque debe medir a1 + a2 + g_M - 1 (o uno mas si el borrado cae en el bloque).
Para eso rho = g_M - 1 - e_A(k_A) saltos de torre "guardan" su unidad dentro del bloque hasta la fusion.
Los demas saltos se borran en la transicion phi(z) >= z (inyeccion, como en el Lema MT-Tablero).
Tablero de D: K - 1 filas de largo k; una fila de cada largo en [1, k_A] menos agujeros; largos (k_A, k) son agujeros."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from construccion import geometria, cadenas, umbral_T, control_capas, multicomplejo_rapido, verifica, hvec, anidado


def plan_F(geo):
    """Destino de cada salto de torre y tablero de D. Devuelve None si no hay suficientes saltos para guardar."""
    kA, gM, K = geo['kA'], geo['gM'], geo['K']
    if gM < 1:
        return None
    k = kA + gM
    if kA == 0:
        return dict(bajos=[], destino={}, eA=0, rho=0, k=k, r=K - 1, agujeros=list(range(1, k)), borra_bloque=set())
    saltos = sorted([(z, 1) for z in geo['Z1']] + [(z, 2) for z in geo['Z2']])
    eA = sum(1 for z, t in saltos if z == kA)
    assert all(t == 2 for z, t in saltos if z == kA) and eA <= 1
    rho = gM - 1 - eA
    bajos = [(z, t) for z, t in saltos if z < kA]
    usados, asign, desborde = set(), {}, []
    for i, (z, t) in enumerate(bajos):
        y = z
        while y in usados:
            y += 1
        if y <= kA - 1:
            usados.add(y)
            asign[i] = y
        else:
            desborde.append(i)
    if rho < 0:
        if desborde:
            return None
        guardados = []
    else:
        if len(desborde) > rho:
            return None
        cand = sorted(asign, key=lambda i: asign[i], reverse=True)
        extra = rho - len(desborde)
        if len(cand) < extra:
            return None
        guardados = desborde + cand[:extra]
        for i in cand[:extra]:
            del asign[i]
    destino = {i: ('guardado' if i in guardados else asign[i]) for i in range(len(bajos))}
    borra_bloque = set(asign.values()) | ({kA} if rho < 0 else set())
    agujeros = sorted(borra_bloque | set(range(kA + 1, k)))
    return dict(bajos=bajos, destino=destino, eA=eA, rho=rho, k=k, r=K - 1, agujeros=agujeros,
                borra_bloque=borra_bloque)


def capas_F(geo, plan, ch, a1, a2):
    kA, K, gM = geo['kA'], geo['K'], geo['gM']
    x1, x2 = geo['x1'], geo['x2']
    k = plan['k']
    n = geo['m'] - 2 + a1 + a2

    def tc(c, s):
        return (1 + sum(1 for v in c if v >= s)) if c[0] >= s else 0

    comp = [[('c', i), tc(c, 1)] for i, c in enumerate(ch) if tc(c, 1) > 0]
    bloque = [['v1', a1 + x1[0]], ['v2', a2 + x2[0]]] if kA >= 1 else [['F', a1 + a2 + gM - 1]]
    libre = (n - 1) - sum(w for _, w in comp) - sum(w for _, w in bloque)
    if libre < 0:
        raise ValueError('capacidad del piso 1')
    comp += [['a', 1] for _ in range(libre)] + bloque
    pisos = [[w for _, w in comp]]
    for s in range(1, k):
        ta = {i: tc(c, s) for i, c in enumerate(ch)}
        tb = {i: tc(c, s + 1) for i, c in enumerate(ch)}
        afect = {i for i in ta if ta[i] > tb[i]}
        if s <= kA:
            xs1 = x1[s] if s < kA else 0
            xs2 = x2[s] if s < kA else 0
            salta = {'v1': x1[s - 1] - xs1, 'v2': x2[s - 1] - xs2}
            assert salta['v1'] in (0, 1) and salta['v2'] in (0, 1)
            # punto de borrado
            if s in plan['borra_bloque']:
                if salta['v2']:
                    D = ('torre', 'v2')
                elif salta['v1']:
                    D = ('torre', 'v1')
                else:
                    j = max(idx for idx, (t, w) in enumerate(comp) if t == 'u')
                    D = ('pos', j)
            else:
                cad = [idx for idx, (t, w) in enumerate(comp) if isinstance(t, tuple) and t[1] in afect]
                if cad:
                    D = ('pos', max(cad))
                else:
                    ar = [idx for idx, (t, w) in enumerate(comp) if t == 'a']
                    if not ar:
                        raise ValueError('sin arena libre en la transicion %d' % s)
                    D = ('pos', max(ar))
        else:
            salta = {}
            D = ('torre', 'F')
        nuevo, corrido = [], False
        for idx, (t, w) in enumerate(comp):
            esD = (D[0] == 'pos' and D[1] == idx) or (D[0] == 'torre' and t == D[1])
            if isinstance(t, tuple):
                i = t[1]
                if i in afect:
                    muere = tb[i] == 0
                    if esD:
                        nuevo.append(['a', 1] if muere else [t, w - 1])
                    elif not corrido:
                        nuevo += [['a', 1], ['a', 1]] if muere else [[t, w - 1], ['a', 1]]
                    else:
                        nuevo += [['a', 1], ['a', 1]] if muere else [['a', 1], [t, w - 1]]
                else:
                    nuevo.append([t, w])
            elif t in ('a', 'u'):
                if not esD:
                    nuevo.append([t, w])
            elif t in ('v1', 'v2'):
                if salta.get(t):
                    if esD:
                        nuevo.append([t, w - 1])
                    elif not corrido:
                        nuevo += [[t, w - 1], ['u', 1]]
                    else:
                        nuevo += [['u', 1], [t, w - 1]]
                else:
                    nuevo.append([t, w])
            elif t == 'F':
                nuevo.append([t, w - 1] if esD else [t, w])
            if esD:
                corrido = True
        assert corrido, 'punto de borrado no encontrado'
        if s == kA:
            j = len(nuevo)
            while j > 0 and nuevo[j - 1][0] in ('u', 'v1', 'v2'):
                j -= 1
            tot = sum(w for _, w in nuevo[j:])
            if tot != a1 + a2 + gM - 1:
                raise ValueError('fusion: bloque %d, se pide %d' % (tot, a1 + a2 + gM - 1))
            nuevo = nuevo[:j] + [['F', tot]]
        if sum(w for _, w in nuevo) != n - s - 1:
            raise ValueError('masa en el piso %d' % (s + 1))
        comp = nuevo
        pisos.append([w for _, w in comp])
    assert comp[-1][0] == 'F' and comp[-1][1] == a1 + a2
    capas = [(p, 1) for p in pisos] + [([1] * (K - 1) + [a1], a2)]
    return capas, n


def prueba_F(m, L, v1, v2, L0, pesos, completo=True, ch=None):
    """Devuelve (estado, T). Si ch es None usa D original en el tablero de F."""
    geo = geometria(m, L, v1, v2, L0)
    plan = plan_F(geo)
    if plan is None:
        return 'plan', None
    if ch is None:
        ok, ch, razon = cadenas(plan['k'], plan['r'], plan['agujeros'], geo['nu'])
        if not ok:
            return 'D: ' + razon, None
    T = umbral_T(ch, plan['k'])
    for a1, a2 in pesos:
        if a2 < T:
            return 'a2 < T', T
        try:
            capas, n = capas_F(geo, plan, ch, a1, a2)
        except ValueError as e:
            return 'pisos: ' + str(e), T
        if not control_capas(capas):
            return 'anidamiento', T
        if completo:
            a = [1] * m
            a[v1], a[v2] = a1, a2
            res = verifica(multicomplejo_rapido(capas), hvec(m, L, a), n)
            if res != 'ok':
                return res, T
    return 'ok', T
