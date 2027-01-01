# Tres centros por alternancia en el orden de pesos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

En un matroide simple de rango tres hay $m\ge3$ centros de peso entero positivo común $A$, con cualquier geometría interna. Los demás puntos son $q_1,\ldots,q_n$ de pesos enteros positivos $b_1\le\cdots\le b_n$. Toda recta de al menos tres puntos que toca alguno de ellos es una terna de un centro y dos de esos puntos. Sea $N_i$ el conjunto de $q_j$ anteriores a $q_i$ unidos a él en una de esas ternas.

**Teorema.** Si $|N_i|\le3$ para cada $i$, el vector $h$ del dual de la expansión es una O-sucesión pura.

**En particular, basta tener tres centros** en esta geometría. Pueden estar en una misma recta. Por cada punto y cada centro hay una única recta, así que el número de vecinos anteriores es a lo sumo tres. Los pesos exteriores pueden ser todos distintos. Con más centros tampoco hace falta acotar el número de vecinos posteriores. Se puede elegir el orden de los empates.

La prueba es a mano. Usamos las dos listas de [TRES_CENTROS_BIPARTITO](TRES_CENTROS_BIPARTITO.md). La novedad es que podemos cambiar los lados de muchas letras de una vez. Basta comparar sus pesos por posición.

## 2. Omitir un vecino

En la fila $i$ empezamos con la lista completa $q_1,\ldots,q_{i-1}$ en ese orden. Si $N_i$ no es vacío, distinguimos un vecino y lo quitamos de la lista. Si es vacío no quitamos nada. A las letras que quedan les damos lados izquierdo y derecho alternadamente. Se admite cualquiera de los dos lados iniciales.

Podemos elegir el distinguido para que quede **a lo sumo un vecino de cada lado**, cualquiera sea el lado inicial. Con uno o dos vecinos distinguimos a cualquiera. Con tres, sean $u<v<w$ sus posiciones en la lista completa.

- Si $v-u$ es impar, quitamos el de posición $w$.
- Si $v-u$ es par y $w-v$ impar, quitamos el de posición $u$.
- Si ambas diferencias son pares, quitamos el de posición $v$. Las posiciones restantes de los vecinos son $u,w-1$.

En los tres casos las dos posiciones en la lista acortada difieren en un número impar.

## 3. Conservar la masa de cada lado

Elegimos la orientación de la alternancia en cada fila para que la suma de pesos de cada lado nunca baje. Partimos de la fila uno vacía. Al pasar de $i-1$ a $i$ hacemos dos operaciones con las listas en orden de pesos.

1. Si había un distinguido en la fila anterior, lo reinsertamos en su sitio. En la lista completa $q_1,\ldots,q_{i-2}$ alternamos conservando los lados de las posiciones **contadas desde la derecha**. Para cada posición anterior, la nueva letra en esa posición desde la derecha pesa por lo menos lo mismo. En efecto, al insertar una letra, el peso de la $j$-ésima mayor no puede disminuir. Se agrega además una posición al principio. Si no había distinguido conservamos la lista y sus lados.
2. Añadimos $q_{i-1}$ al final y quitamos el distinguido nuevo si lo hay. Ahora alternamos conservando los lados de las posiciones **contadas desde la izquierda** de la lista completa del paso 1. Si quitamos una letra, las posiciones anteriores a ella no cambian y las demás reciben la letra que seguía, de peso mayor o igual. Esto incluye quitar al propio $q_{i-1}$, que deja intacta la lista del paso 1. Si no quitamos a nadie solo se agrega una posición al final.

La conservación de lados por posición es posible porque en cada paso se sigue alternando. Cuando la lista de partida está vacía elegimos cualquier lado inicial. Las dos operaciones no disminuyen ninguna de las dos masas. La elección de §2 funciona con la orientación que resulte. No exigimos ninguna comparación entre $A$ y los pesos de las otras letras.

## 4. Composición, ventana y pureza

Llamamos $L_i,R_i$ a las listas de los dos lados. Sea $h_i$ el peso del distinguido, cero si no lo hay. Para la contracción de $q_i$ en los puntos anteriores y los centros usamos $m-3$ partes iniciales fijas de peso $A$ seguidas de
$$
 A,\quad L_i,\quad A+h_i,\quad R_i,\quad A .
$$
Si hay un vecino en $L_i$, lo ponemos primero en su lista y lo fusionamos con el primer $A$ de esta expresión. Si hay uno en $R_i$, lo ponemos último y lo fusionamos con el último $A$. Ya no hace falta el orden de pesos dentro de cada lista. Para el paso de §3 se usa siempre la lista ordenada antes de estas permutaciones. Los vecinos solicitan centros distintos. Como los centros tienen el mismo peso, las partes obtenidas tienen las masas de la contracción real.

Sea $b=b_{i-1}$ para $i\ge2$. La masa de la composición aumenta en $b$. Cada corte propio anterior de posición $l$ necesita un corte propio nuevo en $[l,l+b]$. Los del prefijo fijo se conservan. A continuación, midiendo desde el final del prefijo, los cortes anteriores junto a la lista izquierda estaban entre $A$ y $A+\operatorname{masa}(L_{i-1})$. En la fila nueva el primero está a lo sumo en $A+b$. Los saltos entre cortes de esa lista son a lo sumo $b$ porque todas las letras exteriores presentes pesan a lo sumo $b$. El último está en $A+\operatorname{masa}(L_i)$, que alcanza todo el intervalo anterior por §3. Basta tomar el primer corte nuevo que alcance el anterior. Si la lista está vacía queda el corte en $A$. Si solo tiene el vecino fusionado queda el corte al final de la fusión.

Desde la derecha se aplica lo mismo a $R_i$. Pasar de la posición medida desde la derecha a la medida desde la izquierda conserva la ventana porque la masa total aumenta en $b$. Dentro de $A+h_i$ no hay cortes. Con esto se cubren todos los cortes.

Se aplica el pegado de [CENTROS_SEPARADORES, §3](CENTROS_SEPARADORES.md). La restricción a los centros da la pieza vacía en rango dos y el ideal dilatado de D′ en rango tres. La proyección inicial cabe en la escalera de las $m$ partes de peso $A$. La ventana permite agregar en cada paso la losa de espesor $b_i$ y trasladar la pieza anterior. Todas las esquinas alcanzan el grado de la masa actual menos tres. La serie es la de borrado y contracción por las masas reales de las partes. Si no hay exteriores basta la base. Esto prueba el teorema. $\square$

## 5. Límites de la alternancia

Conservar los lados contando desde la izquierda en ambas operaciones puede hacer bajar una masa al reinsertar. Por ejemplo, si solo queda una letra de peso cinco en la izquierda y se reinserta delante una de peso uno, esa regla deja uno a la izquierda y cinco a la derecha. Contar desde la derecha en el primer paso evita la pérdida.

Con cuatro vecinos, distinguir uno deja tres. Dos de ellos necesariamente caen en el mismo lado. La disposición de §4 solo permite una fusión en el extremo exterior de cada lado. Tampoco se justifica escoger libremente el distinguido si los pesos de los centros son distintos. La prueba no cubre una recta de tres puntos exteriores.

[Revisión independiente](REVISION_TRES_CENTROS_ALTERNANCIA.md).
