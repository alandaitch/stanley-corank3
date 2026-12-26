# Resume la comparación arbol_pg contra arbol_ec: hojas, profundidad y segundos por árbol.
import glob, statistics, sys
for N in (12, 13):
    for prog in ('pg', 'ec'):
        hojas, prof, seg, casos = [], [], 0.0, 0
        for f in sorted(glob.glob(f'cmp_{prog}{N}_*.log')):
            for l in open(f):
                v = l.split()
                if v and v[0] == 'orden':
                    hojas.append(int(v[v.index('hojas') + 1])); prof.append(int(v[v.index('profundidad') + 1]))
                elif v and v[0] == 'N':
                    casos += int(v[v.index('casos') + 1]); seg += float(v[-1])
        if hojas:
            print(f'P{N} {prog}: arboles {len(hojas)} (casos {casos}) hojas {sum(hojas)} media {statistics.mean(hojas):.1f} '
                  f'mediana {statistics.median(hojas):.0f} max {max(hojas)} prof_max {max(prof)} seg {seg:.1f} '
                  f'seg_por_arbol {seg / max(1, casos):.2f}')
