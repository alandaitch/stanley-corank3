# Espacios explícitos de SEGMENTOS.md: §5 (4,10,0,3,0,9) y §7 (9,11,0,22,0,1).
# Intersecciones de a pares, tipos de rectas, cuentas y modelo por punto.
# Además: el patrón de la §5 y una cuadrícula para la §7 con unidades de G_Q^0
# en la cara z = 0 (Q es uniforme), verificada para todo w >= a.
import sys, signal
from collections import Counter
sys.path.insert(0, '.')
from lib_seg import *

signal.alarm(int(sys.argv[1]) if len(sys.argv) > 1 else 600)


def revisa_espacio(nombre, n, m, grandes, esperado):
    rectas = completa(n + m, grandes)          # falla si un par está en dos rectas
    cnt = Counter()
    for pr in combinations(range(n + m), 2):
        cnt[pr] = sum(1 for L in rectas if set(pr) <= L)
    assert all(cnt[pr] == 1 for pr in cnt), 'par sin recta o en dos'
    tm = tipos_mixtos(n, rectas)
    permitidos = {(2, 2), (1, 3), (2, 1), (1, 2)}
    assert set(tm) <= permitidos, tm
    H, C, V, V3 = tm[(2, 1)], tm[(2, 2)], tm[(1, 2)], tm[(1, 3)]
    assert (H, C, V, V3) == esperado, (H, C, V, V3)
    mono = Counter((('Q' if all(x < n for x in L) else 'T'), len(L)) for L in rectas
                   if len(L) >= 3 and (all(x < n for x in L) or all(x >= n for x in L)))
    # rango: ningún conjunto está en una recta
    rkQ = not any(set(range(n)) <= L for L in rectas) and n >= 3
    rkT = not any(set(range(n, n + m)) <= L for L in rectas) and m >= 3
    L3T = sum(1 for L in rectas if len(L & set(range(n, n + m))) == 3)
    Qd, Td = por_punto_real(n, m, rectas)
    okQ = all(Qd[q]['h'] + 2 * Qd[q]['k'] + 2 * Qd[q]['v'] + 3 * Qd[q]['x'] <= m and Qd[q]['k'] <= C
              and Qd[q]['h'] <= H and Qd[q]['h'] + Qd[q]['k'] <= n - 1 for q in Qd)
    okT = all(2 * Td[t]['h'] + 2 * Td[t]['k'] + Td[t]['v'] + Td[t]['x'] <= n
              and Td[t]['v'] + Td[t]['k'] + 2 * Td[t]['x'] <= m - 1 for t in Td)
    sumas = (sum(Qd[q]['h'] for q in Qd), sum(Qd[q]['k'] for q in Qd), sum(Qd[q]['v'] for q in Qd),
             sum(Qd[q]['x'] for q in Qd), sum(Td[t]['h'] for t in Td), sum(Td[t]['k'] for t in Td),
             sum(Td[t]['v'] for t in Td), sum(Td[t]['x'] for t in Td))
    assert sumas == (2 * H, 2 * C, V, V3, H, 2 * C, 2 * V, 3 * V3), sumas
    assert okQ and okT and global_ok(n, m, H, C, V, V3)
    assert modelo_por_punto_dp(n, m, H, C, V, V3)
    print(nombre, 'rectas', len(rectas), 'de 4 puntos', sum(1 for L in rectas if len(L) == 4),
          'tipos', dict(tm), 'monocromas >= 3', dict(mono), 'rk(Q)=3', rkQ, 'rk(T)=3', rkT, 'L3(T)', L3T)
    print('  por punto Q', [(Qd[q]['h'], Qd[q]['k'], Qd[q]['v'], Qd[q]['x']) for q in range(n)])
    print('  por punto T', [(Td[t]['h'], Td[t]['k'], Td[t]['v'], Td[t]['x']) for t in range(n, n + m)])
    print('  modelo por punto: cumple. Holgura', n * m - 2 * H - 4 * C - 2 * V - 3 * V3)
    return rectas


# ---------------- §5 ----------------
n5, m5 = 4, 10
T5 = {ch: n5 + i for i, ch in enumerate('abcdefghij')}


def r5(txt):
    out = set()
    for tok in txt.split():
        out.add(int(tok[1]) if tok[0] == 'q' else T5[tok])
    return frozenset(out)


