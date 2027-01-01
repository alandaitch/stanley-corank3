# Busca y muestra ejemplos de cada rasgo de la construcción propia.
# Uso: python3 ejemplos.py
import os
import sys
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from lib_pmas import construir_y_verificar, construir, dibuja, conteos  # noqa: E402
from recorrido import perfiles  # noqa: E402

RASGOS = {
    'doble_falla': lambda ev: ev['doble_falla'] > 0,
    'G_TC_y_fusion': lambda ev: ev['G_TC'] > 0 and any(k.startswith('F_') for k in ev),
    'G_T3_U_y_fusion': lambda ev: ev['G_T3_U'] > 0,
    'G_T2_W': lambda ev: ev['G_T2_W'] > 0,
    'G_con_aceptante': lambda ev: ev['G_con_aceptante'] > 0 and ev['colgante_soltado'] == 0,
    'M1': lambda ev: ev['M1'] > 0,
    'F_PP': lambda ev: ev['F_PP'] > 0,
    'P_ultimo_soltado': lambda ev: ev['soltar_ultima'] > 0,
}


def main():
    import random
    hallados = {}
    for n, mmax in ((4, 8), (6, 5)):
        for m in range(3, mmax + 1):
            for pts in perfiles(n, m):
                faltan = [r for r in RASGOS if r not in hallados]
                if not faltan:
                    break
                sol, d, ev = construir_y_verificar(n, m, pts)
                for r in faltan:
                    if RASGOS[r](ev):
                        hallados[r] = (n, m, pts, sol, d, ev)
    # lo que falte: perfiles sesgados al azar con elecciones al azar
    r2 = random.Random(5)
    for it in range(300000):
        faltan = [r for r in RASGOS if r not in hallados]
        if not faltan:
            break
        n = r2.choice((4, 6, 8))
        m = r2.randint(4, 12)
        pts = []
        for _ in range(n):
            while True:
                k = r2.randint(0, m // 2)
                if r2.random() < 0.7:
                    h = v = 0
                else:
                    h = r2.randint(0, m); v = r2.randint(0, 1)
                if k + h > n - 1 or h + 2 * k + 2 * v > m:
                    continue
                pts.append((k, h, v, (m - h - 2 * k - 2 * v) // 3))
                break
        if sum(q[0] for q in pts) % 2 or sum(q[1] for q in pts) % 2 or sum(q[1] + q[2] for q in pts) == 0:
            continue
        sol, d, ev = construir_y_verificar(n, m, pts, rng=random.Random(it), parejas='azar',
                                           eleccion='azar', empates='azar')
        for r in faltan:
            if RASGOS[r](ev):
                hallados[r] = (n, m, pts, sol, d, ev)
    for r, (n, m, pts, sol, d, ev) in hallados.items():
        H, C, V, V3 = conteos(sol)
        print('== %s: n=%d m=%d puntos %s' % (r, n, m, pts))
        print('   (H, C, V, V3) = (%d, %d, %d, %d)' % (H, C, V, V3))
        print('   eventos', {k: v for k, v in ev.items() if not k.startswith('tipo_') and k != 'par_regular'})
        print('   tipos finales', {k[5:]: v for k, v in ev.items() if k.startswith('tipo_')})
        print('   s %s h %s t %s g %s' % (sol['s'], sol['h'], sol['t'], sol['g']))
        print('   c %s v %s z %s gam %s' % (sol['c'], sol['v'], sol['z'], sol['gam']))
        print('\n'.join('   ' + fila for fila in dibuja(d).splitlines()))
    print('no hallados:', [r for r in RASGOS if r not in hallados])


if __name__ == '__main__':
    main()
