# Revisión de Escalera de tercera columna para intercambiar fases

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a
[Escalera de tercera columna](ESCALERA_DE_TERCERA_COLUMNA.md),
ETC1 y ETC2. El lema local admite más pares $(b,c)$ que el
teorema de aplicación.

## 1. Intercambio y contactos

Las diferencias de alturas de base sucesivas son $r+s,r$.
Con $b=c+r$ se obtienen las diferencias de etiquetas $s,0$
módulo $c$. Las variaciones de altura, reducidas módulo $c$,
son $-s,s,0$ y realizan la permuta.

El orden de las seis marcas es estricto. Las diferencias entre
sumas sucesivas son $c-s,s,c-s,s,c-s$.
La diferencia hacia la primera marca alcanzable de la cuarta
columna, medida desde la mayor de las seis sumas, es al menos
$u-a$. A partir de la quinta el avance horizontal paga por
sí solo las $2c$ filas de la tercera. Las marcas de intercambios
previos o siguientes quedan separadas por las franjas de IFC.
Desde una celda ordinaria adyacente solo $P$ puede acercarse a
menos de $c$ pasos en dirección horizontal. Para cruzar a $P$
desde la primera columna antes del intercambio hay que superar
la altura de la esquina ordinaria propia, y después de él $P$
ya no es alcanzable. En su columna $P$ tiene suma superior a
la marca ordinaria de base por $s$ y $T$ supera la suma de la
base de la tercera por $c$.

## 2. Cuenta y permutaciones

Las primeras $s$ abscisas de la segunda columna alcanzan $P$ en
un alto $b$ y el resto de su porción hasta la fila $c$ se asigna
a $Q$. La primera columna, junto con la porción que alcanza $P$
en la segunda, da dos productos $[b][c]$. El defecto $z^c[r][s]$
en la cuenta de $Q$ se recupera en la parte de altura $c+s$ de
las últimas $r$ abscisas, al descomponer $[c+s]=[c]+z^c[s]$.
El rectángulo junto a la base de la tercera con destino $T$
tiene dimensiones $c,b$ y ahorra $c$ pasos por celda. En total
son seis productos, como confirma también el área.

Bajo ETC1 los valores de $s,t$ son múltiplos de $a$ y no
exceden $r=c-a$. Si $s=r$ se usa directamente IFC.
Cuando $0<s<r$ el fallo directo pide $t<s$. Si $t=0$,
la condición de la cuarta columna vale por divisibilidad.
Si $t>0$, en los pasos fuera del sufijo se comparan
$s-t+a\le c-t+a$ y $t+a\le s+a$, con representantes en los
rangos de IFC. Las tres permutaciones en el sufijo corresponden
a la hipótesis inductiva. El coste adicional desde la referencia
en la base de la tercera columna es a lo sumo $2b$ para la
pieza, suficiente para repetir el argumento de reserva de IFC.

## 3. Control independiente

Antes de consultar el programa de la nota escribí y ejecuté el
[control](revision_escalera_de_tercera_columna/prueba.py).
Se insertaron 572 piezas en cinco columnas, probando $u=a,c$
y comparando tanto las edades ordinarias como el histograma
de la pieza en 5 635 630 celdas. Para la regla de intercambio
se recorrieron las diferencias de etiquetas hasta $c=100$.
Se encontraron 207 577 casos directos, 7 435 que usan ETC2
y 184 508 rodeos, comprobando las dos desigualdades de cada uno.

El [registro](revision_escalera_de_tercera_columna/prueba.log)
se reproduce con Python 3.12 y aserciones activas.

~~~sh
python3 -B revision_escalera_de_tercera_columna/prueba.py | diff - revision_escalera_de_tercera_columna/prueba.log
~~~

En la segunda lectura consulté también el programa de la nota y
reproduje su registro.
