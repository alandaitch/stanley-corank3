#!/usr/bin/env python3
# Control de la nota «Forma normal de una continuación». Ningún humano revisó este programa.
#
# Comprueba los enunciados de la nota contra la definición literal de la transición, con pesos.
# Cada lema se prueba en dos sentidos: con el orden de Gale literal (pesos) y con los nueve umbrales (rangos).
#   1. Lema del puente I.
#   2. Lema del puente II.
#   3. Lema de emparejar I y Corolario E-I.
#   4. Lema de emparejar II y Corolario E-II.
#   5. Lema del lazo, formas A y B. Con una sola letra es el borrado por clases.
#   6. Proposición N: forma normal de cuatro tramos, con el origen sin parejas.
#   7. Criterio de las seis condiciones, con el origen sin parejas.
#   8. Proposición M y Corolario L en una lista de casos mínimos, leída de un registro.
#
# Uso: python3 control_forma_normal.py [semilla] [casos] [letras máximas]
#      python3 control_forma_normal.py minimos [paso_por_clases.log | cota_sin_parejas.log]
import itertools
import random
import sys


def leq(P, V):
    return all(x <= y for x, y in zip(sorted(P), sorted(V)))


def sirve(P, V, g):
    if len(V) == len(P):
        return leq(P, V)
    if len(V) == len(P) + 1:
        return leq(V, list(P) + [g])
    return False


def prefijos(X):
    out = []
    acc = []
    for blk in X[:-1]:
        acc = acc + list(blk)
        out.append(list(acc))
    return out


def transicion(S, Y, g):
    pY = prefijos(Y)
    return all(any(sirve(P, V, g) for V in pY) for P in prefijos(S))


def lineal(X):
    return [z for blk in X for z in blk]


def bordes(X):
    out = {0}
    n = 0
    for blk in X:
        n += len(blk)
        out.add(n)
    return out


def vale_I(Sl, Yl, m):
    return leq(Sl[:m], Yl[:m])


def vale_II(Sl, Yl, m, g):
    return leq(Yl[:m + 1], Sl[:m] + [g])


def sueltos(Y, desde, hasta):
    # ¿son letras sueltas de Y todos los lugares desde..hasta (1-indexados)?
    lugar = 0
    for blk in Y:
        for _ in blk:
            lugar += 1
            if desde <= lugar <= hasta and len(blk) != 1:
                return False
    return True


def con_lugares(Y, desde, letras):
    # copia de Y con las letras sueltas de los lugares desde.. cambiadas por la lista dada
    out = []
    lugar = 0
    for blk in Y:
        if len(blk) == 1 and desde <= lugar + 1 < desde + len(letras):
            out.append((letras[lugar + 1 - desde],))
        else:
            out.append(tuple(blk))
        lugar += len(blk)
    return out


def continuaciones(S, parejas, g):
    especiales = {z for q in parejas for z in q}
    bl = [tuple(q) for q in parejas] + [(z,) for z in range(g + 1) if z not in especiales]
    return [list(Y) for Y in itertools.permutations(bl) if transicion(S, list(Y), g)]


def ordena_clases(S, Y, clase, g):
    # pone cada clase de Y en el orden de S, en los mismos lugares
    posS = {z: i for i, z in enumerate(lineal(S))}
    Y2 = [tuple(blk) for blk in Y]
    for k in set(clase.values()):
        lug = [i for i, blk in enumerate(Y2) if len(blk) == 1 and blk[0] != g and clase.get(blk[0]) == k]
        letras = sorted((Y2[i][0] for i in lug), key=lambda z: posS[z])
        for i, z in zip(lug, letras):
            Y2[i] = (z,)
    return Y2


def rellena(S2, molde, clase):
    # molde: bloques de un destino; una letra de más va como ('k', clase).
    # Pone en cada hueco de una clase las letras de S2 de esa clase, en el orden de S2.
    cola = {}
    for z in lineal(S2):
        if z in clase:
            cola.setdefault(clase[z], []).append(z)
    out = []
    for blk in molde:
        if blk[0] == 'k':
            out.append((cola[blk[1]].pop(0),))
        else:
            out.append(tuple(blk))
    return out


