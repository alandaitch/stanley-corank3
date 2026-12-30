# Revisión de dos bloques de columnas

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a DBCO1 de
[Dos bloques de columnas](DOS_BLOQUES_DE_COLUMNAS.md), con las
hipótesis indicadas de coprimalidad y dos pesos exteriores.
La demostración es a mano.

## Revisión matemática

Revisé los dos intercambios sobre el último par de ancho $x$.
Las sumas de coordenadas de los destinos no superan $X+x+c$,
puesto que en IFC se tiene $v<c$ y en IAL se tiene $s<c$.
La primera marca de ancho $y$ por encima de la base tiene suma
$X+y+c$ después del ajuste. La segunda columna de este bloque
permite compensar el ajuste y se mantiene la suma de residuos.
Las operaciones en el segundo bloque quedan a distancia horizontal
al menos $y$ desde el borde del primero. En los pares internos
siguen siendo válidas las condiciones de las notas citadas.

En cada lista comprobé que se pasa de los incrementos anteriores
de ancho $x$ a un máximo y que se sale del tramo de ancho $y$
decreciente desde el valor cero. El paso entre bloques exige
bases iguales si $j=J$. Si todos los índices de ancho $x$ están
juntos se empieza por esa lista. Si todos los de ancho $y$
están juntos, las listas previas solo tenían grupos con a lo
sumo uno de esos índices y este iba último. Esas son precisamente
las dos situaciones en que no hay columna libre del bloque
para compensar el residuo común. Si coinciden se puede usar el
residuo común inicial. En todas las demás ocasiones cabe escoger
los residuos manteniendo sus sumas.

Las sumas de coordenadas de los destinos de una lista son
no decrecientes. La misma cuenta con alturas cero y esquinas
formales impide un acortamiento por encima de una columna que
no usa rectángulo en la lista. Al terminar, las parejas mixtas
aportan exactamente $mny$ de altura al primer bloque. Con las
parejas internas esto da las dos congruencias necesarias y luego
el recuento de los productos ordinarios por área. Revisé la cota
del número de operaciones y la reserva para terminar a las
alturas requeridas.

## Control y segunda lectura

Adapté mi control anterior de IAL y ejecuté
[la versión para DBCO1](revision_dos_bloques_de_columnas/prueba.py)
antes de consultar el programa o el registro de la autora.
Usé grupos prefijados que incluyen listas con todos los $x$,
con todos los $y$ y con ambas condiciones, completando con
parejas. Los objetivos se compararon tras multiplicar por
$(1-z)^2$ contra los histogramas por sucesoras. Comprobé
64 tableros con 496 listas y 8 793 000 celdas, con 967
operaciones que usaron el ajuste del segundo bloque.
El control es auxiliar y cubre también listas formales.

Releí la prueba con énfasis en los contactos y los residuos
fijos. Reproduje el registro de la autora sin diferencias.
El [registro propio](revision_dos_bloques_de_columnas/prueba.log)
se reproduce desde el directorio de la nota.

~~~sh
python3 -B revision_dos_bloques_de_columnas/prueba.py | diff - revision_dos_bloques_de_columnas/prueba.log
~~~
