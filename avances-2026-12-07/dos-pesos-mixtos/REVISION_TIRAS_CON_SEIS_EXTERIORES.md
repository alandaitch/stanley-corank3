# Revisión independiente de Tiras con seis exteriores

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones al alcance de
[Tiras con seis exteriores](TIRAS_CON_SEIS_EXTERIORES.md).
En la segunda vuelta quedó explícito el contacto inferior en
la reordenación de bandas para $c=1$. El corolario se refiere
a cuatro caídas con cantidad de puntos suficientemente grande.
Depende de los casos previos indicados en el §1.

## 1. Recta larga y tira

La elección de una recta con la mayor cantidad de puntos permite
usar el exterior de BT. El caso con un peso de al menos seis
obliga a tener el punto de ese peso en la recta elegida por la
cota de las transversales. Todo otro centro forma una de esas
transversales con un exterior fijo de peso máximo. Si todos los
pesos son a lo sumo cinco, el corte de la recta larga ya cuesta
$n-K-6$, de modo que las excepciones se acotan por $K$.
Hay finitas masas exteriores posibles al acotar el exterior en
puntos.

El rayo de los centros colocado al final deja las primeras $K$
columnas a altura al menos $D$. Sobre ese rectángulo la escalera
de los demás rayos tiene área acotada. Los centros no simples
se acotan con los pares exteriores sobre sus rectas y queda
algún peso $c$ de frecuencia divergente por finitud. Todas las
rectas que aportan a $q'$ llevan a lo sumo un centro distinto de
$p$. Las que no llevan ninguno son también de cantidad acotada.

## 2. Cambios locales

Una marca modificada puede afectar solo a su izquierda o debajo.
Se trabaja contra el borde izquierdo y se fija la misma fila
inferior de edades. A la derecha se toma la primera columna de
un bloque de ancho $g$ sin modificar. La altura múltiplo de $c$
reproduce la fase en la fila superior de referencia.

El criterio de determinantes de la nota es suficiente. El
máximo común divisor uno da índice uno por los divisores
determinantales. La prueba del cono por signos asegura que cada
opuesto tiene una expresión real no negativa, que se puede
tomar racional reduciendo a un conjunto independiente. Una
vez obtenido $-n v$ con $n>0$ se agregan $n-1$ copias de $v$.
También comprobé directamente las dos orientaciones de cada
vector de base con coeficientes enteros no negativos.

Si $c=1$, la capa inferior del reemplazo con altura $b_*$ tiene
en la base edad $b_*-1$, al menos la de cada posición en una
banda de partida. Al agrupar $K$ bandas se conserva exactamente
el histograma y quedan capas de altura máxima en cantidad
divergente para los cambios. Si $a=3$, las cuentas de X respecto
de 168 cuadrados regulares dan $(-1,-2)$ en las coordenadas
libres. Con los cambios positivos de BT se generan también las
dos direcciones negativas.

## 3. Extremos y ensamblaje

En las edades mayores que $B$ desaparecen los términos de puntos
exteriores en la fórmula de (1) expresada con partes positivas
$ (a_x-j-1)_+ $. Solo puede quedar el del centro, que trunca
la rampa al ancho $w$. En los déficits el único término posible
es también el del centro porque todos los exteriores pesan al
menos $a$. Se pueden por tanto realizar los dos extremos por
separado, con triángulos iniciales internos en todas las piezas.

En (6), si la celda está por debajo de la primera marca de la
columna elegida, el camino hasta ella mide exactamente $l-x-y$.
Las demás marcas tienen suma de coordenadas al menos $l$, incluso
las del relleno superior por (7). La salida derecha está excluida
por el borde del tablero. La elección de $W$ preserva el truncado
exactamente. En $a=2$, $B\ge3$, el intervalo de anchos desde
$l-B>2$ hasta $l$ tiene al menos cuatro elementos, suficientes
para evitar los tres excluidos. En $a=3$ la elección múltiplo de
tres deja ancho cero o múltiplo de tres y nunca hay dos anchos
positivos de menos de nueve. Por ello se puede elegir $P$ con
la congruencia requerida en el relleno corto. El relleno de
alto $F$ para el último ajuste también existe con cualquier
congruencia porque $K\ge6a$.

Las bandas inferiores quedan alineadas con las que siguen y
conservan sus edades. La diferencia entre las frecuencias
de partida y las solicitadas queda acotada porque solo hay
una región de tamaño acotado afectada en los contactos.
Tras fijar las cuentas superiores, el área y los déficits, la
corrección restante pertenece a (3) y admite una ejecución
alejada de los extremos en la parte de longitud divergente.

## 4. Controles

Antes de leer el programa y el registro de la nota preparé y
ejecuté el [control propio](revision_tiras_con_seis_exteriores/prueba.py).
Tomé las máscaras como parte del enunciado. Prolongué cada
período una banda hacia arriba y una columna de bloques hacia
la derecha y calculé directamente las distancias a las marcas.
También calculé las de X. Son 22 599 celdas en total. Verifiqué
los 119 multiconjuntos con peso de centro y los 206 períodos
agrupados en 31 listas. Para cada lista y para el caso de tres
por tres busqué con aritmética entera expresiones no negativas
de los vectores de base y sus opuestos. Volví a evaluar en
enteros cada expresión hallada. Son 190 direcciones contando
ambos signos por separado.

El [registro](revision_tiras_con_seis_exteriores/prueba.log)
se reproduce con Python 3.12, z3-solver y aserciones activas.

~~~sh
python3 -B revision_tiras_con_seis_exteriores/prueba.py piezas_tiras_con_seis_exteriores.txt | diff - revision_tiras_con_seis_exteriores/prueba.log
~~~

Después leí el verificador de la nota y reproduje su registro.
