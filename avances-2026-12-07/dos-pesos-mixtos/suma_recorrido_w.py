# suma_recorrido_w.py. Suma los registros de control_recorrido_w por combinación.
# Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este programa.
#
# Qué hace. Cada combinación corre en partes. Suma las cuentas de sus partes y da un total.
# Los registros se llaman PREFIJO_LISTA_gG_R.log. Ejemplo: tod_c12_g2_0.log.
# PREFIJO es sep (parejas separadas) o tod (todas). R es la parte, de 0 a 3.
# Acepta el nombre viejo del programa, w616, al comienzo del renglón.
#
# Uso: python3 suma_recorrido_w.py PREFIJO [CARPETA]. Sin CARPETA lee la carpeta corrida.
import glob, re, sys, collections
pre = sys.argv[1]
carpeta = sys.argv[2] if len(sys.argv) > 2 else 'corrida'
tot = collections.Counter(); filas = []
for base in sorted(set(f.rsplit('_', 1)[0] for f in glob.glob('%s/%s_*.log' % (carpeta, pre)))):
    c = collections.Counter(); cab = ''; n = 0; mx = 0
    for f in sorted(glob.glob(base + '_?.log')):
        for l in open(f):
            if not l.startswith(('recorrido_w', 'w616')): continue
            n += 1
            m = re.search(r'c_final=(\d+) g=(\d+) c=(\d+)', l); cab = 'c_final=%s g=%s c=%s' % m.groups()
            for k in ('finales', 'candidatas', 'con continuacion', 'sin continuacion', 'con cadena', 'FALLAS'):
                c[k] += int(re.search(r'[:;] ' + k + r' (\d+)', l).group(1))
            mx = max(mx, int(re.search(r'maximo de continuaciones vistas (\d+)', l).group(1)))
    print('%s: partes %d; %s; candidatas %d; con continuacion %d; sin continuacion %d; con cadena %d; FALLAS %d; maximo de continuaciones vistas %d' % (base.split('/')[-1], n, cab, c['candidatas'], c['con continuacion'], c['sin continuacion'], c['con cadena'], c['FALLAS'], mx))
    tot.update(c)
print('TOTAL %s: candidatas %d; con continuacion %d; sin continuacion %d; con cadena %d; FALLAS %d' % (pre, tot['candidatas'], tot['con continuacion'], tot['sin continuacion'], tot['con cadena'], tot['FALLAS']))
