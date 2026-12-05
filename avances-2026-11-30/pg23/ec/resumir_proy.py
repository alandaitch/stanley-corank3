# Resume una corrida de proyección: segundos por árbol con 8 procesos y proyección de P12.
import glob, sys
TOTAL, CLASE = 815686, 20160   # órbitas SIN de P12 y órbitas con prefijo 0 10 11
for d in sys.argv[1:]:
    seg, hojas, cl, rs, fallas = [], [], [], [], 0
    for f in sorted(glob.glob(d + '/proy_*.log')):
        for l in open(f):
            v = l.split()
            if v and v[0] == 'orden':
                s = float(v[-1]); seg.append(s); hojas.append(int(v[v.index('hojas') + 1]))
                (cl if v[1:4] == ['0', '10', '11'] else rs).append(s)
            elif l.startswith('SIN CERT'):
                fallas += 1
    seg.sort(); n = len(seg); S = sum(seg)
    reloj = open(d + '/proy_reloj.txt').read().strip()
    est = (CLASE * sum(cl) / len(cl) + (TOTAL - CLASE) * sum(rs) / len(rs)) / 8
    print(f'{d}: arboles {n} fallas {fallas} {reloj} suma {S:.0f} s media {S / n:.4f} mediana {seg[n // 2]:.3f} '
          f'p90 {seg[int(n * .9)]:.3f} p99 {seg[int(n * .99)]:.2f} max {seg[-1]:.1f} hojas_media {sum(hojas) / n:.1f}')
    print(f'   clase 0 10 11: {len(cl)} órbitas, media {sum(cl) / len(cl):.2f} s; resto: {len(rs)}, media {sum(rs) / len(rs):.4f} s')
    print(f'   proyección P12 = {TOTAL} x {S / n:.4f} / 8 = {TOTAL * S / n / 8:.0f} s ({TOTAL * S / n / 8 / 3600:.2f} h); '
          f'estratificada {est:.0f} s ({est / 3600:.2f} h)')
