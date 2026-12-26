"""Presupuestos exhaustivos y pruebas de construcción para cuartetos tardíos."""
from collections import Counter
from random import Random


def techo(a, b):
    return -(-a // b)


def parametros(M, K, k):
    n = K + k
    T = k * (k - 4 + K - M) + M + 4
    b = techo(k, M - 4)
    E = max(n - 1, (K - 1) * (M - 1) + 1, techo(T, 20))
    X = max(E + 2 * b, techo(T + 7 * E, 9))
    L = k * (M - 5) // (M - 1) if M >= 7 else 0
    return n, T, b, E, X, L


def presupuestos():
    datos = Counter()
    for M in range(5, 34):
        for k in range(M - 1, 165):
            for K in range(M, 2 * k + 2):
                n, T, b, E, X, L = parametros(M, K, k)
                datos["ternas"] += 1
                j2 = min(2, max(0, M - 6)) * L
                j3 = min(3, max(0, M - 6)) * L
                if (X + 3 * b >= 3 * k + j3 + 1 and
                    X >= 2 * k + j2 + n - 6 and
                    E >= k + 1 + L + (n - 5) // 3):
                    datos["costura"] += 1
                    continue
                datos["recorte"] += 1
                O = 0
                for a in range(6, M + 1):
                    coste = sum(M - 1 - j for j in range(5, a))
                    O = max(O, k * coste // (a - 1))
                assert X + 3 * b >= 3 * k + O + 1
                G = min(O, M - 1) if n - L - 2 * (M - 1) <= 3 else 0
                for f in range(1, k + 2):
                    datos["posiciones"] += 1
                    t = int(f <= k)
                    for s in range(f+1, k+1):
                        t += max(0, n - s - 2 * (M - 1)) // 4
                    beta = max(t + 1, techo(k + t, M - 4))
                    E1 = max(E, beta)
                    X1 = max(E1 + 2 * beta, techo(T + 7 * E1, 9))
                    if f == k + 1:
                        assert X1 >= 2 * k + O + 1
                    else:
                        assert X1 >= 2 * k - 2 + O + n - f - 4
                    ahorro = max(0, techo(k - f - (2*M - 5), 2) - O)
                    assert E1 >= k + 1 + (n - f - 3) // 3 + G - ahorro
    print("Presupuestos", dict(datos))


def ensayo(datos, azar, costura):
    # Familias de extremos numéricas. No presuponemos que provengan de geometrías.
    M = azar.randint(5, 13)
    K = azar.randint(M, M+5)
    k = azar.randint(M-1, 4*K)
    n = k+K

    def altos(a):
        L = []
        for _ in range(azar.randrange(1, 6)):
            L.extend(range(a, azar.randint(a, M)))
        return sorted(L, reverse=True)

    u = altos(2)
    if u:
        u += [1]
    v = altos(5) + altos(5)
    if len(v) >= k or len(u) > k:
        return
    u.extend([0]*(k-len(u)))
    v.extend([4]*(k-len(v)))
    B = [n-1-i-j for i, j in enumerate(v)]
    C = [n-1-i-max(v[i:]) for i in range(k)]
    if any(a > b for a, b in zip(u, B)):
        return
    assert all(a <= b for a, b in zip(u, C))
    A = sum(B) - sum(u)
    t = azar.randint(0, A//9)
    beta2 = t + azar.randint(1, max(1, (A-9*t)//5))
    beta1 = beta2 + azar.randint(0, max(0, (A-4*t-5*beta2)//2))
    E = A - 4*t - 3*beta2 - 2*beta1 + u.count(1)
    X = E + 2*beta1
    if costura:
        J2 = sum(min(2, b-c) for b,c in zip(B,C))
        J3 = sum(min(3, b-c) for b,c in zip(B,C))
    else:
        J2 = J3 = sum(B)-sum(C)
    if X + 3*beta2 < 3*k+J3+1:
        return

    # Guardar bloques [x,x+m) como pares (inicio, longitud).
    bloques = [[] for _ in range(k)]
    F = [[(a,c),(c,b)] if costura else [(a,c)] for a,b,c in zip(u,B,C)]
    resto = t
    f = k
    finales = [[] for _ in range(k)]
    for i in reversed(range(k)):
        for a,b in F[i]:
            m = min((b-a)//4, resto)
            if m:
                f = i
            resto -= m
            bloques[i].extend((x,4) for x in range(a,a+4*m,4))
            if b-a-4*m == 3:
                finales[i].append((b-3, m))
    assert resto == 0
    if X < (2*k-2+J2+n-f-1-4 if t else 2*k+J2+1):
        return
    ancho = max(0, (n-f-1-3)//3)
    if costura:
        L = sum(b>c for b,c in zip(B,C))
        if E < k+1+L+(n-5)//3:
            return
    else:
        h = sum(b==c and (b-a)%2==0 for a,b,c in list(zip(u,B,C))[f+1:])
        G = sum(c<b and c-a==3 for a,b,c in zip(u,B,C))
        if E < k+1+ancho+G-h:
            return
    restantes = beta2
    opcionales = []
    for i in range(f+1, k):
        for x, m in finales[i]:
            if m or (x,4) in bloques[i-1]:
                bloques[i].append((x,3))
                restantes -= 1
            else:
                opcionales.append((i,x))
    assert restantes >= beta2-t
    for i,x in opcionales[:restantes]:
        bloques[i].append((x,3))
        restantes -= 1
    descartes = 0
    for i in reversed(range(f)):
        for a,b in F[i]:
            for x in range(a,b-2,3):
                if not restantes:
                    break
                if i+1==f and f<k and (x-3,4) in bloques[f]:
                    descartes += 1
                    continue
                bloques[i].append((x,3))
                restantes -= 1
    assert restantes == 0
    parejas = beta1
    for i in range(1,k):
        for x,m in bloques[i-1]:
            if m!=3 or x+1>=B[i]:
                continue
            if not any(y<x+1<y+j for y,j in bloques[i]):
                bloques[i].append((x,2))
                parejas -= 1
    assert parejas >= 0
    obligadas = beta1-parejas
    for i in range(k):
        franjas = F[i] if costura else [(u[i],B[i])]
        usados = {r for x,m in bloques[i] for r in range(x,x+m)}
        for a,b in franjas:
            for x in range(b-2,a-1,-1):
                if parejas and {x,x+1}.isdisjoint(usados):
                    bloques[i].append((x,2))
                    usados.update((x,x+1))
                    parejas -= 1
    assert parejas==0
    hist = Counter()
    apoyos = set()
    for i in range(k):
        ini = u[i]
        partes = []
        for x,m in sorted(bloques[i]):
            assert x>=ini and x+m<=B[i]
            partes.extend([1]*(x-ini)+[m])
            ini = x+m
        partes.extend([1]*(B[i]-ini))
        hist.update(partes)
        if u[i]:
            partes.insert(0,u[i])
        partes.append(v[i])
        assert sum(partes)==n-i-1 and len(partes)>1
        cortes = []
        s = 0
        for m in partes[:-1]:
            s += m
            cortes.append(s)
        assert not i or set(cortes)<=apoyos
        apoyos = {a for c in cortes for a in (c-1,c)}
    assert hist==Counter({1:E-u.count(1),2:beta1,3:beta2,4:t})
    datos["perfiles"] += 1
    datos["salto"] += int(B!=C)
    datos["con descartes"] += int(descartes>0)
    datos["con parejas obligatorias"] += int(obligadas>0)


if __name__ == "__main__":
    presupuestos()
    for costura in (True,False):
        datos = Counter()
        azar = Random(547)
        for _ in range(18000):
            ensayo(datos, azar, costura)
        print("Costura" if costura else "Recorte", dict(datos))