g5 = [r5(x) for x in ['q1 q2 a b', 'q1 q3 c d', 'q2 q3 e f', 'q1 e g h', 'q1 f i j', 'q2 c g i',
                       'q2 d h j', 'q3 a g j', 'q3 b h i', 'q0 g f b', 'q0 h c a', 'q0 i e d']]
rectas5 = revisa_espacio('§5', n5, m5, g5, (0, 3, 0, 9))

PATRON5 = """
 A  0 2A 2A
 0 2A  A  A
2A  A  0  0
 A  0 2A 2A
 0 2A  A  A
2A  A  0  0
 A  0 WA  A
 0 2A  W  0
WA  A WA  A
 W  0  W  0
"""
d5 = lee_tabla(PATRON5)
f5, u5 = verifica(n5, m5, d5)
print('§5 patrón: multiconjunto', multiconjunto(d5) == multiconjunto_M(0, 3, 0, 9),
      'fallas', f5, 'filas 2A última columna', [i for i in range(m5) if d5[3][i] == A2])
assert not f5 and multiconjunto(d5) == multiconjunto_M(0, 3, 0, 9)
# ¿Está en el orden de DS′ (ternas, verticales, ceros, colgante)? Columna 0 y 1:
print('  columna 0 de arriba abajo:', [NOM[x] for x in d5[0]])
print('  columna 1 de arriba abajo:', [NOM[x] for x in d5[1]])

# ---------------- §7 ----------------
n7, m7 = 9, 11
TAB7 = """01 6 8; 04 4 9; 06 5 10; 08 3 7; 12 1 7; 14 0 10; 17 3 4; 18 2 5; 23 2 6; 25 3 10;
27 5 9; 28 0 4; 34 7 8; 35 0 5; 36 1 4; 38 9 10; 46 2 3; 47 1 6; 56 6 9; 57 2 7; 58 1 8; 67 0 8"""
g7 = [frozenset({0, n7 + 0, n7 + 1, n7 + 2})]
for item in TAB7.replace('\n', ' ').split(';'):
    qq, t1, t2 = item.split()
    g7.append(frozenset({int(qq[0]), int(qq[1]), n7 + int(t1), n7 + int(t2)}))
assert len(g7) == 23
rectas7 = revisa_espacio('§7', n7, m7, g7, (0, 22, 0, 1))
p7 = n7 // 2
print('§7 tope de la Proposición E:', p7 * (m7 // 2) + 1, 'C =', 22)
monoQ = [L for L in rectas7 if all(x < n7 for x in L) and len(L) >= 3]
print('§7 rectas de Q con tres o más puntos:', len(monoQ), '(Q es uniforme: G_Q^0 es el símplice completo)')

# Cuadrícula con unidades (j, 6 - j, 0) de G_Q^0 para j = 0..5. Sin unidades de G_T^0.
#   columnas 0, 2, 4: S^5 en las filas 1..10; columnas 1, 3, 5: frente y S^1 al pie;
#   columna 6: terna arriba y S^4; columna 7: frente; columna 8: cinco verticales.
d7 = [[Z] * m7 for _ in range(n7)]
for j in (0, 2, 4):
    for i in range(1, 11):
        d7[j][i] = WA if i % 2 == 1 else W
for j in (1, 3, 5):
    for i in range(1, 9):
        d7[j][i] = A if i % 2 == 1 else Z
    d7[j][9], d7[j][10] = WA, W
d7[6][0], d7[6][1], d7[6][2] = A2, A, Z
for i in range(3, 11):
    d7[6][i] = WA if i % 2 == 1 else W
d7[7][0] = A
for i in range(3, 11):
    d7[7][i] = A if i % 2 == 1 else Z
for i in range(0, 10, 2):
    d7[8][i] = A
print(dibuja(d7))
ms7 = multiconjunto(d7)
print('§7 multiconjunto', {NOM[k]: v for k, v in ms7.items()}, '== M:', ms7 == multiconjunto_M(0, 22, 0, 1))
assert ms7 == multiconjunto_M(0, 22, 0, 1)
f7, u7 = verifica(n7, m7, d7, unidades_q=set(range(0, 7)))
print('§7 fallas con unidades en la cara z = 0:', f7, 'celdas que usan unidad:', u7)
assert not f7
f7b, _ = verifica(n7, m7, d7, unidades_q={n7 - 3})
print('§7 fallas con la sola unidad (n-3,0,0):', f7b)
assert f7b
print('OK espacios')