def criterio(S, parejas, g):
    # S sin parejas. Decide «S tiene continuación» con la cadena de cinco conjuntos
    # y las seis condiciones de Gale de la nota.
    Sl = lineal(S)
    N = len(Sl)
    esp = {z for q in parejas for z in q}
    sueltas = [z for z in range(g + 1) if z not in esp]          # incluye a g
    for P1, P2 in (parejas, parejas[::-1]):
        for h1 in range(1, N - 1):
            for h2 in range(h1 + 2, N + 1):
                for p in range(h1 + 1, h2):
                    for A1 in itertools.combinations(sueltas, h1 - 1):
                        if not leq(Sl[:h1 - 1], list(A1)):
                            continue                                              # C1
                        A2 = list(A1) + list(P1)
                        if not leq(A2, Sl[:h1] + [g]):
                            continue                                              # C2
                        r1 = [z for z in sueltas if z not in A1]
                        for B in itertools.combinations(r1, p - h1 - 1):
                            A3 = A2 + list(B)
                            if not (leq(Sl[:p], A3) and leq(A3, Sl[:p - 1] + [g])):
                                continue                                          # C3 y C4
                            r2 = [z for z in r1 if z not in B]
                            for D in itertools.combinations(r2, h2 - 1 - p):
                                A4 = A3 + list(D)
                                if not leq(Sl[:h2 - 1], A4):
                                    continue                                      # C5
                                A5 = A4 + list(P2)
                                if h2 <= N - 1 and not leq(A5, Sl[:h2] + [g]):
                                    continue                                      # C6
                                return True
    return False


def modos(Sl, Yl, g, rg=None):
    # Listas I(m) y II(m), m = 0..N. Sin rg: con pesos y todos los umbrales.
    # Con rg: en los nueve umbrales de borde, por rangos.
    N = len(Sl)
    if rg is None:
        return ([vale_I(Sl, Yl, m) for m in range(N + 1)],
                [vale_II(Sl, Yl, m, g) for m in range(N + 1)])

    def Lb(X, t):
        return sum(1 for z in X if rg[z] < t)

    return ([all(Lb(Yl[:m], t) <= Lb(Sl[:m], t) for t in range(1, 10)) for m in range(N + 1)],
            [all(Lb(Yl[:m + 1], t) >= Lb(Sl[:m], t) for t in range(1, 10)) for m in range(N + 1)])


