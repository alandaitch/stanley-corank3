"""Controles negativos: el verificador debe rechazar construcciones alteradas."""
import rev_base as B
import t2_torres as T
import t1_lemaP as P

# 1. Teorema T con una altura de menos en AG(2,4)
m, R = B.plano_afin(4)
rayos, ext = B.datos(m, R, 0)
gs = [len(r) for r in rayos]
b = B.bw_de([len(L) for L in ext])
h = B.h_N(m, R, [2] + [1] * (m - 1))
I, _ = B.ideal_T(gs, b, T.asign_T2(4), 2)
print("AG(2,4) correcto:", B.verificar(I, h), "tamaño", len(I), "suma h", sum(h))
b2 = dict(b)
b2[2] -= 1
I2, _ = B.ideal_T(gs, b2, T.asign_T2(4), 2)
print("AG(2,4) con b_2 - 1:", B.verificar(I2, h))

# 2. PG(2,7): tamaño del ideal contra suma de h
n, R7 = B.plano_proyectivo(7)
rayos, ext = B.datos(n, R7, 0)
gs = [len(r) for r in rayos]
b = B.bw_de([len(L) for L in ext])
h = B.h_N(n, R7, [3] + [1] * (n - 1))
I, _ = B.ideal_T(gs, b, T.asign_T1(gs, [len(L) for L in ext]), 3)
print("PG(2,7) a=3:", B.verificar(I, h), "tamaño", len(I), "suma h", sum(h), "grado", len(h) - 1)

# 3. Lema P con una pared que no cumple la ventana
m, R = B.plano_afin(3)
orden, Wk, pila, _ = P.buscar_I1(m, R, 0)
print("AG(2,3) pila:", orden, Wk, pila)
h = B.h_N(m, R, [2] + [1] * (m - 1))
print("  correcto:", B.verificar(B.ideal_lema_P(orden, pila, 2), h))
otra = [1] * len(orden)
otra[0] = sum(orden) - len(orden) + 1
print("  pared", otra, ":", B.verificar(B.ideal_lema_P(otra, pila, 2), h))
pila2 = [list(c) for c in pila]
pila2[-1] = pila2[-1][::-1]
print("  último piso invertido:", B.verificar(B.ideal_lema_P(orden, pila2, 2), h))
