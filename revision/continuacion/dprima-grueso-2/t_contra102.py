# Contraejemplo a la Conjetura 10.2: red de 7 clases paralelas de AG(2,7).
# Se reconstruye desde cero y se compara D' propio con el D' del autor (sólo lectura).
import sys, json, itertools
from geo import pg2
from dp2 import dprima, pisos_finos, chequeo_fino
from t_conj import lineas_todas
F, pts, idx, lines = pg2(7)
inf = [i for i, p in enumerate(pts) if p[0] == 0]
af = [i for i, p in enumerate(pts) if p[0] != 0]
pos = {g: i for i, g in enumerate(af)}
falta = int(sys.argv[1]) if len(sys.argv) > 1 else 0
dirs = [d for d in inf if d != inf[falta]]          # 7 de las 8 direcciones
bl = [sorted(pos[g] for g in L if g in pos) for L in lines if L & set(dirs)]
bl = [b for b in bl if len(b) == 7]
L = lineas_todas(49, bl)
m = 49
assert all(sum(1 for y in L if a in y and b in y) == 1 for a, b in itertools.combinations(range(m), 2))
L0 = next(y for y in L if len(y) == 7)
x = m - 7
tam = [len(y) for y in L if y != L0]
bext = sum(1 for y in L if y != L0 and not (y & L0))
print("rectas de 7:", sum(1 for t in tam if t == 7), " de 2:", sum(1 for t in tam if t == 2), " b_ext:", bext)
ch = dprima(m, 7, tam)
fl = pisos_finos(m, 7, ch, orden10=False)
print("pila fina válida:", chequeo_fino(m, 7, tam, fl))
rs = [r for _, r, _, _ in fl]; Us = [U for _, _, U, _ in fl]
v = [min(r, rp) for r, rp in zip(rs, [10 ** 9] + rs[:-1])]
print("cadenas:", ch)
print("r_j:", rs)
print("U_j:", Us)
for u0 in range(1, 9):
    A = sum(min(a, u0) for a in v)
    B = sum(min(u0, i) for i in range(x)); C = u0 * (x // 2)
    print(f"u0={u0}: A={A}  min(B,C,b_ext)={min(B, C, bext)}  {'FALLA' if A < min(B, C, bext) else 'ok'}")
print("pérdida 10.9:", sum(U - a for U, a in zip(Us, v)), " x-1 =", x - 1)
# D' del autor, sólo para comparar
sys.path.insert(0, "../../../avances-2026-11-28/pesos-uno-y-dos"); sys.path.insert(0, "../../../avances-2026-11-28/dprima-grueso")
from dprima import dprime_chains
from g0b import pisos_con_cola
cha, why = dprime_chains(m, 7, [t for t in tam if t >= 3])
print("cadenas del autor iguales:", cha == ch)
for o in (False, True):
    fa = pisos_con_cola(m, 7, cha, orden=o)
    ra = [r for c, r in fa]; va = [min(r, rp) for r, rp in zip(ra, [10 ** 9] + ra[:-1])]
    print("autor orden=%s: A(4)=%d A(5)=%d" % (o, sum(min(a, 4) for a in va), sum(min(a, 5) for a in va)))