def un_caso(rng, nmax, cuenta):
    N = rng.randint(5, nmax)
    g = N
    perm = list(range(N))
    rng.shuffle(perm)
    if rng.random() < 0.5:
        a, b, e, f = sorted(rng.sample(range(N), 4))
    else:
        a, b, e, f = rng.sample(range(N), 4)
    parejas = [tuple(sorted((a, b))), tuple(sorted((e, f)))]
    especiales = {a, b, e, f}
    con_parejas = rng.random() < 0.6
    S = []
    i = 0
    while i < N:
        if con_parejas and i + 1 < N and rng.random() < 0.2 and tuple(sorted((perm[i], perm[i + 1]))) not in parejas:
            S.append((perm[i], perm[i + 1]))
            i += 2
        else:
            S.append((perm[i],))
            i += 1
    Sl = lineal(S)
    bS = bordes(S)
    clase = {z: sum(1 for w in especiales if w < z) for z in range(N) if z not in especiales}
    rg = {z: 2 * sum(1 for w in especiales if w < z) + (1 if z in especiales else 0) for z in range(N)}
    rg[g] = 9
    conts = continuaciones(S, parejas, g)
    cuenta['origenes'] += 1
    if conts:
        cuenta['con continuacion'] += 1
    hay_normal = False
    for Y in conts:
        cuenta['continuaciones'] += 1
        Yl = lineal(Y)
        bY = bordes(Y)
        posY = {z: i + 1 for i, z in enumerate(Yl)}
        for sentido in ('pesos', 'rangos'):
            usa = None if sentido == 'pesos' else rg
            MI, MII = modos(Sl, Yl, g, usa)

            def sigue(Y2):
                # ¿Y2 continúa a S? Por rangos se decide con el Principio de borde.
                if sentido == 'pesos':
                    return transicion(S, Y2, g)
                return transicion(S, ordena_clases(S, Y2, clase, g), g)

            # 1. puente I
            nombre = 'puente I, ' + sentido
            for p0 in range(0, N):
                if not MI[p0] or p0 not in bY:
                    continue
                for p in range(p0 + 1, N + 1):
                    if not sueltos(Y, p0 + 1, p):
                        break
                    if not MI[p]:
                        continue
                    Y2 = con_lugares(Y, p0 + 1, sorted(Yl[p0:p], reverse=True))
                    M2I, _ = modos(Sl, lineal(Y2), g, usa)
                    cuenta[nombre] += 1
                    if not all(M2I[n] for n in range(p0, p + 1)) or not sigue(Y2):
                        cuenta['FALLA ' + nombre] += 1
            # 2. puente II
            nombre = 'puente II, ' + sentido
            for p0 in range(0, N):
                if not MII[p0] or p0 + 1 not in bY:
                    continue
                for p in range(p0 + 1, N + 1):
                    if not sueltos(Y, p0 + 2, p + 1):
                        break
                    if not MII[p]:
                        continue
                    Y2 = con_lugares(Y, p0 + 2, sorted(Yl[p0 + 1:p + 1]))
                    _, M2II = modos(Sl, lineal(Y2), g, usa)
                    cuenta[nombre] += 1
                    if not all(M2II[m] for m in range(p0, p + 1)) or not sigue(Y2):
                        cuenta['FALLA ' + nombre] += 1
            # 3. emparejar I
            nombre = 'emparejar I, ' + sentido
            for n in range(1, N + 1):
                s = Sl[n - 1]
                if s in especiales or not MI[n - 1]:
                    continue
                candidatas = [s] if sentido == 'pesos' else [w for w in clase if clase[w] == clase[s]]
                for w in candidatas:
                    n2 = posY[w]
                    if n2 <= n or not sueltos(Y, n, n2):
                        continue
                    viejas = Yl[n - 1:n2]              # letras de los lugares n..n2; la última es w
                    nuevas = [w]
                    x = viejas[0]
                    for eta in viejas[1:-1]:
                        nuevas.append(max(x, eta))
                        x = min(x, eta)
                    nuevas.append(x)
                    Y2 = con_lugares(Y, n, nuevas)
                    M2I, _ = modos(Sl, lineal(Y2), g, usa)
                    cuenta[nombre] += 1
                    if any(MI[v] and not M2I[v] for v in range(n, n2)):
                        cuenta['FALLA ' + nombre] += 1
                    if all(MI[v] for v in range(n - 1, n2)):
                        cuenta['corolario E-I, ' + sentido] += 1
                        if not sigue(Y2):
                            cuenta['FALLA corolario E-I, ' + sentido] += 1
            # 4. emparejar II
            nombre = 'emparejar II, ' + sentido
            for m in range(1, N + 1):
                s = Sl[m - 1]
                if s in especiales or not MII[m - 1]:
                    continue
                candidatas = [s] if sentido == 'pesos' else [w for w in clase if clase[w] == clase[s]]
                for w in candidatas:
                    n2 = posY[w]
                    if n2 <= m + 1 or not sueltos(Y, m + 1, n2):
                        continue
                    viejas = Yl[m:n2]                  # letras de los lugares m+1..n2; la última es w
                    nuevas = [w]
                    x = viejas[0]
                    for eta in viejas[1:-1]:
                        nuevas.append(min(x, eta))
                        x = max(x, eta)
                    nuevas.append(x)
                    Y2 = con_lugares(Y, m + 1, nuevas)
                    _, M2II = modos(Sl, lineal(Y2), g, usa)
                    cuenta[nombre] += 1
                    if any(MII[v - 1] and not M2II[v - 1] for v in range(m + 1, n2)):
                        cuenta['FALLA ' + nombre] += 1
                    if all(MII[u] for u in range(m - 1, n2)):
                        cuenta['corolario E-II, ' + sentido] += 1
                        if not sigue(Y2):
                            cuenta['FALLA corolario E-II, ' + sentido] += 1
        I, II = modos(Sl, Yl, g)
        # 5. lema del lazo
        frS = sorted(bS)
        for v1 in frS:
            for v2 in frS:
                if v2 <= v1:
                    continue
                tramo = Sl[v1:v2]
                if any(z in especiales for z in tramo):
                    break
                cs = sorted(clase[z] for z in tramo)
                for corr, forma in ((0, 'A'), (1, 'B')):
                    ys = Yl[v1 + corr:v2 + corr]
                    if any(w == g or w in especiales for w in ys):
                        continue
                    if sorted(clase[w] for w in ys) != cs:
                        continue
                    S2 = []
                    lugar = 0
                    for blk in S:
                        if not (v1 < lugar + 1 <= v2):
                            S2.append(blk)
                        lugar += len(blk)
                    molde = []
                    lugar = 0
                    for blk in Y:
                        lugar += len(blk)
                        if len(blk) == 1 and v1 + corr < lugar <= v2 + corr:
                            continue
                        if len(blk) == 1 and blk[0] != g and blk[0] not in especiales:
                            molde.append(('k', clase[blk[0]]))
                        else:
                            molde.append(blk)
                    nombre = 'lazo %s, %s' % (forma, 'una letra' if v2 - v1 == 1 else 'dos letras o mas')
                    cuenta[nombre] += 1
                    if len(S2) >= 2 and not transicion(S2, rellena(S2, molde, clase), g):
                        cuenta['FALLA ' + nombre] += 1
        # 6. forma normal con el origen sin parejas
        if all(len(blk) == 1 for blk in S):
            h1, h2 = sorted(posY[min(q, key=lambda z: posY[z])] for q in parejas)
            for p in range(h1 + 1, h2):
                if all(I[m] for m in list(range(0, h1)) + list(range(p, h2))) and \
                   all(II[m] for m in list(range(h1, p)) + list(range(h2, N + 1))):
                    hay_normal = True
    if all(len(blk) == 1 for blk in S):
        cuenta['criterio, origenes sin parejas'] += 1
        if criterio(S, parejas, g) != bool(conts):
            cuenta['FALLA criterio, origenes sin parejas'] += 1
        if conts:
            cuenta['forma normal, origenes sin parejas'] += 1
            if not hay_normal:
                cuenta['FALLA forma normal, origenes sin parejas'] += 1


