# Revisión de las tres paredes para emparejamientos

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Releí [TRES_EMPAREJAMIENTOS](TRES_EMPAREJAMIENTOS.md), §§1 a 8. Es suficiente la hipótesis de que ninguna pareja figure en los tres emparejamientos. Solo se usa para elegir una pared sin la pareja de los dos puntos designados de mayor peso. Una pareja repetida en los otros dos colores da un ciclo de dos aristas. Las comprobaciones siguientes son a mano.

## 1. Qué hay que verificar

Tomé un núcleo uniforme de rango tres con masa $W$ y pesos positivos. Distingo puntos de sus pesos por el contexto. Para el orden de borrado $p_1,\ldots,p_{n-2}$, con terminales $q,r$, escribo $P_i=\sum_{j\le i}p_j$ y $p=p_1$. La primera palabra de la pila pesa $W-p$. Tiene extremos $q,r$. Cada palabra siguiente se obtiene al borrar una letra interior, la del pivote correspondiente.

El piso $P_{i-1}\le x<P_i$ lleva en $(y,z)$ los rectángulos de lados $t,W-P_i-t$ por los cortes propios de su palabra. Cada corte de la palabra acortada corresponde a un corte anterior con la misma suma o con la letra borrada de más. Eso prueba anidamiento. En la esquina de cada caja las coordenadas suman $W-3$. El polinomio es el del dual del núcleo. Al separar los soportes que generan según su primer pivote tocado, queda para ese pivote el factor $u^{P_{i-1}}[p_i]_u$ por la serie de la contracción de los puntos posteriores. La contracción es de rango dos y sus partes son precisamente las letras restantes. Sin pivotes solo quedan dos clases, que no generan.

Así bastan tres pruebas de cortes.

- En $(y,z)$ basta para cada corte propio $t$ de la primera palabra un corte de la pared entre $t$ y $t+p$.
- La anchura máxima en $z$ en el piso $i$ es $W-P_i-q$. En $(x,z)$ basta un corte entre $P_i$ y $P_i+q$. En $(x,y)$ se usa $r$ en lugar de $q$.
- Todos los cortes así obtenidos son propios. En la primera pared $0<t$ y $t+p<W$. En las otras dos $0<P_i$ y $P_i+q\le W-r<W$, o la cota simétrica.

Intercambiar el orden de los terminales e invertir la primera palabra y su pared intercambia las holguras de las dos paredes laterales.

## 2. Pared de la primera palabra

Sean $A,B,C$ tres puntos de mayores pesos ordenados, desempates fijos. El primer emparejamiento evita el par $A,B$. El conjunto de los tres puntos elegidos como $p,q,r$ es $\{A,B,C\}$. Todo punto restante pesa a lo sumo cada uno de los tres.

Si los terminales están en grupos distintos, se ponen estos grupos en los extremos, con $q$ primero y $r$ último entre las letras. Se borra $p$. Las fronteras entre grupos dan diferencias cero o $p$ según se haya cruzado el grupo de $p$. Un corte a mitad de pareja antes de ese grupo se completa pagando la letra siguiente, de peso a lo sumo $p$. No puede ser $r$ porque su grupo es último. Después del grupo de $p$ se regresa a la frontera previa, con diferencia $p$ menos la letra recién leída. Esa letra no es $q$, cuyo grupo era primero. El grupo que contenía $p$ deja a lo sumo una letra y no exige cortes internos. Si queda vacío, una sola de las fronteras contiguas basta.

Si los terminales forman pareja, los nombro con $q\ge r$. Entonces $p\ge r$, pues la pareja $A,B$ se excluyó. Se usa la pared que empieza por el par de terminales y termina en el grupo de $p$. La palabra empieza en $q$, sigue con las letras de los grupos de en medio, luego el compañero de $p$ si existe y al final $r$. Tras $q$ y tras cada grupo interno completo el corte de la pared adelanta $r$. En una pareja partida por el corte se resta el peso de la primera letra al adelanto. Lo mismo sucede con el compañero de $p$. Son letras de peso a lo sumo $r$. El adelanto está siempre en $[0,p]$.

## 3. Pagos en ciclos alternantes

Completé los otros dos emparejamientos por separado en cada componente alternante, como en [CICLOS_DE_DOS_CENTROS](../../continuacion-ponderada/local/CICLOS_DE_DOS_CENTROS.md). Se admiten aristas auxiliares y vértices de peso cero. En cada color se lee una arista como un bloque de masa igual a la de sus dos extremos. El orden de consumo de sus aristas será el orden de los bloques. El adelanto es la masa consumida menos la de los pivotes ya tomados. Las aristas sobrantes se agregan al final. Deshacer las auxiliares, separando letras y omitiendo ceros, conserva los cortes de suma estrictamente entre cero y $W$. Si se omiten pivotes de peso cero subsiste el corte visto en el instante de cada pivote real.

**Tramo positivo.** En un tramo procesado impar se pagan todas las aristas que lo tocan. En cada color sobra exactamente el peso del vecino externo de ese color. Si esos pesos son $u\le v$ y se agrega el vecino de peso $u$ sin pago, los adelantos pasan a $0,v-u$ en el orden de sus respectivos colores. En el segundo paso se completan todas las aristas incidentes al tramo ampliado, incluida la diferida aun si se avanzó por el otro lado. Se recupera la descripción para el nuevo tramo impar. Si solo queda un vértice en un ciclo, ambos adelantos son su peso. Al tomarlo se anulan.

