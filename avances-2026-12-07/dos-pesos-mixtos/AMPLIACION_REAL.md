# Una ampliación con pila real para cada geometría y cada orden

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado y alcance

**Teorema.** Sea $S$ un espacio lineal finito de rango tres sobre $n$ puntos con un orden cualquiera. Hay una ampliación de rango tres en la que los puntos originales inducen $S$. Se agregan a lo sumo $n(n-1)\max(1,n-3)/3$ puntos. Cada uno tiene asignado un punto original. Para cualquier elección de pesos positivos en los originales, damos a cada punto nuevo el peso de su original. La ampliación admite una pila real en un eje que inserta primero los puntos nuevos y luego los originales en el orden dado. La geometría ampliada, el orden completo y las disposiciones se eligen antes de conocer los pesos. Incluso los cortes que sirven a los anteriores se eligen de antemano.

Las rectas nuevas tienen a lo sumo tantos puntos como la mayor recta original. Entre los puntos nuevos, las rectas de tres o más puntos son disjuntas. La restricción al conjunto de los puntos originales conserva también sus pesos. Con pesos enteros, el [Teorema 1 de la raíz](../../RESULTADO.md) da una O-sucesión pura para el dual de la expansión de la geometría ampliada.

El antecedente de [ampliación de cualquier geometría](../../continuacion-ponderada/raiz/EXTENSION_DE_CUALQUIER_GEOMETRIA.md) obtenía un certificado por un tablero firmado. Aquí pedimos contracciones reales, una cantidad acotada de puntos y un orden original prescrito. [Replicar una pila](REPLICAR_PILAS.md) parte de una pila ya existente y usa diseños transversales. Aquí no hay hipótesis inicial de pila. La construcción no da una pila para la restricción. El §4 explica una dificultad para descender.

## 2. Puntos, rectas y asignación de copias

Numeramos los puntos en orden de inserción de $1$ a $n$. Usamos solo las rectas $L$ de tamaño al menos tres. Reservamos para cada una una lista de posiciones, una por punto de $L$ salvo el último. Van en orden creciente. Sea $t_x$ el número de posiciones reservadas para $x$ en todas las listas. Es a lo sumo $\lfloor(n-1)/2\rfloor$ porque las rectas por $x$ usan de a dos o más los otros puntos.

Para cada centro original $i$ definimos $L_{<i}=\{x\in L:x<i\}$. Mientras $i\le\max L$ queremos que las posiciones de $L_{<i}$ formen un solo bloque de la palabra de $i$. Si $i\in L$, el bloque lo dan los propios puntos. Si $i\notin L$ y $|L_{<i}|\ge2$, agregamos una recta

$$
 \{i\}\cup\{x^{(L,i)}: x\in L_{<i}\}.
$$

Cada $x^{(L,i)}$ es un punto nuevo de peso $a_x$, llamado copia de $x$. No es un paralelo. Cada petición de copia se atiende con un punto nuevo distinto de todos los demás. Para cantidades cero y uno no agregamos rectas. Tampoco agregamos rectas para $i>\max L$.

**Reserva.** Para cada posición de $x$ en una lista de $L$ tomamos tantas copias como peticiones de esa posición, con un mínimo de una. Sea $c_x$ el total para $x$. Las que no se pidieron quedan libres. Cada lista con una posición para $x$ produce a lo sumo $n-|L|$ peticiones. Así

$$
 \sum_x c_x\le \max(1,n-3)\sum_L (|L|-1)
 \le \max(1,n-3)\frac{n(n-1)}3.
$$

La última desigualdad usa $|L|-1\le |L|(|L|-1)/3$ y cuenta pares ordenados.

**Geometría.** Cada recta agregada contiene un solo original. Las partes de copias de las distintas rectas agregadas son disjuntas. Completamos los pares no cubiertos con rectas de dos puntos. Así obtenemos un espacio lineal de rango tres. Una recta agregada tiene tamaño $1+|L_{<i}|\le |L|$. Entre las copias puede haber ternas, pero las rectas de al menos tres copias son disjuntas.

## 3. La pila

**Lista inicial.** Agrupamos las copias por las peticiones atendidas. Cada grupo es la parte de copias de una recta agregada, o una copia libre. Podemos concatenar las listas de las rectas originales en un orden fijo y luego todas las copias sobrantes, dejando cada grupo junto. En efecto, en cada lista $L$ elegimos la petición de mayor longitud. Su grupo llena un segmento inicial. Para cada posición restante se dispone de una copia libre porque todas las peticiones de $L$ son segmentos iniciales de esa misma lista. Si no hubo ninguna, todas las posiciones se llenan con copias libres. Los demás grupos se concatenan enteros al final. En la lista inicial hay una posición por copia.

**Arranque.** Insertamos las copias en el orden de esa lista. Para cada centro de esta etapa, su disposición conserva el orden de las copias anteriores, agrupando las de su propio grupo en un único bloque final si las hay. Al seguir en ese grupo, el último bloque se alarga en la letra nueva. El corte que se pierde se sirve con el nuevo extremo. Al empezar otro grupo se abren los bloques, con todos los cortes anteriores presentes. En la primera palabra de centro original todas las copias son sueltas porque no se han pedido rectas en el centro 1. Mantenemos el orden. Si no hay copias no se necesita arranque.

En la palabra de centro original $i$ usamos la lista inicial seguida por una posición de cada original $x<i$, en orden creciente.

