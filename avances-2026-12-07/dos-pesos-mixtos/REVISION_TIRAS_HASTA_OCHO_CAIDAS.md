# Revisión de Tiras para el caso de hasta ocho caídas

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a
[Tiras hasta ocho caídas](TIRAS_HASTA_OCHO_CAIDAS.md),
TOCX1, TOCX2 y TOCX3.

## 1. Relleno y reducción al cambio de frecuencias

Para el ancho $a+s$ y el alto $2a-s$ u otra unidad más,
las diferencias de abscisa y ordenada entre las marcas suman al
menos $a$. Las celdas fuera del cuadrado inicial están en uno
de dos rectángulos con suma de lados a lo sumo $2a+1$.
Los anchos $a$ admiten las dos alturas menores indicadas.
La cota de altura para rellenar depende por ello solo de $a$.

En las bandas de centros de peso al menos $a$ el tramo horizontal
hasta el extremo de una columna mide a lo sumo $2a-2$. Una marca
del relleno que la continúa por arriba pierde a lo sumo $a-1$
horizontalmente y gana al menos $a$ en la vertical.
La suma mínima de coordenadas de las marcas en el grupo siguiente
aumenta exactamente en la masa de ese grupo.
Así se conservan las edades de las primeras diagonales.
En las bandas para $d<a$ se tiene
$l-B\le K-a-2$ y $l-B\le w$.
Si $l>B$ queda espacio para los dos anchos y el ancho elegido
contiene todas las diagonales largas.
La banda de déficit aporta $[a]^2+[a][d]$, que tiene déficit
$(j+1-d)_+$ en los niveles $j<a$. Los triángulos son internos
y los posibles solapamientos son propios de esa banda.

Se mantiene el contacto inferior por las capas alineadas.
Al colocar los cambios alejados de los dos extremos de la pila
la franja que puede ser acortada por el relleno superior tiene
los mismos datos antes y después del cambio. La diferencia de
histogramas está acotada por las estimaciones del §2 de la nota,
incluso si la masa de un centro no simple no está acotada.
Son entonces suficientes las hipótesis de TOCX3.

## 2. El certificado y las ocho caídas

Los cambios se han recalculado mediante distancias directas a
las marcas, incluyendo una capa ordinaria por encima y las
marcas ordinarias en el extremo de la tercera columna.
Las 109 piezas, en total 31 532 celdas, restauran la fila inferior
y respetan las igualdades y la cota de edad de TOCX3.
La separación de columnas asegura que las demás no cambian.

En cada terna se obtuvieron exactamente $D+1$ vectores
$v_0,\ldots,v_D$ en las $D$ coordenadas libres.
Tomando $h_i$ igual a $(-1)^i$ por el determinante que omite
$v_i$ se tiene $\sum_i h_i v_i=0$. Los $h_i$ tienen máximo común
divisor uno y todos tienen el mismo signo, sin ceros.
La primera condición da el grupo entero, pues cada menor máximo
multiplicado por un vector coordenado pertenece al grupo por la
adjunta y se puede aplicar Bézout. La relación de coeficientes
estrictamente positivos da directamente el opuesto de cada vector
en el monoide. Se obtienen por tanto todos los cambios de (1).
Esto verifica TOCX1.

Para TOCX2, una vez acotada la cantidad de exteriores por EXCF1,
el índice $r-8$ da el parámetro $n-(r-8)-1=10$. Si hay un peso
de al menos diez, la recta $A$ no puede evitarlo para $m$ grande.
Para cada otro centro y el exterior de peso máximo la recta que
los une evita el punto de gran peso. En la otra rama, descontando
de la desigualdad de diferencias la contribución $n-K-10$ de $A$
queda a lo sumo $K$. Cada centro con $d+b>10$ gasta al menos una
unidad y las rectas son distintas. Los restantes permiten fijar
un peso con multiplicidad creciente en la subsucesión. De
$4\le d<b$ y $d+b\le10$ se deduce $d=4$ y $b=5,6$, exactamente
los dos máximos cubiertos en la prueba de TOCX1.

## 3. Control propio

Antes de leer el código del autor escribí y ejecuté el
[control](revision_tiras_hasta_ocho_caidas/prueba.py).
Lee el certificado matemático y calcula las edades y los
cofactores por expansión recursiva. Además verifica 552 ejemplos
de rellenos y 253 piezas de déficit con $1\le a\le23$.

El [registro](revision_tiras_hasta_ocho_caidas/prueba.log) se
reproduce con Python 3.12 y aserciones activas.

~~~sh
python3 -B revision_tiras_hasta_ocho_caidas/prueba.py | diff - revision_tiras_hasta_ocho_caidas/prueba.log
~~~

En la segunda lectura consulté el código del autor y reproduje
su registro sin diferencias.
