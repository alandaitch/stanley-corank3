# Auditoria de la Hipotesis U. Compara la lista del auditor con las del autor.
# Uso, desde la carpeta dos-pesos-mixtos:
#   python3 -I auditoria_hipotesis_u/comparar.py auditoria_hipotesis_u/minimos_k0a5.log
import sys

def palabras_auditor(ruta):
    sin, una, otras = set(), set(), set()
    for l in open(ruta):
        if not l.startswith("minima "):
            continue
        cab, pal = l.rstrip("\n").split(": ", 1)
        np = int(cab.split("parejas=")[1].split()[0])
        (sin if np == 0 else una if np == 1 else otras).add(pal)
    return sin, una, otras

def palabras_autor():
    una = set(l.rstrip("\n").split(": ", 1)[1] for l in open("casos_minimos_una_pareja.txt") if l.strip())
    sin = set(l.rstrip("\n").split(": ", 1)[1] for l in open("cota_sin_parejas.log") if l.startswith("  minima"))
    return sin, una

s, u, o = palabras_auditor(sys.argv[1])
s2, u2 = palabras_autor()
print("auditor: sin parejas %d, una pareja %d, dos o mas %d" % (len(s), len(u), len(o)))
print("autor:   sin parejas %d (cota_sin_parejas.log), una pareja %d (casos_minimos_una_pareja.txt)" % (len(s2), len(u2)))
print("sin parejas: iguales" if s == s2 else "sin parejas: DIFIEREN %s %s" % (sorted(s - s2)[:5], sorted(s2 - s)[:5]))
print("una pareja: iguales" if u == u2 else "una pareja: DIFIEREN %s %s" % (sorted(u - u2)[:5], sorted(u2 - u)[:5]))
