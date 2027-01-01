# Dos grupos de centros con caminos y ciclos de parejas

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Sea $Q$ uniforme de rango tres y sea $B$ su mayor peso. Agregamos tantos centros como se quiera, conservando la simplicidad y el rango tres. Toda recta de tres o más puntos es una terna con un centro y dos puntos de $Q$. Cada centro da así un emparejamiento parcial sobre $Q$. Los pesos son enteros positivos arbitrarios con la condición siguiente.

**Teorema.** Supongamos que podemos dividir los centros en dos grupos no vacíos, de modo que dentro de cada grupo

- cada punto de $Q$ participa en a lo sumo dos de las parejas,
- todos los centros salvo a lo sumo uno pesan al menos $B$.

Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

[El giro de ciclos](GIRO_CICLOS.md) trabaja con un grafo de grado máximo dos o separable en el tiempo. Aquí la unión puede ser conexa y regular de grado cuatro sin ningún instante de separación. [Cuatro centros sin condiciones de componentes](CUATRO_SIN_COMPONENTES.md) ya resuelve los dos grupos de tamaño dos y da una mejora en el caso perfecto. Usamos su lema de las dos proyecciones y una elección de extremos para un número cualquiera de centros en cada grupo.

Por ejemplo, en $Q=\mathbb Z/12\mathbb Z$ tomamos los ciclos que avanzan de uno en uno y de cinco en cinco. En cada ciclo asignamos las doce aristas sucesivamente a tres centros propios, repitiendo cuatro veces el mismo orden. No se repite un par y cada centro recibe un emparejamiento. El grafo conjunto tiene grado cuatro y cada uno de los seis centros pide parejas. Se admiten pesos distintos en los doce puntos y en todos los centros, con un peso libre en cada terna de centros. El mismo ejemplo funciona en todo tamaño múltiplo de seis mayor que seis y coprimo con cinco.

## 2. Preparar las listas de un grupo

Elegimos un último centro $L$ de cada grupo, tomando el de peso menor que $B$ si lo hay. Todos los demás centros de ese grupo se pueden permutar. Una lista de centro ordena los bloques del emparejamiento en $Q$, contando las sueltas. Sus cortes son las sumas parciales, incluidos cero y el total.

En un grupo de $k$ centros buscamos listas $F_1,\ldots,F_k$, en orden de inserción y con $L$ al final, con la regla
$$
 \text{para todo corte }s\text{ de }F_i\text{ hay uno }s'\text{ de }F_{i+1}
 \text{ con }-B\le s'-s\le0. \tag{1}
$$
Al invertir todas las listas se obtiene el signo opuesto y se intercambian los extremos. Llamaremos alcanzable a una letra que se puede colocar al principio de la primera lista, admitiendo que esté dentro de su primera pareja.

El grafo de todas las parejas del grupo es simple. Las aristas tienen por color el índice del centro que las requiere. Sus componentes son caminos, incluidos puntos aislados, y ciclos. En cada componente se usará un intervalo de la lista, con los mismos intervalos en el mismo orden en todas las filas. Las masas de los intervalos son fijas, por lo que las comparaciones locales se suman sin desfase.

**Regla para una componente.** Queremos empezar en una letra $v$. Si es un extremo de un camino, leemos el camino desde ese extremo en todas las filas, sin cambios. Si es aislada se usa su única letra. En ambos casos una frontera que se pierde por la fusión de una pareja se reemplaza por el comienzo de esa pareja, retrocediendo a lo sumo $B$.

Si $v$ tiene dos vecinos, leemos la componente en sentido circular, cerrando un camino con una vecindad auxiliar entre extremos que nunca se pide. Orientamos el recorrido para que la arista que sale de $v$ tenga color $i$ y la que entra tenga color $j$ con $i<j$. En las primeras filas empezamos en $v$. Al entrar a una fila $t$ con
$$
 i<t\le j
$$
pasamos $v$ al final de la componente, y luego conservamos la nueva lista. Antes del movimiento solo se separa la arista de color $j$, y después solo la de color $i$. Toda pareja pedida es por tanto contigua cuando se usa.

Basta que en el sentido elegido **la segunda letra de cada pareja de color $t$ en la componente pese a lo sumo $w_v$**. En efecto, un corte interior viejo de masa local $s$ cae tras el movimiento en $s-w_v$ en la lista de letras. Si es frontera de bloques ya sirve. Si parte una pareja, tomamos su final, añadiendo el peso de la segunda letra. El corte resultante está en $[s-B,s]$. Los extremos del intervalo se conservan. Las demás transiciones no mueven letras y tienen el control anterior.

Así toda letra máxima de una componente puede iniciarla. Para hacerla primera de todo el grupo basta poner primero esa componente. En las demás escogemos un máximo local. Sus movimientos pueden coincidir o hacerse en fechas diferentes y cumplen (1) simultáneamente.

## 3. Una letra alcanzable distinta del máximo

Fijemos un punto $p$ de peso $B$ en $Q$. Para un grupo $I$ de al menos dos centros definimos
$$
 \lambda_I=\max\{\min(w_a,w_b): ab\text{ es pareja de un centro distinto de }L\}
$$
con valor cero para el máximo vacío. Para un grupo de un centro usamos el mismo máximo sobre las parejas de ese único centro. En cualquier orden permitido, la menor letra de cada pareja de la primera fila pesa a lo sumo $\lambda_I$.

