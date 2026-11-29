"""Controla en el catálogo (hasta 10 puntos): lema 4.2, y que las hipótesis de D1 y D2
implican las cuatro propiedades del lema 1 de INF en la variante que usan. También la cota b_1 >= kG/(l*-1)."""
from math import comb
from p1_core import *
from p1_dprima import lemma1_props, Rvals, betas
seen = set(); bad = []; nD1 = nD2 = n42 = 0
for n in range(4, 11):
    for big in load_catalog(n):
        lines = full_lines(n, big)
        for p in range(n):
            Q = [x for x in range(n) if x != p]
            if not is_rank3(Q, lines): continue
            rays, ext = profile(n, lines, p)
            gs = sorted(len(r) for r in rays); es = sorted(len(L) for L in ext)
            key = (tuple(gs), tuple(es))
            if key in seen: continue
            seen.add(key)
            W = sum(gs); G = gs[-1]; gp = gs[-2]; k = W - G; ls = max(es)
            sec = [l - 1 for l in es if l >= 3]
            # lema 4.2: (1) con k = W-G para todas las exteriores >=3
            if sec:
                J = max(sec) - 1; R = Rvals(sec, J)
                for i in range(1, J + 1):
                    B = sum(1 for m in sec if m >= i + 1)
                    if R[i] - k > comb(B, 2) - i * B: bad.append(('4.2', key, i))
                n42 += 1
            b1 = len(es)
            if ls >= 2 and b1 * (ls - 1) < k * G: bad.append(('6.1', key))
            # D1
            if 2 * G >= (ls - 1) * (2 * gp - 1) + 2 * comb(ls - 1, 2) and G >= gp + ls - 1:
                nD1 += 1
                K0 = G - gp + 1
                ok, J, b, det = lemma1_props(K0, k, sec)
                if not ok: bad.append(('D1', key, det))
            # D2
            kp = k - ls + 1
            if kp >= comb(ls, 2) and b1 >= k * (G - 1) - sum(comb(g, 2) for g in gs[:-1]) + kp // 2 + comb(ls - 1, 2) + 1:
                nD2 += 1
                rest = sorted(es); rest.remove(ls)
                ok, J, b, det = lemma1_props(ls, kp, [l - 1 for l in rest if l >= 3])
                if not ok: bad.append(('D2', key, det))
print('perfiles', len(seen), 'con secundarias', n42, 'D1', nD1, 'D2', nD2, 'fallas', len(bad))
for x in bad[:10]: print(x)
