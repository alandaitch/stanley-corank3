# ¿Es necesaria (C)? Dominio numérico del voraz de F6, sin geometría.
# Datos: u0, a0, x, E (secantes por unidades), F (masa seis). lambda4 = C(x,2)+a0x-E-3F >= 0.
# Cotas geométricas usadas: E <= sum min(u0,i); lambda3 = u0x-2E >= 0; si a0 = 0, F <= C(x,2)/3 (ternas de X).
import json
from math import comb
def voraz(u0, a0, x, E, F):
    R = [x - j + a0 for j in range(1, x + 1)]; s = []; resto = E
    for r in R:
        b = max(0, min(u0, r, u0 + r - 2)); v = min(b, resto); s.append(v); resto -= v
    if resto: return "treses"
    cap = sum((r - v) // 2 for r, v in zip(R, s))
    return "ok" if cap >= F else "cuatros"
if __name__ == '__main__':
  fallas = []; total = 0; sinC = 0
  for x in range(1, 16):
      for a0 in range(0, 4):
          for u0 in range(1 if a0 else 2, 8):
              Emax = min(sum(min(u0, i) for i in range(x)), u0 * x // 2)
              for E in range(Emax + 1):
                  for F in range(0, (comb(x, 2) + a0 * x - E) // 3 + 1):
                      l4 = comb(x, 2) + a0 * x - E - 3 * F
                      # pares (p,y): a0*x = #{p,y} + 2*#{p,y,y'}; F_p <= a0*floor(x/2)
                      total += 1
                      C = F == 0 or l4 + F >= x
                      if not C: sinC += 1
                      r = voraz(u0, a0, x, E, F)
                      if r != "ok": fallas.append((u0, a0, x, E, F, l4, C, r))
  print(json.dumps({"tuplas": total, "sin C": sinC, "fallas": len(fallas), "con C": sum(1 for f in fallas if f[6])}))
  for f in fallas[:15]: print(f)
