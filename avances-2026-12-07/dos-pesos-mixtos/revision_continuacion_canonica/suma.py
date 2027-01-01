# Suma las dos partes de exh 4 y compara la tabla con el registro del autor. Se corrio al final de la revision.
import re, os
d = os.path.dirname(os.path.abspath(__file__)); L = open(os.path.join(d, 'lemas.log')).read().split('\nlemas ')
def bloque(o): return next(b for b in L if b.startswith(o + '\n'))
tab = lambda b: {k: int(v) for k, v in re.findall(r'([M-][A-][K-][Q-])=(\d+)', b[b.index('tabla M1'):b.index('\n', b.index('tabla M1'))])}
A = open(os.path.join(d, '..', 'continuacion_canonica.log')).read()
def autor(ini, fin): t = A[A.index(ini):A.index(fin)]; return {k: int(v) for k, v in re.findall(r'tabla: (\S{4}): (\d+)', t)}
p, q = bloque('exh 4 2 0'), bloque('exh 4 2 1'); a, b = tab(p), tab(q); s = {k: a.get(k, 0) + b.get(k, 0) for k in set(a) | set(b)}
for k in (1, 2, 3): print('exh %d: tabla igual a la del autor: %s' % (k, tab(bloque('exh %d' % k)) == autor('exh %d\n' % k, 'exh %d' % (k + 1))))
print('exh 4: tabla igual a la del autor: %s; situaciones R=%d' % (s == autor('exh 4 P', 'azar 5'), sum(s.values())))
def campo(r): return [int(re.search(r, x).group(1)) for x in (p, q)]
for n, r in (('continuaciones', r' continuaciones=(\d+)'), ('M casos', r' M: casos=(\d+)'), ('M parejas', r' M: casos=.*?\) parejas=(\d+)'), ("M' casos", r"M': casos=(\d+)"), ('S0', r'S0=(\d+)'), ('A casos', r' A: casos=(\d+)'), ('A parejas', r' A: casos=.*?\) parejas=(\d+)'), ('A1 sin A2, parejas anteriores', r'A1 sin A2 parejas anteriores=(\d+)'), ('A2 sin A1, no partibles', r'A2 sin A1 parejas=\d+ no_partibles=(\d+)'), ('KP.K1.H', r'KP\.K1\.H=(\d+)'), ('AII.K1.H', r'AII\.K1\.H=(\d+)'), ('R1', r' R1=(\d+)'), ('R2', r' R2=(\d+)'), ('R3', r' R3=(\d+)'), ('las tres', r'las tres=(\d+)'), ('R1, R2 y sin K1 completa', r'sin K1 completa=(\d+)'), ('sit. R con A1 y A2', r'; M=\d+ A=(\d+)'), ('sit. R sin A1', r'    sin A1=(\d+)'), ('escapan de M, A con A1, K1', r' escapan=(\d+)'), ('  de esas, Lema L', r'x=b1: (\d+)'), ('  de esas, puente y Lema A', r'puente II y Lema A: (\d+)'), ('---- con Lema L', r'cubre el Lema L=(\d+)'), ('---- con las dos partibles', r'las dos parejas partibles=(\d+)')):
    print('  exh 4, %s: %d' % (n, sum(campo(r))))
v = sum(x for k, x in s.items() if k[1] == 'A'); print('  exh 4, valen (A2) sin mirar (A1): %d; de esas sin (A1): %d' % (v, v - sum(campo(r'; M=\d+ A=(\d+)'))))