En un camino entre terminales, cada vecino interior todavía disponible pesa a lo sumo ambos terminales. La única posible excepción era el pivote inicial, tomado al comienzo si está en ese camino. Por eso se puede elegir un interior en lugar de un terminal en los empates mientras falten dos o más interiores. Para la cota superior de un adelanto, el terminal mayor, si lo hay, solo aparece en su propio color de borde. Cada adelanto intermedio $v-u$ sigue en el color que tenía $v$. El peso menor de los terminales basta como cota para todos los vecinos interiores, también en los ciclos procesados antes de los caminos.

**Tramo negativo.** De los adelantos iniciales de cada color se descuentan ahora déficits. En un tramo procesado impar se pagan solo las aristas internas. Los déficits son los pesos de los extremos procesados que tienen su arista de ese color hacia afuera. El caso de un solo vértice da dos veces su peso, una por color. Supongamos que se agregan dos vértices por la derecha de pesos $a,b$. Sean $d,i$ los pesos previos de los extremos derecho e izquierdo en sus respectivos colores. Con el primer vértice se pagan las dos nuevas aristas, de pesos $d+a,a+b$. Los déficits pasan de $(d,i)$ a $(0,i-b)$. Con el segundo quedan $(b,i)$. Basta $b\le i$. El orden existe al revés, retirando dos vértices desde el lado cuyo extremo es más liviano hasta quedar uno. En cada paso los déficits son no negativos y no superan el mayor peso interior, que cabe en ambos créditos iniciales.

En un ciclo negativo se reserva un vértice, se procesa el camino impar restante y al tomar el reservado se pagan ambas aristas faltantes. Los dos déficits vuelven a cero. En un camino negativo entre terminales se dejan sin pagar las aristas de borde. El orden posterior de esas aristas en la pared no afecta los cortes previos.

## 4. Caminos con cantidad par de interiores

Queda el caso de dos terminales de paridad opuesta en el mismo ciclo. Se orienta un camino $U$ desde $q$ con aristas de borde rojas y el otro $V$ desde $r$ con bordes azules. Las parejas de interiores se toman en su orden en cada camino. La mezcla necesaria existe por inducción sobre el número total de parejas. Para la última se elige, entre las dos últimas disponibles, la de menor peso del segundo vértice. Al reponerla, su segundo peso no supera el segundo peso de la última pareja del otro camino. Si no hay tal pareja, la comparación es vacía.

Tras parejas completas, sea $u$ el segundo peso más reciente de $U$ y $v$ el de $V$. Los adelantos son $q-u,r-v$. Cuando en un camino no se tomó aún pareja, su adelanto es cero. Al añadir el primer vértice de una pareja de $U$, el pago rojo incluye al segundo anterior o a $q$ si se empieza. El rojo queda en $q$. El azul sube en el peso $u'$ del nuevo segundo. Si no hubo pareja de $V$, alcanza $u'\le r$. Si la hubo, alcanza $u'\le v$. Tras el segundo vértice se recuperan las fórmulas con $u'$ en lugar de $u$. Para $V$ se intercambian los colores y los terminales. Un camino sin interiores no consume su arista de terminal a terminal. El control sigue valiendo con cero parejas de uno o ambos caminos.

## 5. Elección de los terminales

- Si $A,B$ están en ciclos distintos y $C$ está con $A$, se toma primero $A$ y se dejan $B,C$ de terminales. El camino positivo va entre las dos copias de $C$.
- Si $A,B$ están separados y $C$ no está con $A$, el primer pivote es $C$ y los terminales son $A,B$. El camino positivo va entre las dos copias de $B$. Si $C$ está en un tercer ciclo, ese ciclo se procesa primero. En ambos casos de ciclos distintos se conserva el peso del menor terminal como crédito en ambos colores para el camino negativo del otro ciclo.
- Si los tres están en un ciclo, se toman como terminales dos de la misma paridad. Si $A,B$ están juntos y $C$ fuera, se eligen $A,B$ y se inicia en $C$. Con terminales de la misma paridad tienen que procesarse dos caminos de cantidad impar de interiores. Se toma positivo el que contenga al primer pivote si este pertenece al ciclo. Los dos bordes consumidos corresponden a colores distintos. Eso asigna las holguras laterales. Los ciclos externos pueden recorrerse en negativo entre los dos caminos, sin cambiar los créditos iniciales del segundo.
- La paridad opuesta solo hace falta con $C$ fuera. En ese caso se empieza en $C$ y se terminan los ciclos sin terminales antes de usar la mezcla de §4.

La orientación elegida para cada ciclo y el orden de borrado no condicionan el orden de las letras interiores en la primera palabra. Esas letras solo deben desaparecer en el orden de pivotes ya elegido.

## 6. Pegado

Para tres anclas independientes cuyas tres secantes mutuas evitan el núcleo, los emparejamientos sobre el núcleo son disjuntos en aristas. En efecto, dos puntos del núcleo en la misma pareja para dos anclas estarían en la secante de ambas. En [PAREDES_PONDERADAS](../../continuacion-ponderada/raiz/PAREDES_PONDERADAS.md) los tres parámetros $g_{ij}$ son cero. Las tres proyecciones anteriores bastan para el pegado con pesos arbitrarios en las anclas. Esta conclusión usa la posición general del núcleo y la ausencia de puntos suyos en las tres secantes indicadas.
