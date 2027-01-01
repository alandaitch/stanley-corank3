# Suma los registros de las partes de una corrida de control_pareja_liviana.
# Ningún humano revisó este programa.
# Uso: python3 suma_pareja_liviana.py PARTE_0.txt PARTE_1.txt ...
# Suma los enteros que están antes de un punto y coma o al final de un renglón.
import re
import sys

CUENTA = re.compile(r'\d+(?=;|$)')
suma = {}
orden = []
for nombre in sys.argv[1:]:
    for renglon in open(nombre):
        renglon = renglon.rstrip('\n')
        if renglon.startswith('exhaustivo') or renglon.startswith('al azar') or not renglon:
            continue
        clave = CUENTA.sub('#', renglon)
        valores = [int(v) for v in CUENTA.findall(renglon)]
        if clave not in suma:
            suma[clave] = [0] * len(valores)
            orden.append(clave)
        suma[clave] = [a + b for a, b in zip(suma[clave], valores)]
fijas = [c for c in orden if not c.startswith('forma:')]
formas = sorted(c for c in orden if c.startswith('forma:'))
print('suma de %d partes' % len(sys.argv[1:]))
for clave in fijas + formas:
    valores = iter(suma[clave])
    print(re.sub('#', lambda _: str(next(valores)), clave))
