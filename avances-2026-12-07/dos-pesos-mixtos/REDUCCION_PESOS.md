# Parejas arbitrarias y columnas de separación en la inducción por colores

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide simple de rango tres con pesos enteros positivos. Usamos $T$ para los puntos ya insertados. Su masa es $D$ y su peso máximo es $B$. El color que agregamos consiste en $d\ge1$ puntos de peso $A>B$ y se llama $Q$. Su masa es $W=dA$. En este paso suponemos que toda recta de al menos tres puntos que corta a ambos conjuntos es una terna con **un** punto de $Q$. Las rectas internas de $Q$ pueden tener cualquier tamaño.

Cada terna aporta una pareja en $T$. Guardamos solo las frecuencias $c_{uv}$ de los pesos de sus dos extremos, para $u\le v$. Admitimos pesos iguales y no exigimos $u+v\le A+1$. Una lista de emparejamientos sobre copias de las letras de $T$ representa los datos si las frecuencias totales coinciden. Cada letra se usa a lo sumo una vez por emparejamiento. Entre emparejamientos se permiten repeticiones incluso de la misma pareja. Sea $\chi$ la menor longitud de una lista que representa los datos. En particular, $\chi$ nunca supera el número cromático de aristas del grafo simple de las parejas reales. Las $d$ listas de rayos originales dan $\chi\le d$.

**Teorema.** Supongamos que $T$ tiene un ideal puro $G_T$ de la serie del dual de su expansión que cumple
$$
 y+z\le D-B-1 \qquad ((x,y,z)\in G_T).
 \tag{I}
$$
Si $T$ no alcanza rango tres, usamos el ideal vacío. Basta cualquiera de las condiciones siguientes para obtener un ideal de la serie requerida sobre $T\cup Q$, puro de grado $W+D-3$ y con el nuevo invariante (I) de parámetros $W+D,A$. En rango menor que tres el ideal sigue vacío.

1. $\chi\le\lfloor 2d/3\rfloor$.
2. Hay solo dos pesos en $T$ y $\chi\le d-1$.

**Refuerzo para una base uniforme.** Si en $T$ no hay tres puntos colineales, se puede usar $\chi\le\lfloor 2(d+1)/3\rfloor$ en el primer caso. En el segundo caso desaparece toda condición sobre $\chi$. Este refuerzo usa un ideal propio de la base. Con dos pesos inferiores resuelve en particular todas las ternas $aaA,abA,bbA$ simultáneas en esa base, incluso todas las diagonales de un cuadrado latino.

El resultado se itera con cualquier cantidad de colores. Se admiten las bases de [INDUCCION_UNIVERSAL, §2](INDUCCION_UNIVERSAL.md). El refuerzo solo se aplica donde se pueda elegir de nuevo la base indicada. En §3 se da también una regla por bloques. Las cotas numéricas de los dos casos son suficientes.

## 2. El paso común

Escribimos una palabra de masa $D$ con las letras de $T$. Una composición de parejas se obtiene fusionando conjuntos disjuntos de dos letras contiguas y sumando sus pesos. Se puede usar otra palabra para cada columna. Para una composición $P$ sea $e_P(z)$ el primer extremo de parte estrictamente mayor que $z$, incluido $D$. La escalera $E(P)$ en $(z,y)$ tiene altura $D-e_P(z)$ en $0\le z<D$.

Buscamos una lista de $d$ composiciones de parejas $P_1,\ldots,P_d$ que represente las frecuencias dadas y cumpla
$$
 e_{P_i}(z)\le e_{P_{i+1}}(z)+A,\qquad
 \operatorname{pr}_{zy}G_T\subseteq E(P_d).
 \tag{V}
$$
Podemos usar columnas sin fusiones. La primera condición equivale a que cada extremo $l$ de $P_{i+1}$, incluido el total, tenga un extremo de $P_i$ entre $l$ y $l+A$, con ambos límites incluidos. Basta mirar $z=l-1$, donde el exceso es máximo en la parte.

Para $(i-1)A\le x<iA$ y $0\le z<D$ usamos
$$
 0\le y<(d-i)A+D-e_{P_i}(z).
$$
Añadimos $G_T+W e_x$ y $G_Q+D e_z$, con $G_Q$ dilatado por $A$ a partir de [D′](../../continuacion-2026-11-27/informe.md) en $Q$, vacío si corresponde. El cierre dentro del centro y hacia $T$ es (V). En $z=D-1$ queda altura $(d-i)A$. Al cruzar desde $G_Q$, el grado unitario $d-3$ limita la cantidad necesaria a lo sumo a $(d-i-1)A$ en toda columna que ocupa la pieza. Un maximal central debe estar al final del tramo en $x$, al final de una parte en $z$ y al tope en $y$. Su grado es $W+D-3$. Las piezas trasladadas son puras del mismo grado.

