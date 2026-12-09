"""Tarea 3: residuo de R y R′ en el modelo por punto. ¿Cumple R-es o R-ew?

Uso: python3 residuo.py n MMIN MMAX
Recorre C >= 1, V3 >= 1, H >= 0, V >= 0 con holgura >= 0.
- Hipótesis R: reduccion_r.hipotesis sobre reduccion_r.admitidas (caja negra).
- Hipótesis R′: r_prima.candidatas, solo con m impar (caja negra).
- Cruza las dos con la implementación propia de lib_es.
- Modelo por punto: barrido.factible, solo en los vectores sin R ni R′.
Clases: saturado (m impar y C >= p*mu - 1), si no holgura <= 1, si no otro.
Para cada vector cubierto construye y verifica toda (F, Z*) admitida, en las versiones A y B de todos.py.
Mide además el efecto de quitar las dos partes de (P*).
"""
import sys
import time
from collections import Counter
import lib_es as L
import reduccion_r as RR
import r_prima as RP
from barrido import factible
from todos import construir_B


def main(n, m0, m1):
    t0 = time.time()
    p = (n - 1) // 2
    total = Counter()
    for m in range(m0, m1 + 1):
        mu = (m - 1) // 2
        cache = L.Resto()
        est = Counter()
        lineas = []
        for (H, C, V, V3) in L.vectores(n, m, Vmin3=1):
            D = L.holgura(n, m, H, C, V, V3)
            est['vectores con holgura >= 0'] += 1
            hR = any(RR.hipotesis(n, m, H, C, V, V3, F) for F in RR.admitidas(m, V, V3))
            hRp = bool(RP.candidatas(n, m, H, C, V, V3)) if m % 2 == 1 else False
            if hR != L.hipotesis_R(n, m, H, C, V, V3):
                est['DISCREPA R'] += 1
                lineas.append(('DISCREPA R', (n, m, H, C, V, V3)))
            if hRp != L.hipotesis_R_prima(n, m, H, C, V, V3):
                est['DISCREPA R′'] += 1
                lineas.append(('DISCREPA R′', (n, m, H, C, V, V3)))
            if hR or hRp:
                continue
            if not factible(n, m, H, C, V, V3):
                continue
            est['residuo'] += 1
            sat = m % 2 == 1 and C >= p * mu - 1
            clase = 'saturado' if sat else ('holgura<=1' if D <= 1 else 'otro')
            ces = L.candidatos(n, m, H, C, V, V3, 'es')
            cew = L.candidatos(n, m, H, C, V, V3, 'ew')
            if ces:
                est['R-es'] += 1
            if cew:
                est['R-ew'] += 1
            if ces or cew:
                est['cubre ' + clase] += 1
                for modo, cs in (('es', ces), ('ew', cew)):
                    rng = L.semilla(n, m, H, C, V, V3, modo)
                    for F, Zs in cs:
                        try:
                            rama = L.construir(n, m, H, C, V, V3, F, Zs, modo, cache)
                            est['A ' + modo + ' ' + rama] += 1
                        except (L.Falla, AssertionError) as e:
                            est['FALLA A ' + modo] += 1
                            lineas.append(('FALLA A', modo, (n, m, H, C, V, V3), F, Zs, repr(e)[:160]))
                        try:
                            construir_B(n, m, H, C, V, V3, F, Zs, modo, cache, rng)
                            est['B ' + modo] += 1
                        except (L.Falla, AssertionError) as e:
                            est['FALLA B ' + modo] += 1
                            lineas.append(('FALLA B', modo, (n, m, H, C, V, V3), F, Zs, repr(e)[:160]))
                lineas.append(('cubierto', clase, (n, m, H, C, V, V3), 'D', D,
                               'R-es' if ces else '-', 'R-ew' if cew else '-'))
                continue
            est['queda ' + clase] += 1
            extra = []
            for nombre, rel in (('sin P*C', {'P*C'}), ('sin P*5', {'P*5'}), ('sin P*', {'P*C', 'P*5'})):
                if L.candidatos(n, m, H, C, V, V3, 'es', rel) or L.candidatos(n, m, H, C, V, V3, 'ew', rel):
                    est['queda ' + clase + ', cubre ' + nombre] += 1
                    extra.append(nombre)
            lineas.append(('queda', clase, (n, m, H, C, V, V3), 'D', D, *extra))
        print('n', n, 'm', m, dict(sorted(est.items())), 'seg', round(time.time() - t0), flush=True)
        for li in lineas:
            print('   ', *li, flush=True)
        total.update(est)
    print('TOTAL n', n, 'm', m0, 'a', m1, dict(sorted(total.items())), flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
