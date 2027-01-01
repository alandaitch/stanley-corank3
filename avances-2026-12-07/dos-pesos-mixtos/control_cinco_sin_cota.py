"""Control de la tabla de CINCO_TIPOS_SIN_COTA. Ningún humano revisó este texto."""
from pathlib import Path

assert __debug__
tabla = Path(__file__).with_name("CINCO_TIPOS_SIN_COTA.md")
filas = tabla.read_text().split("~~~text\n")[1].split("~~~")[0].splitlines()[1:]
pedidas = {(p, q, l) for l in (1, 2, 3) for p in (l+1, l+2)
           for q in ((1, 2, 3) if l == 1 else (l, l+1))}
letras = dict(B=(1, 0), C=(0, 1), L=(2, 0), S=(0, 2), X=(1, 1))


def cortes(palabra, abrir=False):
    if abrir:
        palabra = palabra.replace("L", "BB").replace("S", "CC")
    i = j = 0
    yield i, j
    for letra in palabra:
        u, v = letras[letra]
        i += u
        j += v
        yield i, j


def ventana(vieja, nueva):
    for u, v in cortes(nueva, True):
        assert any(i-u in (0, 1) and i+j-u-v in (0, 1)
                   for i, j in cortes(vieja)), (vieja, nueva, u, v)


pasos = 0
for linea in filas:
    p, q, l, dos, uno, cero, salida = linea.split()
    p, q, l = map(int, (p, q, l))
    pedidas.remove((p, q, l))
    assert (dos == "-") == (q == 1)
    listas = [cero, uno] + ([dos] if q >= 2 else [])
    for e, palabra in enumerate(listas):
        assert list(cortes(palabra))[-1] == (p, q)
        assert palabra.count("X") == e
        assert palabra.count("L") == (p-e)//2
        assert palabra.count("S") == (q-e)//2
        for destino in listas[:e+1]:
            ventana(palabra, destino)
            pasos += 1
    assert list(cortes(salida))[-1] == (p-1, q)
    if (p, q, l) == (2, 2, 1):
        assert salida == "CX"
    else:
        assert salida == "X"*l + "C"*(q-l) + "B"*(p-1-l)
    ventana(cero, salida)
    pasos += 1
assert not pedidas
print("Filas", len(filas), "ventanas", pasos)