RANGO = {'0': 0, 'a': 1, '1': 2, 'b': 3, '2': 4, 'e': 5, '3': 6, 'f': 7, '4': 8}


def lee_minimos(ruta):
    # Lee las palabras de clases de las líneas «minima k=...» de un registro.
    out = []
    for linea in open(ruta):
        if 'minima k=' not in linea:
            continue
        texto = linea.split(':', 1)[1].split()
        bloques = []
        i = 0
        while i < len(texto):
            if texto[i].startswith('['):
                bloques.append((RANGO[texto[i][1:]], RANGO[texto[i + 1][:-1]]))
                i += 2
            else:
                bloques.append((RANGO[texto[i]],))
                i += 1
        out.append(bloques)
    return out


def con_pesos(bloques):
    # Da pesos distintos a una palabra de clases: ordena por rango y, a igual rango, por lugar.
    letras = [(r, i, j) for i, blk in enumerate(bloques) for j, r in enumerate(blk)]
    peso = {(i, j): w for w, (r, i, j) in enumerate(sorted(letras))}
    S = [tuple(peso[(i, j)] for j in range(len(blk))) for i, blk in enumerate(bloques)]
    rango = {peso[(i, j)]: r for (r, i, j) in letras}
    return S, rango


def reducciones(S, especiales):
    out = []
    for i, blk in enumerate(S):
        if len(blk) == 2:
            out.append(S[:i] + [(blk[0],), (blk[1],)] + S[i + 1:])
            out.append(S[:i] + [(blk[1],), (blk[0],)] + S[i + 1:])
        elif blk[0] not in especiales:
            out.append(S[:i] + S[i + 1:])
    return out


def hay_continuacion(S, parejas, g):
    especiales = {z for q in parejas for z in q}
    bl = [tuple(q) for q in parejas] + [(z,) for z in sorted(set(lineal(S)) | {g}) if z not in especiales]
    return any(transicion(S, list(Y), g) for Y in itertools.permutations(bl))


