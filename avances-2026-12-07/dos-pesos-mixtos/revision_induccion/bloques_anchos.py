"""Cuenta los vectores de la base que no se descomponen con anchos acotados.

Importa segmentos/bloques.py y cambia en memoria sus anchos máximos: KG para los
bloques genéricos y KF para el final. No cambia el archivo del autor.
No corre la DP exacta: cuenta los vectores sin descomposición.
Las cuadrículas por bloques siguen pasando por induccion.controla.
Controla la frase de INDUCCION, §4, sobre los anchos hasta 3.

Uso: python3 bloques_anchos.py KG KF m [m ...]
"""
import contextlib
import io
import os
import re
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos'))
import bloques as bl  # noqa: E402
import induccion as ind  # noqa: E402

OMITIDO = object()


def main(kg, kf, ms):
    bl.KG, bl.KF = kg, kf
    control = ind.controla
    ind.controla = lambda v, f: True if f is OMITIDO else control(v, f)
    ind.dp_capas = lambda *a: None
    ind.testigo = lambda *a: OMITIDO
    for m in ms:
        t0 = time.time()
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            bl.modo_base(m)
        sin, anchos = {}, {}
        for linea in buf.getvalue().splitlines():
            g = re.match(r'DP exacta \((\d+), ', linea)
            if g:
                sin[int(g.group(1))] = sin.get(int(g.group(1)), 0) + 1
            g = re.match(r'bloques m=\d+ n=\d+: .*anchos del final (\{.*\})', linea)
            if g:
                for k, x in eval(g.group(1)).items():
                    anchos[k] = anchos.get(k, 0) + x
        print(f'KG={kg} KF={kf} m={m}: {sum(sin.values())} vectores sin descomponer, por n {sin}; '
              f'anchos del final {dict(sorted(anchos.items()))} ({time.time() - t0:.0f} s)', flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), [int(x) for x in sys.argv[3:]])
