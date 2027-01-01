"""Reconstrucción de ideales con pesos concretos. Ningún humano revisó este texto."""
from collections import Counter
from math import comb
from pathlib import Path
import sys


def histograma(puntos, puras, w):
    """Usa solo datos de incidencia. Una entrada de puntos es (peso, ternas, pares)."""
    d = sum(a for a, _, _ in puntos)
    m = d + 9*w
    lineas = Counter({d: 1})
    correcciones = Counter()
    incidencias_q = 0
    pares_q = 0
    for a, t, b in puntos:
        u = 9 - 3*t - 2*b
        assert u >= 0
        for s, cantidad in ((1, u), (2, b), (3, t)):
            lineas[a+s*w] += cantidad
            correcciones[a] += cantidad
            incidencias_q += s*cantidad
            pares_q += comb(s, 2)*cantidad
    for s in puras:
        lineas[s*w] += 1
        incidencias_q += s
        pares_q += comb(s, 2)
    assert pares_q == 36
    correcciones[w] += incidencias_q - 9
    # Los complementos de independientes generan. Se descuentan los
    # contenidos en rectas y se reintegra el sobreconteo de cada punto.
    h = [0]*(m-2)
    for i in range(3, m+1):
        f = comb(m, i)
        f -= sum(n*comb(b, i) for b, n in lineas.items())
        f += sum(n*comb(b, i) for b, n in correcciones.items())
        for k in range(i-2):
            h[m-i+k] += (-1)**k * f * comb(i-3, k)
    return h


def controlar(linea, lateral):
    w = 2 if lateral else 1
    columnas, centros, libres = [], [], Counter()
    for texto in linea.split():
        datos = [0] + list(map(int, texto.lstrip('+')))
        assert len(datos)==9
        a = 0
        if texto.startswith('+'):
            a = (1, 2, 3)[len(centros)%3]
            t = datos.count(2)
            b = datos.count(1)-t
            assert max(datos)<=2 and b>=0 and t+b>=2
            centros.append((a, t, b))
        else:
            libres.update(x for x in datos if x)
        columnas.append([a+w*x for x in datos])
    assert max(libres, default=0) <= 4
    puras = []
    pivotes = [(1, 1), (1, 2)] if lateral else []
    for s in range(2, 6):
        cantidad = libres[s-1]-libres[s]
        assert cantidad >= 0
        if lateral and s <= 3:
            for _ in range(cantidad):
                pivotes.append((s, 1+len(pivotes)%2))
        else:
            puras.extend([s]*cantidad)
    puntos = centros + [(a, int(s==3), int(s==2)) for s,a in pivotes]
    esperado = histograma(puntos, puras, w)
    m = len(esperado)+2
    # Coordenadas de 0 a m-1. El eje y es contiguo.
    paso = m*m
    ideal = bytearray(m**3)

    def franja(x, z, altura):
        assert 0<=x<m and 0<=z<m and 0<altura<m
        i = x*paso+z*m
        assert not ideal[i]
        ideal[i:i+altura] = b'\1'*altura

    inicio = 0
    d = m-9*w
    for s,a in pivotes:
        d -= a
        for x in range(inicio, inicio+a):
            for z in range(9*w):
                corte = max(s, z//w+1)*w
                franja(x,z,d+9*w-corte)
        inicio += a
    for r in range(8,-1,-1):
        partes = [c[r] for c in columnas if c[r]]
        total = sum(partes)
        assert total==d+r*w and len(partes)>=2
        corte = 0
        for parte in partes[:-1]:
            corte += parte
            for x in range(inicio+corte-parte, inicio+corte):
                for z in range((8-r)*w, (9-r)*w):
                    franja(x,z,total-corte)

    hallado = [0]*(m-2)
    for x in range(m):
        for z in range(m):
            i = x*paso + z*m
            y = 0
            while ideal[i]:
                assert not x or ideal[i-paso]
                assert not z or ideal[i-m]
                assert not y or ideal[i-1]
                grado = x+y+z
                assert grado<=m-3
                if not (ideal[i+paso] or ideal[i+m] or ideal[i+1]):
                    assert grado==m-3
                hallado[grado] += 1
                y += 1
                i += 1
    assert hallado==esperado and sum(hallado)==ideal.count(1)
    return Counter(ideales=1, monomios=sum(hallado), maximales=hallado[-1],
                   unitarios=sum(s==1 for s,_ in pivotes),
                   pares=sum(s==2 for s,_ in pivotes),
                   ternas=sum(s==3 for s,_ in pivotes))


def main():
    if not __debug__:
        raise RuntimeError('Se requiere Python sin -O')
    ruta = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('columnas_nueve.txt')
    tablas = ruta.read_text().splitlines()
    assert len(tablas)==2676
    for lateral in (False, True):
        cuenta = Counter()
        for numero, linea in enumerate(tablas, 1):
            try:
                cuenta.update(controlar(linea, lateral))
            except Exception as exc:
                raise ValueError(f'Tabla {numero}, lateral={lateral}') from exc
        print('Con pared lateral' if lateral else 'Núcleos', dict(cuenta), flush=True)
    print('Cierre por divisores, pureza e histograma formal verificados.')


if __name__=='__main__':
    main()