def control_minimos(ruta):
    palabras = lee_minimos(ruta)
    nombres = ['casos minimos leidos', 'con continuacion', 'reducciones', 'continuaciones',
               'M1', 'M2', 'M3', 'L, forma A', 'L, forma B']
    cuenta = {n: 0 for n in nombres}
    for n in list(nombres):
        cuenta['FALLA ' + n] = 0
    for bloques in palabras:
        cuenta['casos minimos leidos'] += 1
        S, rango = con_pesos(bloques)
        Sl = lineal(S)
        N = len(Sl)
        g = N
        rango[g] = 9
        inv = {}
        for z, r in rango.items():
            if r in (1, 3, 5, 7):
                inv[r] = z
        parejas = [(inv[1], inv[3]), (inv[5], inv[7])]
        especiales = set(inv.values())
        conts = continuaciones(S, parejas, g)
        cuenta['con continuacion'] += 1
        if not conts:
            cuenta['FALLA con continuacion'] += 1
        for R in reducciones(S, especiales):
            cuenta['reducciones'] += 1
            if len(R) >= 2 and hay_continuacion(R, parejas, g):
                cuenta['FALLA reducciones'] += 1
        bS = bordes(S)
        suelta_S = {blk[0] for blk in S if len(blk) == 1}

        def Lb(X, t):
            return sum(1 for z in X if rango[z] < t)

        for Y in conts:
            cuenta['continuaciones'] += 1
            Yl = lineal(Y)
            I = [all(Lb(Yl[:m], t) <= Lb(Sl[:m], t) for t in range(1, 10)) for m in range(N + 1)]
            II = [all(Lb(Yl[:m + 1], t) >= Lb(Sl[:m], t) for t in range(1, 10)) for m in range(N + 1)]
            F = [tuple(Lb(Sl[:m], t) - Lb(Yl[:m], t) for t in range(1, 10)) for m in range(N + 1)]
            E = [tuple(Lb(Yl[:m + 1], t) - Lb(Sl[:m], t) for t in range(1, 10)) for m in range(N + 1)]
            for m in range(1, N + 1):
                s = Sl[m - 1]
                if s not in suelta_S or s in especiales:
                    continue
                cuenta['M1'] += 1
                if rango[Yl[m - 1]] == rango[s] or rango[Yl[m]] == rango[s]:
                    cuenta['FALLA M1'] += 1
                for n2 in range(m + 1, N + 2):
                    if not sueltos(Y, m, n2):
                        break
                    if all(I[v] for v in range(m - 1, n2)):
                        cuenta['M2'] += 1
                        if rango[Yl[n2 - 1]] == rango[s]:
                            cuenta['FALLA M2'] += 1
                for n2 in range(m + 2, N + 2):
                    if not sueltos(Y, m + 1, n2):
                        break
                    if all(II[u] for u in range(m - 1, n2)):
                        cuenta['M3'] += 1
                        if rango[Yl[n2 - 1]] == rango[s]:
                            cuenta['FALLA M3'] += 1
            frS = sorted(bS)
            for v1 in frS:
                for v2 in frS:
                    if v2 <= v1:
                        continue
                    if any(z in especiales for z in Sl[v1:v2]):
                        break
                    cuenta['L, forma A'] += 1
                    cuenta['L, forma B'] += 1
                    if F[v1] == F[v2]:
                        cuenta['FALLA L, forma A'] += 1
                    if E[v1] == E[v2]:
                        cuenta['FALLA L, forma B'] += 1
    fallas = 0
    for n in nombres:
        f = cuenta['FALLA ' + n]
        fallas += f
        print('%-40s %9d   fallas %d' % (n, cuenta[n], f))
    print('TODO BIEN' if fallas == 0 else 'HAY FALLAS')


def main():
    if len(sys.argv) > 1 and sys.argv[1] == 'minimos':
        control_minimos(sys.argv[2] if len(sys.argv) > 2 else 'paso_por_clases.log')
        return
    semilla = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    casos = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    nmax = int(sys.argv[3]) if len(sys.argv) > 3 else 7
    rng = random.Random(semilla)
    nombres = ['origenes', 'con continuacion', 'continuaciones']
    for sentido in ('pesos', 'rangos'):
        nombres += [x + ', ' + sentido for x in ('puente I', 'puente II', 'emparejar I', 'corolario E-I',
                                                  'emparejar II', 'corolario E-II')]
    nombres += ['lazo A, una letra', 'lazo A, dos letras o mas', 'lazo B, una letra', 'lazo B, dos letras o mas',
                'forma normal, origenes sin parejas', 'criterio, origenes sin parejas']
    cuenta = {n: 0 for n in nombres}
    for n in list(nombres):
        cuenta['FALLA ' + n] = 0
    for _ in range(casos):
        un_caso(rng, nmax, cuenta)
    fallas = 0
    for n in nombres:
        f = cuenta['FALLA ' + n]
        fallas += f
        print('%-40s %9d   fallas %d' % (n, cuenta[n], f))
    print('TODO BIEN' if fallas == 0 else 'HAY FALLAS')


if __name__ == '__main__':
    main()
