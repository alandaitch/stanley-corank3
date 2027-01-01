# Uso: python3 -B juntar_partes.py esperado.txt parte_0.txt parte_1.txt ...
#   esperado.txt   salida de verificar.py con alcance = esperado
#   parte_i.txt    salidas de verificar.py con alcance = parcial
# Suma las cuentas y las sumas de las partes, por cada c. Las compara con la enumeración propia.
# Falla si una parte no terminó, si hay una cadena mala o si las sumas difieren.
# Solo usa la biblioteca estándar.

import sys
from collections import Counter

MOD = 1 << 64


def main():
    esperado = sys.argv[1]
    partes = sys.argv[2:]
    esp_n = {}
    esp_s = {}
    for linea in open(esperado):
        campos = [x.strip() for x in linea.split("|")]
        if len(campos) == 3 and campos[0].isdigit():
            esp_n[int(campos[0])] = int(campos[1])
            esp_s[int(campos[0])] = int(campos[2], 16)
    n = Counter()
    s = Counter()
    u0 = Counter()
    otra = Counter()
    sin = Counter()
    sin_u0 = Counter()
    revisadas = 0
    for p in partes:
        texto = open(p).read()
        assert "sin fallas" in texto, "la parte %s no terminó bien" % p
        assert "Traceback" not in texto and "AssertionError" not in texto, "error en %s" % p
        for linea in texto.splitlines():
            campos = [x.strip() for x in linea.split("|")]
            if len(campos) == 7 and campos[0].isdigit():
                c = int(campos[0])
                n[c] += int(campos[1])
                s[c] = (s[c] + int(campos[2], 16)) % MOD
                u0[c] += int(campos[3])
                otra[c] += int(campos[4])
                sin[c] += int(campos[5])
                sin_u0[c] += int(campos[6])
            if linea.startswith("cadenas revisadas"):
                revisadas += int(linea.split(":")[1].split(",")[0])
    print("partes leídas:", len(partes))
    print("c | casos esperados | casos de la entrada | sumas iguales | cadena desde U_0 | desde otra | sin cadena | U_0 sin cadena")
    bien = True
    for c in sorted(esp_n):
        igual = (n[c] == esp_n[c] and s[c] == esp_s[c])
        bien = bien and igual
        print("%2d | %9d | %9d | %s | %9d | %d | %d | %d"
              % (c, esp_n[c], n[c], "sí" if igual else "NO", u0[c], otra[c], sin[c], sin_u0[c]))
    print("total | %d | %d | | %d | %d | %d | %d"
          % (sum(esp_n.values()), sum(n.values()), sum(u0.values()), sum(otra.values()),
             sum(sin.values()), sum(sin_u0.values())))
    print("cadenas revisadas por verificar.py: %d" % revisadas)
    print("resultado:", "las partes cubren la familia entera" if bien else "DIFERENCIA con la enumeración propia")
    if not bien:
        sys.exit(1)


if __name__ == "__main__":
    main()
