# Controles negativos de la revisión de TEOREMA_R.md.
# Uso:
#   python3 negativos.py romperF n MMIN MMAX            F con (E) y sin (F), sobre el modelo por punto
#   python3 negativos.py romperF_residuo a.jsonl ...     lo mismo, solo sobre el residuo
#   python3 negativos.py romperE n MMIN MMAX SEG MUESTRA  F con (F) y sin (E)
#   python3 negativos.py mutar CANT SEMILLA              mutaciones de cuadrículas válidas
import sys
import json
import random
from collections import Counter
import numpy as np
import lib_r as L
from lema_e import alcanzables
from control_cuadrados_uno_tres import verificar_patron_uniforme


def F_candidatas(n, m, H, C, V, V3):
    """Todas las F = (c, v, z) con c <= V3, v <= V, con el estado de (F) y de (E)."""
    N = n - 1
    D = L.holgura(n, m, H, C, V, V3)
    out = []
    for c in range(0, min(V3, m // 3) + 1):
        for v in range(0, min(V, (m - 3 * c) // 2) + 1):
            z = m - 3 * c - 2 * v
            T = V3 - c
            okF = L.acc_formula(c, v, z) >= min(m // 3, T)
            O = L.O_dp(N, m, T)
            okE = O < L.INF and D - z >= max(0, O - 2 * H)
            out.append(((c, v, z), okF, okE))
    return out


def vectores(n, m0, m1):
    for m in range(m0, m1 + 1):
        for C in range(1, n * m // 4 + 1):
            for V3 in range(1, (n * m - 4 * C) // 3 + 1):
                for H in range(0, (n * m - 4 * C - 3 * V3) // 2 + 1):
                    for V in range(0, (n * m - 4 * C - 3 * V3 - 2 * H) // 2 + 1):
                        if L.factible(n, m, H, C, V, V3):
                            yield (n, m, H, C, V, V3)


def construir_sin_F(vec, F):
    """Construye con una F que viola (F). Devuelve ('pasa', e) o ('falla', tipos de falla)."""
    n, m, H, C, V, V3 = vec
    soln, solN, via, perfil = L.construir_R(n, m, H, C, V, V3, F)
    d = L.cuadricula(soln)
    fallas = L.verifica(d, n, m, H, C, V, V3, F[0])
    f2, _ = L.lib_seg.verifica(n, m, d, unidades_q=())
    try:
        L.verificar_autor(L.construir2(soln), n, m, H, C, V, V3, soln)
        autor = True
    except AssertionError:
        autor = False
    R = d[n - 2]
    e = len(L.filas_2a(R))
    L.exige((not fallas) == (not f2) == autor, 'verificadores en desacuerdo', vec, F, fallas[:3], f2[:3])
    if not fallas:
        L.exige(e <= L.acc_formula(*F), 'pasa con e > acc', vec, F)
        return 'pasa', e, via
    tipos = sorted(set((x[0], x[1]) for x in fallas))
    L.exige(e > L.acc_formula(*F), 'falla con e <= acc', vec, F, tipos)
    return 'falla', tipos, via


def romperF(lista):
    cnt = Counter()
    tipos = Counter()
    rescatados = []
    ejemplo = None
    for vec in lista:
        cand = F_candidatas(*vec)
        adm = [F for F, a, b in cand if a and b]
        soloE = [F for F, a, b in cand if b and not a]
        if not soloE:
            continue
        cnt['vectores_con_F_soloE'] += 1
        pasa_alguna = False
        for F in soloE:
            r = construir_sin_F(vec, F)
            cnt['F_soloE'] += 1
            cnt[r[0]] += 1
            if r[0] == 'falla':
                for t in r[1]:
                    tipos[t] += 1
                if ejemplo is None:
                    ejemplo = (vec, F, r[1])
            else:
                pasa_alguna = True
        if not adm and pasa_alguna:
            rescatados.append(vec)
    return cnt, tipos, rescatados, ejemplo


def ds_con_F(vec, F, seg):
    """DS′ (modelo lib_seg) con la columna libre fija en F y es = ew = 0."""
    n, m, H, C, V, V3 = vec
    c, v, z = F

    def extra(var):
        return [var['c'][n - 1] == c, var['v'][n - 1] == v, var['z'][n - 1] == z,
                var['gam'][n - 1] == 0, var['es'] == 0, var['ew'] == 0]
    r = L.lib_seg.resuelve_ds(n, m, H, C, V, V3, timeout_ms=seg * 1000, extra=extra)
    if isinstance(r, tuple):
        sol, val = r
        d, f2, usa = L.lib_seg.comprueba_sol(sol, val, vector=(H, C, V, V3))
        L.exige(not f2, 'DS′ con F: verificador', f2[:3])
        return 'sat'
    return r


def romperE(n, m0, m1, seg, muestra):
    cnt = Counter()
    reach = {}
    rng = random.Random(3)
    ejemplos = []
    for vec in vectores(n, m0, m1):
        _, m, H, C, V, V3 = vec
        N = n - 1
        for F, okF, okE in F_candidatas(*vec):
            if not okF or okE:
                continue
            c, v, z = F
            cnt['F_sin_E'] += 1
            A, B, T = 2 * H, 2 * C + V - v, V3 - c
            L.exige(L.empaque(N, m, A, B, T) is None, 'hay empaque sin (E)')
            try:
                L.construir_R(n, m, H, C, V, V3, F)
                L.exige(False, 'la construcción no falló')
            except L.FallaR:
                cnt['construccion_falla'] += 1
            if (N, m) not in reach:
                reach[(N, m)] = alcanzables(N, m)
            R = reach[(N, m)]
            hay = A < R.shape[0] and B < R.shape[1] and T < R.shape[2] and bool(R[A, B, T])
            L.exige(not hay, 'la búsqueda exacta halló empaque', vec, F)
            cnt['busqueda_exacta_sin_empaque'] += 1
            if rng.random() < muestra:
                r = ds_con_F(vec, F, seg)
                cnt['ds_con_F_' + r] += 1
                if r == 'unsat' and len(ejemplos) < 5:
                    ejemplos.append((vec, F))
    return cnt, ejemplos


def mutar(cant, sem):
    """Cuadrículas válidas del Teorema R con dos celdas permutadas. Los verificadores deben coincidir."""
    rng = random.Random(sem)
    cnt = Counter()
    hechos = 0
    while hechos < cant:
        n = rng.choice([5, 7, 9])
        m = rng.randint(4, 9)
        C = rng.randint(1, n * m // 8)
        V3 = rng.randint(1, max(1, (n * m - 4 * C) // 6))
        H = rng.randint(0, 3)
        V = rng.randint(0, 6)
        if L.holgura(n, m, H, C, V, V3) < 0:
            continue
        adm = L.admitidas(n, m, H, C, V, V3)
        if not adm:
            continue
        F = rng.choice(adm)
        soln, solN, via, perfil = L.construir_R(n, m, H, C, V, V3, F, rng)
        d = L.cuadricula(soln)
        L.exige(not L.verifica(d, n, m, H, C, V, V3, F[0]), 'base inválida')
        hechos += 1
        for _ in range(20):
            j1, j2 = rng.randrange(n), rng.randrange(n)
            i1, i2 = rng.randrange(m), rng.randrange(m)
            if d[j1][i1] == d[j2][i2]:
                continue
            e = [col[:] for col in d]
            e[j1][i1], e[j2][i2] = e[j2][i2], e[j1][i1]
            cT = sum(1 for x in e[n - 1] if x == 2)
            f1 = L.verifica(e, n, m, H, C, V, V3, cT)
            f2, _ = L.lib_seg.verifica(n, m, e, unidades_q=())
            cnt['mutaciones'] += 1
            cnt['rechaza_propio' if f1 else 'acepta_propio'] += 1
            L.exige(bool(f1) == bool(f2), 'verificadores en desacuerdo', n, m, (j1, i1), (j2, i2))
            # tercer verificador: el del autor (control_cuadrados_uno_tres), sin la unidad de G_Q^0
            try:
                verificar_patron_uniforme(e, n, m, tuple(3 * b for b in range(cT)), None)
                f3 = (sum(1 for col in e for x in col if x == 2) != V3) or \
                    not all(x != 2 or i % 3 == 0 for i, x in enumerate(e[n - 1])) or \
                    any(e[n - 1][3 * b] != 2 for b in range(cT))
            except AssertionError:
                f3 = True
            if bool(f1) != bool(f3):
                cnt['desacuerdo_autor'] += 1
    return cnt


def main():
    modo = sys.argv[1]
    if modo == 'romperF':
        n, m0, m1 = map(int, sys.argv[2:5])
        cnt, tipos, resc, ej = romperF(vectores(n, m0, m1))
        print('romperF n', n, 'm', m0, '-', m1, dict(cnt))
        print('   tipos de falla', dict(tipos))
        print('   residuo rescatado por una F sin (F):', len(resc), resc[:10])
        print('   ejemplo de falla', ej)
    elif modo == 'romperF_residuo':
        lista = []
        for a in sys.argv[2:]:
            for linea in open(a):
                lista.append(tuple(json.loads(linea)['v']))
        cnt, tipos, resc, ej = romperF(lista)
        print('romperF_residuo', len(lista), 'vectores del residuo', dict(cnt))
        print('   tipos de falla', dict(tipos))
        print('   residuo rescatado por una F sin (F):', len(resc))
        for v in resc:
            print('      RESCATADO', v, 'Delta', L.holgura(*v))
        print('   ejemplo de falla', ej)
    elif modo == 'romperE':
        n, m0, m1, seg = map(int, sys.argv[2:6])
        muestra = float(sys.argv[6])
        cnt, ej = romperE(n, m0, m1, seg, muestra)
        print('romperE n', n, 'm', m0, '-', m1, dict(cnt))
        print('   ejemplos con DS′ insatisfacible para esa F:', ej)
    elif modo == 'mutar':
        cant, sem = int(sys.argv[2]), int(sys.argv[3])
        print('mutar', dict(mutar(cant, sem)))


if __name__ == '__main__':
    main()