Con $[a]=1+u+\cdots+u^{a-1}$, la serie central es
$$
 [D]H_{E(A,\ldots,A)}+u^{W-A}[A]\sum_{i=1}^d H_{E(P_i)}.
$$
El primer término cuenta soportes con dos o más puntos de $Q$ y al menos uno de $T$. Para las listas reales, el segundo cuenta soportes con un único punto de $Q$ que generan al contraerlo. Usamos la [cuenta por soportes de COLORES, §2](COLORES.md). Cada fusión de letras de pesos $v,w$ modifica el segundo término quitando exactamente
$$
 u^{W+D-A-v-w}[A][v][w].
$$
En efecto, se pierde el rectángulo de lados $v,w$ con vértice inicial en grado $D-v-w$. Las fusiones disjuntas quitan rectángulos disjuntos. La escalera sin fusiones tiene la misma serie en cualquier orden por la fórmula de escaleras de D′. Esto justifica que solo importen las frecuencias globales. Las dos piezas trasladadas cuentan los soportes internos.

El nuevo invariante se sigue en el centro de $e_{P_i}(z)\ge z+1$. En el traslado de $T$ usamos $y+z\le D-3$ por el grado. En el de $Q$ se tiene $y+z\le D+(d-1)A-2$ por dilatación. Si el conjunto total no genera rango tres, la cuenta por soportes da cero, por lo que el conjunto construido es vacío.

## 3. Dos emparejamientos y una columna de separación

**Observación.** Una columna sin fusiones admite detrás cualquier otra. En efecto, sus extremos satisfacen $e_P(z)\le z+B$. También admite como última columna la cara de $G_T$ por (I). Y después de una columna cualquiera se puede poner la palabra individual de esa columna en el mismo orden. Abrir una pareja adelanta un extremo a lo sumo en $B$.

Para dos emparejamientos sucesivos $M,N$ sobre $T$ se puede elegir el orden de ambas columnas de modo que valga la primera condición de (V). Usamos la idea de [DOS_FILAS](../rl/DOS_FILAS.md) con ambas poblaciones idénticas. La unión de los emparejamientos consta de caminos, ciclos pares y puntos aislados. Una pareja común da un ciclo de dos aristas. En cada camino leemos en ambas columnas las letras en orden de recorrido, fusionando las parejas que corresponden. Cada extremo de la segunda columna es extremo de la primera o atraviesa una pareja, en cuyo caso alcanza avanzar una letra. Las componentes se concatenan en el mismo orden y no hay desfase entre ellas.

En un ciclo elegimos un vértice de peso mínimo $v_1$ y recorremos los vértices $v_1,\ldots,v_{2s}$ empezando por una arista de $N$. En la segunda columna van las parejas $(v_1,v_2),(v_3,v_4),\ldots$. En la primera van $(v_2,v_3),(v_4,v_5),\ldots,(v_{2s},v_1)$. Después de $j<s$ parejas la suma de la primera menos la de la segunda es el peso de $v_{2j+1}$ menos el de $v_1$, entre cero y $B$. Al final coinciden. Esto prueba (V) entre las dos columnas.

Agrupamos los $\chi$ emparejamientos en parejas sucesivas, permitiendo un último suelto. Tras cada grupo insertamos una columna sin fusiones abriendo la última palabra de ese grupo. Son $\chi+\lceil\chi/2\rceil$ columnas. Caben exactamente cuando $\chi\le\lfloor2d/3\rfloor$. Las columnas adicionales sin fusiones pueden ir al principio. Si $\chi=0$ se usan solo columnas individuales. Esto prueba el caso 1.

**Variante por bloques.** En lugar de un emparejamiento se admite una sucesión de subemparejamientos de un mismo emparejamiento sobre las letras, en cualquier orden. Se suman sus frecuencias reales, no las del emparejamiento contenedor. Se fija el orden del emparejamiento contenedor y se abren las parejas ausentes. Dentro de esa sucesión el salto es a lo sumo $B$. Para unir dos sucesiones, se aplica el argumento de caminos y ciclos a los contenedores. La última columna de la primera sucesión debe usar todas las parejas de su contenedor o un subconjunto, y la primera de la segunda debe usar todas las de su contenedor. Así solo se adelantan extremos de la columna anterior y no se crean nuevas exigencias en la posterior. Al terminar la segunda sucesión se inserta la columna de separación como antes. Se admite también una sucesión sola y su columna de separación.

