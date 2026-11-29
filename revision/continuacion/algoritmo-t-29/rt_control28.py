# Control del Lema 27 y del Lema 28 con datos numericos del Lema 23 (generador propio).
# Uso: python3 rt_control28.py semilla segundos modo
#  modo 'azar': datos al azar; modo 'borde': demandas altas, cerca de la falla.
import sys, os, random, time
from math import comb, isqrt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rt_lib import primera_ronda, Bpp, check_chains

def T_instr(k, filas, nu, Z):
    libres = sorted(filas, reverse=True)
    nu = list(nu)
    nu0 = nu[0]
    p = len(nu)
    reservas = []
    rondas = []
    cad = []
    while True:
        if p == 0 or all(x == 0 for x in nu[:p]):
            return dict(ok=True, rondas=rondas, cad=cad)
        if len(libres) < p + 1:
            return dict(ok=False, kind='filas', rondas=rondas, libres=libres, nu=nu[:p], p=p, reservas=reservas, cad=cad)
        f = libres
        u = [min(k, f[p] + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q] >= u[q + 1]:
            q += 1
        r = dict(p=p, q=q, u1=u[1], u0u1=0, charge=0, free=len(libres), pay1=0)
        c = []
        if q > 0:
            r['u0u1'] = u[0] - u[1]
            r['charge'] += sum(f[i] - u[i] for i in range(q + 1))
            r['pay1'] = u[1]
            for i in range(1, q + 1):
                nu[i - 1] -= u[i]
                c.append(u[i])
            libres = f[q + 1:]
        for i in range(q + 1, p + 1):
            rho = nu[i - 1]
            if rho > 0:
                for _ in range(2 if i == 1 else 1):
                    cands = [x for x in libres if x >= rho]
                    if not cands:
                        rondas.append(r)
                        return dict(ok=False, kind='salida', rondas=rondas, cad=cad)
                    w = min(cands)
                    libres.remove(w)
                    reservas.append(w)
                    r['charge'] += w - rho
                c.append(rho)
                nu[i - 1] = 0
        if c:
            cad.append(c)
        rondas.append(r)
        p = q

def gen(rng, modo):
    k = rng.randint(3, 40)
    hmax = k - 2
    h = rng.randint(0, min(hmax, k // 2))
    Jmax = k - h - 1
    if Jmax < 1:
        return None
    J = rng.randint(1, min(Jmax, 10))
    Z = sorted(rng.sample(range(1, k), h)) if h else []
    r = rng.randint(1, max(1, J + 3)) if rng.random() < 0.7 else rng.randint(1, 3)
    filas = [k] * r + [x for x in range(1, k) if x not in Z]
    filas.sort(reverse=True)
    if len(filas) < J + 1:
        return None
    if any(filas[j] < k - j for j in range(J + 1)):
        return None  # (N2)
    # demandas: de J hacia 1
    nu = [0] * (J + 2)
    top = k * (2 if modo == 'borde' else 1) + rng.randint(0, 3 * k)
    nu[J] = rng.randint(1, max(1, k // (1 if modo == 'borde' else 2)))
    for i in range(J - 1, 0, -1):
        b = rng.choice([1, 1, 2, 3, rng.randint(1, k), rng.randint(1, 3 * k)])
        nu[i] = nu[i + 1] + b
    nu = nu[1:J + 1]
    # (N3)
    for i in range(2, J + 1):
        beta = nu[i - 2] - nu[i - 1]
        if not any(nu[i - 1] - k <= comb(v, 2) - i * v for v in range(1, beta + 1)):
            return None
    area = sum(filas)
    e = area - (2 * nu[0] + sum(nu[1:]))
    return k, r, Z, h, J, filas, nu, e

def main():
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); modo = sys.argv[3]
    rng = random.Random(seed)
    t0 = time.time()
    st = dict(datos=0, conB=0, conB_falla=0, borde=0, fallas=0, sub_viol=0, l27_viol=0, chain_bad=0, falla_salida=0, min_margen_falla=None)
    ejemplos = []
    while time.time() - t0 < secs:
        d = gen(rng, modo)
        if d is None:
            continue
        k, r, Z, h, J, filas, nu, e = d
        st['datos'] += 1
        q1, W1, delta = primera_ronda(k, filas, nu)
        if W1 is None:
            continue
        okB, pide = Bpp(k, h, J, nu, e, q1, W1, delta)
        res = T_instr(k, filas, nu, Z)
        R = res['rondas']
        # Lema 27 en cada prefijo de rondas
        C = [x for x in R if x['q'] > 0 and x['u1'] < k]
        # en cada ronda s, las rondas de C anteriores
        for tt in range(len(R) + 1):
            Cs = [x for x in R[:tt] if x['q'] > 0 and x['u1'] < k]
            if len(Cs) ** 2 > sum(x['u1'] for x in Cs):
                st['l27_viol'] += 1
                break
        if res['ok']:
            ok, msg = check_chains(k, [None] * 0 or Hs_from(filas, k), res['cad'], nu)
            if not ok:
                st['chain_bad'] += 1
        if okB:
            st['conB'] += 1
            if pide is not None and e - pide <= 3:
                st['borde'] += 1
            if not res['ok']:
                st['conB_falla'] += 1
                ejemplos.append((k, r, Z, nu, e, q1, W1, delta, pide))
        if not res['ok']:
            st['fallas'] += 1
            if res['kind'] == 'salida':
                st['falla_salida'] += 1
                continue
            if pide is not None:
                mg = e - pide
                st['min_margen_falla'] = mg if st['min_margen_falla'] is None else max(st['min_margen_falla'], mg)
            # subafirmaciones de la prueba del Lema 28 en el estado de falla (t >= 2)
            if q1 >= 1 and len(R) >= 1:
                p = res['p']; libres = res['libres']; nuf = res['nu']
                m = len(libres)
                U = sum(x['u0u1'] for x in R)
                Cn = len([x for x in R if x['q'] > 0 and x['u1'] < k])
                rad = nu[0] - 1 - (k if delta == 0 else 0)
                kap = min(k // 2, isqrt(rad)) if rad >= 0 else -1
                D2 = sum(x['charge'] for x in R[1:])
                holes_res = list(Z) + res['reservas']
                X = sum(sum(1 for y in holes_res if y < fr) for fr in libres)
                v = []
                if not (nuf[0] > 0): v.append('nivel1')
                if U > Cn: v.append('U>|C|')
                if Cn > kap: v.append('|C|>kappa')
                if D2 + X > q1 * (h + J - q1) + comb(q1, 2) - comb(p, 2): v.append('D2+X')
                if any(x == k for x in libres): v.append('fila k libre')
                if sum(libres) != comb(m + 1, 2) + X: v.append('area')
                if v:
                    st['sub_viol'] += 1
                    if len(ejemplos) < 30:
                        ejemplos.append(('sub', v, k, r, Z, nu, e))
    print(modo, seed, st)
    for x in ejemplos[:10]:
        print("  ej", x)

def Hs_from(filas, k):
    # H_s = #filas de longitud >= s
    return [sum(1 for x in filas if x >= s) for s in range(1, k + 1)]

if __name__ == '__main__':
    main()
