"""T2 y T3 en órdenes 8 y 9 (cuerpos no primos), peso a = 2."""
import rev_base as B
import t2_torres as T

for q in (8, 9):
    n, R = B.plano_proyectivo(q)
    m, RA = B.plano_afin(q)
    rayos, _ = B.datos(m, RA, 0)
    print("AG(2,%d) T2" % q, T.probar(m, RA, 0, [len(r) for r in rayos], T.asign_T2(q), (2,)), flush=True)
    mX, RX = B.restringir(R, list(range(1, n)))
    rayos, _ = B.datos(mX, RX, 0)
    gs = sorted((len(r) for r in rayos), reverse=True)
    print("PG(2,%d)-x T3" % q, T.probar(mX, RX, 0, gs, T.asign_T3(q), (2,)), flush=True)