Por ejemplo, si todas las ternas superiores tienen pesos $a,b,A$ con $a<b<A$ y en $T$ hay $m,n$ letras de pesos $a,b$, basta un total $R\le(d-1)\min(m,n)$. Las demás letras de $T$ pueden tener cualquier peso inferior a $A$. Usamos $d-1$ subemparejamientos de una única lista de $\min(m,n)$ parejas y una columna de separación.

## 4. Dos pesos inferiores

Sean $a<b<A$, con $m,n$ letras de pesos $a,b$. Para $l=d-1\ge1$ tomamos los $\chi\le l$ emparejamientos y los completamos con vacíos hasta $l$. Denotamos por $P,Q',R$ los totales de parejas $aa,bb,ab$. Si las cantidades de parejas mixtas en cada columna son $r_i$, se cumple
$$
 0\le r_i\le\min(m,n),\quad \sum r_i=R,\quad
 \sum_i\lfloor(m-r_i)/2\rfloor\ge P,\qquad
 \sum_i\lfloor(n-r_i)/2\rfloor\ge Q'.
$$
Estas condiciones enteras también son suficientes para representar los datos en $l$ columnas. Las parejas puras se reparten independientemente hasta las capacidades indicadas. Si dos $r_i$ difieren en al menos tres pasamos dos unidades del mayor al menor. Esto conserva las paridades individuales, los límites y las capacidades. Termina porque disminuye la suma de cuadrados. La amplitud queda a lo sumo dos.

Ordenamos por $r_i$ decreciente y usamos en cada columna primero los bloques de masa $a,2a$, después los $r_i$ de masa $a+b$ y por último los de masa $b,2b$. Por [ESCALONES, §§2 y 3](ESCALONES.md), las caídas interiores de a lo sumo dos garantizan (V), ya que $2\le1+\lfloor b/a\rfloor$. La última transición se hace abriendo la palabra anterior en su propio orden. Esta columna individual final recibe la proyección por (I). No hace falta que esa palabra separe los dos colores. Así se evita la exigencia de un último salto pequeño hasta el valor cero en ESCALONES. Con $d=1$ y $\chi=0$ basta una columna individual. Esto prueba el caso 2.

## 5. Cómo ahorrar la última columna en una base uniforme

Sea $T$ uniforme, es decir, sin tres puntos colineales. Usamos una palabra de sus pesos con extremos $s_i$ y masa $D$. En coordenadas $(z,x,y)$ tomamos el ideal $U$ generado por las cajas de lados
$$
 (s_i,\ s_j-s_i,\ D-s_j)\qquad(1\le i<j\le |T|-1).
$$
Es vacío si hay menos de tres letras. Todos los máximos tienen grado $D-3$. En $s_{i-1}\le z<s_i$ la sección es la escalera de las letras posteriores, de masa $D-s_i$. Basta tomar el menor corte que permite ese $z$, porque con cualquier corte posterior el lado central solo disminuye. Por borrado y contracción, o por soportes clasificados según la primera letra usada, la serie es la del dual del uniforme ponderado.

La proyección en $(z,y)$ cabe en la escalera de **cualquier** composición que fusione parejas disjuntas de la palabra. En efecto, la caja de índices $i,j$ necesita un extremo entre $s_i$ y $s_j$. Una fusión de parejas disjuntas no puede borrar dos extremos consecutivos. Eso basta.

Eliminamos ahora la última columna de separación de §3. Si hay un último grupo de dos emparejamientos, se calcula su orden por el argumento de caminos y ciclos. La base uniforme se elige **después**, sobre la palabra desagrupada de la última columna. No necesita (I) porque se verificó directamente la segunda condición de (V). Si $\chi>0$ el costo baja a $\chi+\lceil\chi/2\rceil-1$ y se obtiene el umbral $\lfloor2(d+1)/3\rfloor$. Con dos pesos inferiores podemos usar directamente $l=d$ en §4, sin separación final. La lista real garantiza la capacidad para esas $d$ columnas. Así queda probado el refuerzo. El nuevo ideal sí satisface (I) por §2.

## 6. Otras bases por intervalos de una palabra

