# Control con la definicion literal: pesos distintos, orden de Gale, prefijos propios.
# Compara "tiene continuacion" con el programa por rangos. Uso: literal.py K CASOS SEMILLA < lista
# La lista tiene una linea por origen: palabra y 0/1.
import sys, random, itertools
def gale(P, W):                      # P <= W, con el mismo tamano
    return all(x <= y for x, y in zip(sorted(P), sorted(W)))
def tiene(S):
    L = [x for b in S for x in b]; g = 10**6
    esp = {r: next(x for x in L if x // 100 == r) for r in (1, 3, 5, 7)}
    bl = [(esp[1], esp[3]), (esp[5], esp[7])]
    usados = {x for b in bl for x in b}
    bl += [(x,) for x in L if x not in usados] + [(g,)]
    pref = []; a = []
    for b in S[:-1]:
        a = a + list(b); pref.append(a)
    for Y in itertools.permutations(bl):
        por = {}; a = []
        for b in Y[:-1]:
            a = a + list(b); por[len(a)] = a
        if all((len(P) in por and gale(P, por[len(P)])) or
               (len(P) + 1 in por and gale(por[len(P) + 1], P + [g])) for P in pref):
            return True
    return False
random.seed(int(sys.argv[2])); lin = [l.split() for l in sys.stdin]
n = int(sys.argv[1]); lin = lin if n >= len(lin) else random.sample(lin, n)
mal = si = 0
for w, r in lin:
    S = []; dentro = False; nro = {}
    for ch in w:
        if ch == '[': dentro = True; S.append([]); continue
        if ch == ']': dentro = False; continue
        nro.setdefault(ch, []).append(None)
        x = (int(ch), len(nro[ch]))
        if dentro: S[-1].append(x)
        else: S.append([x])
    # pesos: rango*100 mas un desempate al azar dentro de la clase
    des = {ch: random.sample(range(100), len(k)) for ch, k in nro.items()}
    S = [tuple(100 * c + des[str(c)][i - 1] for c, i in b) for b in S]
    t = tiene(S); si += t; mal += t != (r == '1')
print(f"literal: origenes={len(lin)} con_continuacion={si} diferencias={mal}")