En las listas de cada $L$ agrupamos precisamente el segmento inicial de $|L_{<i}|$ posiciones si $i\le\max L$. Desde el centro siguiente al máximo dejamos todo ese segmento separado. Las restantes posiciones son sueltas.

**Realización.** En cada grupo de tamaño al menos dos ponemos los originales si $i\in L$ o las copias asignadas si $i\notin L$. Un original no es exigido dos veces, por la unicidad de la recta que lo une con $i$. Una copia no lo es porque atiende una sola petición. Las restantes letras de cada peso indexado por $x$ se ponen en sus posiciones restantes, incluso en la cola si corresponde. Solo quedan sueltas porque las rectas por $i$ con dos o más letras anteriores ya están todas usadas. Esta elección se hace por índices aun si los pesos empatan.

**Ventanas.** Al pasar de $i$ a $i+1$ la cola crece al final en $a_i$. Los cortes viejos se conservan salvo en las listas cuyo grupo inicial crece. Eso solo pasa si $i\in L$ e $i<\max L$. En tal caso, el grupo crece exactamente en la posición de $i$, de masa $a_i$. El único borde que puede desaparecer es el del fin del grupo anterior. Lo sirve el nuevo final, con diferencia $a_i$. Si varias listas crecen a la vez, sus longitudes totales permanecen fijas y los argumentos no interfieren.

La prueba conserva incluso las sumas formales. En cada transición, para cada corte viejo hay uno nuevo con el mismo vector de multiplicidades de índices o con una aparición adicional del índice de peso del centro anterior. Se puede detener la lectura inversa al quedar una recta. $\square$

## 4. Por qué no se puede restringir el orden automáticamente

La [clasificación de Fano](FANO_CORTES.md) da un ejemplo. Tomamos la primera fila con pesos $(21,22,23,24,25,26,27)$. Aquí $q=47$, $H=49$, $S=66$ y no hay empates. El orden puro falla. La ampliación tiene pila con ese mismo orden en los originales, para esos pesos y para todos los demás. En particular, borrar todas las copias y conservar el orden no da un método general. La [restricción cíclica](../../continuacion-ponderada/raiz/RESTRICCION_CICLICA.md) y el [Lema H′](PEGADOS_Y_DOMINANCIA.md) usan una separación de escalas. Con al menos una copia, su peso ya es mayor o igual que cualquier divisor común positivo de los pesos originales. La masa que se quita no puede ser menor que ese divisor.


**Intento descartado.** En el primer borrador se reutilizaban puntos nuevos mediante un coloreo bipartito y se trataba su restricción como si no tuviera ternas. Un grupo de tres copias en una recta con un centro deja una terna entre ellas. El coloreo por sí solo no proporciona una pila de esa restricción. Se separaron las copias de peticiones distintas y se probó el arranque por grupos. La cota anterior de orden cuadrático queda sin probar por ese argumento.

## 5. Mejora para rectas de hasta tres puntos

**Corolario.** Si todas las rectas tienen a lo sumo tres puntos, se pueden usar a lo sumo $n(n-3)$ puntos nuevos. En este caso las copias no contienen ternas. Se mantienen la uniformidad en los pesos y el orden prescrito.

**Prueba.** Con $n=3$ no hay ternas. Si $n\ge4$, tomamos $m=n-3$ copias de cada $x$ que tiene alguna posición reservada. Se tiene $t_x\le\lfloor(n-1)/2\rfloor\le m$. Para cada $x$ asignamos residuos distintos $h_x(L)$ módulo $m$ a las listas de $x$. Para la petición en $L$ con centro $i$, usamos la copia de $x$ de residuo
$$
 i+h_x(L)\pmod m.
$$

Las peticiones de un mismo centro para $x$ usan copias distintas. Las de una misma lista para $x$ también, ya que sus centros están entre $3$ y $n-1$. Dos rectas agregadas nunca repiten un par de copias. En efecto, los dos índices originales determinan la terna de origen y allí no se repite una copia. Tampoco se repite un par formado por un original y una copia. Queda probada la condición sobre los pares.

Al haber solo dos copias por recta agregada, las palabras del arranque son de letras sueltas. Podemos usar el orden de las listas concatenadas y añadir las copias sobrantes sin restricciones. En cada centro original se cumple exactamente la condición de realización del §3. Por lo tanto la prueba de las ventanas no cambia. $\square$

La idea del cálculo modular surgió en la revisión independiente. La restricción a ternas importa aquí. Con rectas mayores, las copias compartidas pueden participar en varias ternas de la restricción y haría falta resolver el arranque.

## 6. Controles y revisión

El [programa](control_ampliacion_real.py) enumera los sistemas etiquetados de tres a siete puntos, con todo tamaño de rectas. Para cada construcción solo verifica las ampliaciones de hasta doce puntos. Recalcula las clases de cada centro a partir de la geometría y verifica las ventanas con vectores de multiplicidades. En el [registro](control_ampliacion_real.log) hay 720 casos para la construcción general, incluidos 90 con ternas entre las copias, y 47 casos para la variante modular. Son controles de ejemplos. Las demostraciones no usan estos recuentos.

La [revisión independiente por IA](REVISION_AMPLIACION_REAL.md) abarca la prueba y el corolario. Se incorporaron la indicación sobre índices durante el arranque, la referencia a la proyección previa, el impedimento del divisor común y el cálculo modular.

**Continuación.** Admitiendo cruces entre rectas de copias, [Diseños transversales](TD_AMPLIACION.md) baja la cota general a $n(n-1)\sqrt n$. Para ternas sigue sirviendo la cota menor del §5.