La última observación se extiende a cualquier ideal de la serie pedida contenido en $U$ que sea puro de grado $D-3$, o vacío si $T$ no alcanza rango tres. Una manera de obtenerlo es partir la palabra en intervalos de letras disjuntos. Supongamos que todas las rectas de $T$ de al menos tres puntos están contenidas en algún intervalo de la partición. En cada intervalo $I$ pedimos un ideal $G_I$ para su restricción, contenido en su propio uniforme $U_I$ con la palabra inducida. Se exige que $G_I$ sea puro de grado igual a la masa del intervalo menos tres, o vacío en rango menor. Basta, por ejemplo, que el intervalo sea monocromo o colineal. En el primer caso D′ dilatado está contenido en el símplice unitario dilatado, que es $U_I$. En el segundo usamos el ideal vacío.

Sean $L_I,R_I$ las masas estrictamente antes y después del intervalo. Sustituimos en $U$ el conjunto
$$
 (L_I,0,R_I)+U_I
$$
por $(L_I,0,R_I)+G_I$ en las coordenadas de §5. El conjunto sustituido es exactamente la intersección de $U$ con $z\ge L_I,\ y\ge R_I$. En efecto, toda caja que alcanza esos dos umbrales tiene ambos cortes internos al intervalo. Al recortarla se obtiene la caja local desplazada. Para intervalos distintos las regiones son disjuntas.

Antes de la sustitución, $U$ es la unión de las cajas con ambos cortes internos a algún intervalo y las demás cajas. Una caja de este segundo grupo no alcanza los dos umbrales de ninguna sustitución. Por tanto permanece entera. Las partes de las cajas internas que quedan fuera de los umbrales también se conservan si están cubiertas por las cajas del segundo grupo. En efecto, si $z<L_I$ reemplazamos el primer corte interno por el corte anterior al intervalo. Si $y<R_I$ hacemos lo análogo con el segundo corte y el fin del intervalo. Cuando se necesita tal reemplazo, la frontera correspondiente existe y es propia. El lado central no disminuye. Así todo punto conservado pertenece a una caja entera del segundo grupo o a un ideal local desplazado.

Los descensos desde un traslado local que lo abandonan por abajo caen en la región no sustituida. Ningún otro intervalo puede contenerlos, ya que las dos letras extremas del punto siguen dentro del intervalo o pasan a lados opuestos de una de sus fronteras. Se obtiene un ideal puro de grado $D-3$. La serie cambia exactamente por la suma de las diferencias locales trasladadas en $L_I+R_I$. Es el cambio de los soportes generadores al introducir las dependencias internas de los intervalos. Por tanto el ideal buscado está contenido en $U$.

Esta variante requiere que la palabra de la última columna respete los intervalos indicados. No se puede elegir una palabra nueva tras separar en intervalos sin volver a probar la inclusión.

## 7. Límites

El costo de la separación puede ser necesario para este argumento. Si $T$ tiene $m$ puntos de cada uno de dos pesos y los $d\le m$ centros ven $m$ parejas mixtas cada uno, la cuenta $dm$ obliga a $\chi=d$. Se realiza con $d$ diagonales distintas de un cuadrado latino. En la base uniforme lo resuelve §5. Si los dos colores inferiores son rectas largas, no siempre se pueden mantener juntos por intervalos a la vez que se hacen contiguas todas las parejas de la columna final. Con dos intervalos de un solo color solo hay una frontera entre ambos.

**Otro intento fallido.** Ordenar las parejas por su integrante menor no basta, en general, para hacerlas caber sobre una cara fija de letras individuales con descuento $B$. Por ejemplo, usá cinco letras de peso 4 y cinco de peso 5, todas en parejas mixtas. La siguiente lista sin parejas y en orden creciente tiene extremos $4,8,12,16,20,25,30,35,40,45$. En el corte $12$ el siguiente extremo de parejas es $18$, que supera $12+5$. Este fallo afecta a esa comparación concreta. La columna de separación usa la palabra que viene de abrir las parejas.


## 8. Comprobación

Ejecutamos `python3 -B control_reduccion_pesos.py` por la cola. Se controlaron 24 ejemplos. Fueron nueve con dos pesos inferiores y base uniforme, seis con dos rectas inferiores y columna de separación, tres con intervalos y seis con un ciclo y un camino. Estos últimos se repartieron por mitades entre los casos con y sin separación final.

Para cada ejemplo se verificó la serie contra las rectas reales, el cierre, la pureza, las transiciones y el invariante de salida. Se contaron 566 580 monomios en los ideales finales y 100 664 en las bases de entrada, sumados sobre las instancias. Es un control finito de la construcción. La prueba está en §§2 a 6.

[Revisión independiente de la reducción](REVISION_REDUCCION_PESOS.md).