**Lema.** En cada grupo hay una letra alcanzable $q\ne p$ de peso al menos $\lambda_I$.

**Una fila.** Cualquier letra puede ir en la primera parte. Basta tomar un máximo fuera de $p$. Esa misma elección pesa al menos $\lambda_I$ en todos los tamaños de grupo porque cada pareja tiene alguna letra distinta de $p$.

**Dos filas.** Cada componente es bipartita por alternancia de colores. En la de $p$ descartamos su lado y dejamos todas las demás letras, también las de las demás componentes. Queda al menos una letra ya que $|Q|\ge3$, y toda arista tiene algún extremo conservado. Elegimos un máximo entre las conservadas. Su peso alcanza $\lambda_I$. Si tiene grado dos, en el movimiento hacia la segunda fila todas las segundas letras de las parejas de ese color en su componente están de su lado. Esto se ve siguiendo la alternancia en el camino o el ciclo, pues la arista de color dos entra en $q$. La vecindad auxiliar de un camino no altera el sentido sobre las aristas reales. La regla de §2 es aplicable.

**Al menos cuatro filas.** Tomamos $q$ de peso máximo fuera de $p$. Si tiene grado a lo sumo uno ya sirve. En caso contrario podemos dar a sus dos aristas los índices $1,j$ con $j\ge3$. Si una es de $L$, se toma $j=k$. Si ninguna lo es tomamos $j=3$ porque hay al menos tres centros permutables. En el sentido de §2 hay a lo sumo una arista que entra en $p$. Por tanto, entre las filas 2 y 3 hay al menos una en la que $p$ no es la segunda letra de ninguna pareja de la componente de $q$. En ella movemos $q$. Todas las segundas letras pesan a lo sumo $w_q$, aun en presencia de empates.

**Tres filas con $p$ en una pareja de $L$.** Tomemos otra vez $q$ de peso máximo fuera de $p$. Con dos aristas incidentes, si una es de $L$ usamos las posiciones 1 y 3 y el argumento anterior. Si las dos son de los centros permutables, al menos uno de estos no tiene pareja por $p$, por la cota de grado. Lo colocamos segundo y movemos $q$ en ese paso.

**Tres filas sin pareja de $L$ por $p$.** Si $\lambda_I=0$, los dos emparejamientos anteriores a $L$ son vacíos y cualquier letra sirve. En otro caso elegimos como segundo centro uno que alcance $\lambda_I$. Orientamos cada camino o ciclo, sin imponer todavía la regla de §2, de modo que ninguna arista de color dos entre en $p$. Es posible porque las aristas de un color forman un emparejamiento. Tomamos la letra $u$ de mayor peso entre las **llegadas** de las aristas de color dos. Así $u\ne p$ y $w_u\ge\lambda_I$.

Si $u$ tiene grado uno ya sirve. Si su otra arista es de color uno, la orientación de su componente es precisamente la de §2 y puede moverse en la segunda fila. Si su otra arista es de color tres, elegimos en cambio como $q$ un máximo entre todos los extremos de las aristas de color tres. No puede ser $p$ y pesa al menos $w_u$. Si necesita movimiento lo hacemos en la tercera fila. Ese color entra en $q$ en la orientación de §2 y todas sus segundas letras pesan a lo sumo $w_q$. Esto demuestra el lema. $\square$

## 4. Dos ejes

Llamemos $I$ al grupo de menor $\lambda$ y $J$ al otro. En $I$ ponemos $p$ al principio de su primera lista usando §2. Reflejamos todas las listas de $I$, de modo que $p$ queda en el último bloque y las comparaciones están en $[0,B]$. En $J$ usamos el lema para obtener $q$ en el primer bloque y las comparaciones en $[-B,0]$. Como $w_q\ge\lambda_J\ge\lambda_I$, el [lema de dos escaleras ordenadas](CUATRO_SIN_COMPONENTES.md) da un ideal del uniforme con proyecciones contenidas en las dos primeras escaleras, en $(z,y)$ para $I$ y en $(x,z)$ para $J$.

Los centros de $I$ se insertan por $x$. La lista del centro de índice $i$ en $(z,y)$ es su lista sobre $Q$ seguida de los pesos de los centros anteriores en orden de inserción. La transición mantiene los cortes de $Q$ con aumentos entre cero y $B$, y conserva los cortes del tramo antiguo de centros. El centro que suministra la ventana pesa al menos $B$.

Para insertar el primer centro de $J$ por $y$ se anteponen a su lista en $(x,z)$ todos los pesos de $I$ en orden inverso de inserción. En la franja de cada uno de esos centros la coordenada $z$ es menor que la masa de $Q$ más la de los centros de $I$ insertados antes que él. Esa es la altura en el corte que termina su franja. Después de las franjas cabe la proyección del uniforme por el lema de dos escaleras.

En las demás inserciones por $y$ se conserva el prefijo de $I$ y se agregan a continuación los pesos ya usados de $J$ en orden de inserción, antes de la lista local sobre $Q$. La ventana desde el centro anterior de $J$ mide su peso $a\ge B$. Los cortes de los centros se conservan y los de $Q$ reciben un aumento en $[a-B,a]$ por (1). Las letras de centros son siempre sueltas por las hipótesis de rectas. La conclusión sigue del [Teorema 1′ de la raíz](../../RESULTADO.md). $\square$

[Revisión independiente](REVISION_DOS_GRUPOS_DE_CICLOS.md) de los movimientos, los extremos y el pegado.
