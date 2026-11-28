# Auditoría independiente para dos clases dobles

Revisamos los lemas geométricos y el presupuesto del [teorema](../local/DOS_CLASES_DOBLES.md).
Programamos otro enumerador de parámetros y otro algoritmo de histogramas.
Ambos usan únicamente enteros. Ninguno lee resultados del primer cálculo.

El [primer programa](rev_dos_dobles_macro.py) examina $1\le J\le16$.
Usa directamente $k<24(J+2)^2$, obtenido por el [régimen general](../raiz/REGIMENES_PARA_CLASES_DOBLES.md).
Calcula el presupuesto usando todos los valores $3\le m\le J+2$.
Examina los dos posibles lápices principales y su posible intersección.
Su [registro](rev_dos_dobles_macro.log) da 5.382 parámetros con posible insuficiencia.

El [segundo programa](rev_dos_dobles_hist.cpp) fija primero $a$, la mayor cardinalidad de parte no compartida.
Esos $a$ puntos necesitan $a$ partes diferentes en el lápiz opuesto.
Además, al menos un lápiz tiene todas sus partes de tamaño hasta $J$.
Si $a>J$, esa cota corresponde precisamente al lápiz opuesto.
Concentrar la masa restante maximiza las parejas internas de cada lápiz.
Esto afina el máximo permitido para la suma de parejas.

Enumeramos las exteriores desde las mayores hacia las menores.
Después, enumeramos las partes de ambos lápices, también en orden decreciente.
En cada rama exigimos el mínimo de incidencias $I$ demostrado en el manuscrito.
Si quedan $v$ exteriores para una masa mínima $u$, exigimos las parejas del reparto equilibrado.
El mínimo se obtiene trasladando unidades entre partes que difieren en dos o más.
Al quedar sólo partes de tamaños uno y dos, masa y parejas determinan su distribución.

Para alcanzar $R_b\ge k$, cada parte de tamaño $t$ aporta $(t+1-b)^+$.
Usamos las cotas máximas por unidad de masa y por pareja disponible.
La segunda se aplica solamente para $b\ge2$, cuando las partes unitarias aportan cero.
Los histogramas conservados determinan las demandas de cada nivel.
Corremos el tablero usando una lista decreciente de filas todavía libres.
Controlamos cada pago, cada reserva, el orden de las etiquetas y el agotamiento de demandas.

Los [rangos inferiores](rev_dos_dobles_bajos.log) generaron 7.836.732 histogramas combinados.
Los [rangos superiores](rev_dos_dobles_altos.log) generaron 36.128.120.
Entre ellos quedaron 25.793 candidatos que necesitaron el tablero.
Todos entregaron cadenas válidas.

El [control geométrico](rev_dos_dobles_incidencia.py) reconstruyó planos proyectivos sobre cuatro cuerpos primos.
También tomó restricciones y dos puntos marcados por instancia.
Comprobó las identidades de parejas y todas las desigualdades de incidencia.
Ejecutó 290 tableros con ambos lápices grandes entre 336 instancias.
En 59 falló incluso la cota refinada de presupuesto. [Registro](rev_dos_dobles_incidencia.log)

## Reproducción

Desde el directorio de esta nota:

```sh
python3 rev_dos_dobles_macro.py /tmp/casos_auditoria_dos
g++ -O3 -std=c++17 rev_dos_dobles_hist.cpp -o /tmp/auditoria_dos
/tmp/auditoria_dos /tmp/casos_auditoria_dos 1 7
/tmp/auditoria_dos /tmp/casos_auditoria_dos 8 16
python3 rev_dos_dobles_incidencia.py
```
