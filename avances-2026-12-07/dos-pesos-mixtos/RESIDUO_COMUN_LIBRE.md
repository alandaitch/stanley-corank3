# Un mismo residuo sin cota sobre la diferencia de los pesos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea un matroide simple de rango tres en el que todas las rectas tienen hasta tres puntos. Hay $n$ ordinarios de peso entero positivo común $w$ y $r\ge1$ marcas de pesos enteros mayores que $w$. Suponemos que los pesos de las marcas son congruentes entre sí módulo $w$. Para los cálculos dividimos los pesos por $w$. Sea $B$ el mínimo de los pesos normalizados de marcas, $M$ su máximo y $D=M-B$. Así $D$ es entero. Ponemos $c=B-\lfloor B\rfloor$.

**Teorema.** Basta
$$
 n\ge(2D+9)r+4
$$
para que el vector $h$ del dual de la expansión sea una O-sucesión pura. No hay condición sobre $D$ en relación con $B$. La prueba es a mano.

El caso $c=0$ ya sale con mejor cota por [DOS_MARCAS_POR_POSICION](DOS_MARCAS_POR_POSICION.md). En adelante $0<c<1$. Los pesos de las marcas son al menos $1+c$. A diferencia de [RESIDUO_COMUN](RESIDUO_COMUN.md), puede ocurrir que dos marcas reunidas pesen menos que una marca sola. Para controlar los cortes importa si una pareja empieza antes o después de una parte con una sola marca. Todas las dimensiones de las losas se multiplican por $w$ al volver a los pesos originales.

Para $r=1$ se usa la prueba del último párrafo de §5 de [POSICIONES_FRACCIONES](POSICIONES_FRACCIONES.md), que solo usa $n\ge3$ en ese caso. Suponemos $r\ge2$.

## 2. Las filas y las unidades

Escribimos los pesos de las marcas en orden no creciente $a_1,\ldots,a_r$. Ponemos
$$
 W=r(D+4),\qquad T=W+2,\qquad n\ge2T+r .
$$
Usamos $T$ pivotes ordinarios, luego las $r$ marcas en orden y después los demás ordinarios salvo dos. El balance es el de [POSICIONES_FIJAS](POSICIONES_FIJAS.md), §2, con los pesos originales. Una terna se paga con una fusión de dos letras en el piso de la tercera. Para las ternas de al menos dos marcas usamos como pivote la primera marca. Si $f_i$ cuenta las ternas con la marca $i$ y dos ordinarios, pagamos $\min(T-1,f_i)$ de ellas en los primeros pisos ordinarios con la marca fusionada a una unidad. Las demás se pagan en su propio piso con parejas de unidades.

En un piso de marca, una parte marcada es una marca sola, una marca fusionada con una unidad o una pareja de marcas fusionadas. Sea $d'$ la cantidad de unidades dentro de esas partes. Si $d_i$ cuenta las ternas con la marca pivote $i$, otra marca y un ordinario, resulta $d'\le d_i\le r-1$ y $2f_i+d_i\le n$. Como en RESIDUO_COMUN, §2, hay al menos
$$
 n-T-d'-2(f_i-T+1)^+\ge T-2=W
$$
unidades ordinarias sueltas. Así podemos dejar un segmento de todas las marcas posteriores y $W$ unidades en total, medidas incluyendo las unidades dentro de partes marcadas. Se completa con unidades sueltas. Todas las parejas ordinarias del piso irán después de ese segmento. Justificamos el espacio en §3.

Un pivote nuevo de peso $b$ exige que un corte nuevo $l$ tenga un corte anterior en $[l,l+b]$. Una parte anterior de largo $h>b$ con inicio $x$ solo prohíbe cortes en $(x,x+h-b)$. La ausencia de cortes nuevos en todos esos intervalos basta porque una ventana fallida tendría que caber estrictamente en una parte anterior.

## 3. Orden de bloques y posiciones

Para una parte marcada llamamos **masa de marcas** a su peso sin la eventual unidad ordinaria. Reunimos las partes en bloques de esta manera.

- Cada pareja fusionada de marcas forma un bloque indiviso.
- Ordenamos las partes de una sola marca por masa de marcas no creciente. En los empates van primero las fusionadas con una unidad. Agrupamos de dos en dos en ese orden, conservando el corte interno. Si queda una parte sola forma el bloque incompleto.

El valor de un bloque es la masa de marcas de su primera parte. En particular para una pareja indivisa es la suma de sus dos pesos. En cualquier bloque el valor es al menos el peso de cada una de sus marcas.

Supongamos que quedan $m=r-i>0$ marcas en el piso de la marca $i$. Sea $b=a_{i+1}$ el mayor de sus pesos. Damos **prioridad** a cada bloque de dos partes ambas de masa $b+1$, es decir, dos marcas de peso $b$ fusionadas cada una con una unidad. Ponemos primero todos esos bloques. Ordenamos los demás por valor no creciente, dejando el incompleto al final de los empates. El incompleto, si existe, queda después de todos los bloques de dos partes. Por tanto después de él solo puede haber parejas indivisas de valor a lo sumo $b$.

Los índices de bloque son $j=1,\ldots,\lceil m/2\rceil$. Definimos
$$
 S_j=1+(2M+8)(j-1).
$$
La disposición ordinaria es la siguiente.

1. Si el bloque es una pareja indivisa, empieza en $S_j$.
2. Si empieza por una sola marca de peso $x$, esa primera parte termina en $S_j+x$. Empieza en $S_j-1$ si lleva una unidad y en $S_j$ en otro caso. La segunda parte, si existe, va inmediatamente después, sin perder el corte.
3. Una pareja indivisa que se encuentra después del bloque incompleto empieza en $S_j-c$ en lugar de $S_j$.

Usamos dos posibles ajustes, elegidos mirando el piso anterior cuando también es de marca. Se refieren siempre al mismo índice $j$.

- **Ajuste a la izquierda.** Si la pareja actual va después del incompleto y el bloque anterior de índice $j$ empezaba por una sola marca fusionada con una unidad de masa total $b_{\rm ant}+1$, usamos $S_j-1-c$ en vez de $S_j-c$. Aquí $b_{\rm ant}$ es el peso mayor que quedaba en el piso anterior.
- **Ajuste a la derecha.** Si el bloque anterior de índice $j$ tenía prioridad y el actual es una pareja indivisa de masa estrictamente entre $b_{\rm ant}$ y $b_{\rm ant}+1$, empieza en $S_j+1$. En §4 se comprueba que en este caso la pareja no está después del incompleto.

Estos ajustes no se acumulan. Solo se hacen respecto de la posición $S_j$ en ese mismo piso. En todos los casos el inicio está entre $S_j-2$ y $S_j+1$ y es no negativo. Para $j=1$ nunca hay ajuste a la izquierda.

### Integridad de los huecos

Antes del bloque $j$ pasaron $2(j-1)$ marcas salvo si ya se pasó el incompleto, en cuyo caso pasaron $2(j-1)-1$. El peso total anterior de esas marcas es congruente módulo uno con $S_j$ o $S_j-c$ respectivamente. Todos los ajustes adicionales son enteros. Los huecos son de longitud entera no negativa porque el bloque mide a lo sumo $2(M+1)$ y las posiciones nominales distan $2M+8$.

Sea $l=\lceil m/2\rceil$. El último extremo es a lo sumo $2Ml+8l-4$. Descontando al menos $mB$ por las marcas, si $m$ es par se gastan a lo sumo $mD+8l-4$ unidades. Si es impar y el incompleto es último, su ancho es a lo sumo $M+1$, lo que ahorra al menos $M+1$ en la cuenta y da a lo sumo $mD+8l-4$ también. Si el incompleto no es último, detrás suyo hay una pareja indivisa de masa al menos $2B$ y a lo sumo $M$. Entonces $B\le D$ y bastan $(m+1)D+8l-4$ unidades. Como $m\le r-1$ y $8l\le4r$, siempre alcanza $W$. Completamos todo el segmento con unidades como en §2. Para $m=0$ basta el segmento de $W$ unidades.

## 4. La ventana de una marca a la otra

Usamos $b$ para el peso de la marca que se borra al pasar del piso anterior al nuevo. Es el máximo que quedaba en el piso anterior.

**Observación de orden.** Si al pasar entre los pisos sobreviven al menos $2j-1$ marcas de peso al menos $t$, el bloque nuevo de índice $j$ existe y su valor es al menos $t$. En efecto, hacen falta al menos $j$ bloques para alojarlas. Cada uno de esos bloques tiene valor al menos $t$. Los bloques prioritarios tienen el mayor peso individual que queda, también al menos $t$. Por el orden elegido se obtiene la afirmación. Además, si el bloque nuevo $j$ va después del incompleto, su valor es al menos $t+B$. Alguna de esas marcas debe ir en el bloque $j$ o después, y allí solo hay parejas indivisas, de valores no crecientes.

### 4.1. Parte anterior de dos marcas

Si la pareja anterior tiene masa $h>b$ y está en el índice $j$, las primeras $j$ posiciones de ese piso contienen dos marcas de peso al menos $t=h-b$ cada una. Para los bloques prioritarios vale porque $h\le2b$. Los otros son parejas indivisas de masa al menos $h$, dado que una parte de una sola marca tiene valor a lo sumo $b$. Al borrar la marca de peso $b$ sobreviven al menos $2j-1$ de esas marcas. Sirve la observación.

La pareja anterior no podía estar después del incompleto porque allí las masas no superan $b$. Si empezaba en $S_j$ se necesita cubrir desde $S_j$ hasta $S_j+t$. El primer componente nuevo llega a ese extremo por la observación. Si está después del incompleto mide al menos $t+B$, que absorbe el retroceso $c<1$ de su inicio. No puede recibir el ajuste adicional a la izquierda ni el ajuste a la derecha porque el bloque anterior era una pareja indivisa.

Falta el caso en que la pareja anterior empezaba en $S_j+1$. Esto solo pudo ocurrir tras un bloque prioritario dos pisos atrás. Había dos marcas de aquel peso máximo en dicho bloque. Al borrar una marca de ese peso quedaba otra del mismo peso, por lo que aquel máximo era también $b$. La pareja que se adelantó tiene por tanto masa $h=b+c$ por la congruencia módulo uno. Ahora $t=c$. Hay que cubrir el intervalo entre $S_j+1$ y $S_j+1+c$. Toda primera parte nueva que empiece en $S_j$ o $S_j-1$ termina al menos en $S_j+B\ge S_j+1+c$. Después del incompleto basta incluso la cota $2B-c\ge1+c$ sobre el alcance desde $S_j$. Esto cubre también ese intervalo.

### 4.2. Parte anterior de una sola marca

Solo hay prohibición si llevaba una unidad y su marca pesaba $b$. En efecto, todos los pesos de las marcas difieren entre sí en enteros.

Si esa parte era primera de su bloque, su intervalo prohibido es $(S_j-1,S_j)$. Cuando el bloque nuevo $j$ no va después del incompleto, los cortes anteriores a su comienzo y próximos a él difieren de $S_j$ en enteros. En efecto, han pasado $2j-2$ marcas y el bloque previo termina a más tardar en $S_j-5$. La primera parte del bloque nuevo termina después de $S_j$. Por tanto no se pide ningún corte prohibido. Si el nuevo bloque va después del incompleto, su pareja usa el ajuste a la izquierda y empieza en $S_j-1-c$. Al medir al menos $2B$ cubre todo el intervalo. Si ya no hay bloque $j$, había $2j-1$ marcas y ahora quedan $2j-2$. Sus bloques no pasan de $S_j-5$ si hay alguno. Todos los cortes siguientes son congruentes a $S_j$ módulo uno, también en la cola ordinaria. Se cubre así la parte primera.

Si la parte era segunda, la primera también pesaba $b+1$ por nuestro criterio de empates entre las partes de una sola marca. Ese bloque tenía prioridad. Las primeras $j$ posiciones llevaban dos marcas de peso $b$ cada una. La segunda parte prohíbe el intervalo
$$
 (S_j+b,S_j+b+1).
$$
Sobreviven al menos $2j-1$ marcas de peso $b$. El bloque nuevo $j$ tiene valor al menos $b$ y no va después del incompleto, pues allí por la observación debería alcanzar $b+B$ pese a no superar el nuevo máximo individual $b$. Esto justifica también que los ajustes de §3 no se solapan.

Si el bloque empieza con una sola marca, es de peso $b$ y el corte de su primera parte queda en $S_j+b$. Si hay otra parte mide más de una unidad. Si era la única, inmediatamente después hay una unidad de hueco o se sigue con la cola ordinaria, pues el próximo bloque no puede empezar antes de $S_j+2M+6$. Todos los casos evitan el intervalo prohibido. Si el bloque es pareja indivisa de masa al menos $b+1$, empieza en $S_j$ y alcanza el extremo derecho de ese intervalo. Si la masa está estrictamente entre $b$ y $b+1$, el ajuste a la derecha la sitúa en $S_j+1$. Como $b>1$, la pareja cubre el intervalo entero. La masa de una pareja indivisa no puede ser exactamente $b$ por $0<c<1$.

### 4.3. Parejas ordinarias

Las parejas ordinarias están todas después del segmento de $W$ unidades y los pesos de las marcas. En el paso al nuevo piso, ese segmento pierde exactamente $b$ de masa. Sea $x$ el comienzo de una pareja anterior. Los cortes nuevos a partir de $x$ tienen forma $x-b+z$ con $z$ entero. No puede haber uno en $(x,x+2-b)$, porque exigiría $b<z<2$ y $b>1$. Esto cubre también los pesos de pivote entre uno y dos.

## 5. Los pisos de pivote ordinario

En cada piso $s=1,\ldots,T$ reservamos un intervalo de tamaño $a_i+1$ por marca, en orden fijo. En los primeros $\min(T-1,f_i)$ pisos ese intervalo constituye una parte. Después se divide en $a_i,1$. Tras todos los intervalos hay $n-s-r$ unidades antes de las fusiones. En el último piso del prefijo dejamos sin fusionar las primeras $W$ de esas unidades. Podemos hacerlo pues $n-T-r\ge T$.

Las ventanas dentro del prefijo se cumplen. Abrir un intervalo deja el nuevo corte a una unidad de su extremo anterior. En la porción posterior a las marcas todos los cortes se encuentran en la misma clase módulo uno de piso a piso. Una pareja ordinaria no prohíbe allí ningún corte nuevo.

Al pasar al primer piso de marca, el nuevo pivote es de peso $M$. Ninguna marca anterior está fusionada, de modo que las partes de una marca no prohíben cortes. Sea $A$ la suma de los pesos normalizados de las marcas. Si había una pareja ordinaria, empieza en algún $x\ge A+r+W$. En el primer piso de marca el segmento de marcas y $W$ unidades termina en $A-M+W$. Todo corte nuevo a partir de $x$ tiene la forma $x-M+z$ con $z$ entero. Como en §4.3, no cae en $(x,x+2-M)$. Finalmente, desde el último piso de marca solo hay partes de una o dos unidades. El sufijo de pivotes ordinarios cumple la ventana por integridad.

Quedan $V$ ternas de ordinarios, con $3V\le\binom n2$. Para pagarlas usamos parejas en los espacios libres del prefijo y el sufijo. La suma de sus longitudes es
$$
 \binom n2-rT-W-1 .
$$
En efecto, los pisos de pivote ordinario tienen de $n-1$ a dos ordinarios posteriores. Hay que descontar las reservas de las marcas y la del último piso del prefijo. Por paridad se pierde a lo sumo una unidad por cada uno de los $n-2$ pisos. No fusionamos las dos unidades del piso final. Así caben al menos
$$
 \frac{\binom n2-rT-W-n-1}{2}
$$
parejas. Alcanza porque $n\ge2T+r\ge9r+4\ge22$, de modo que
$$
 rT+W+n+1\le n^2/18+3n/2+1\le n(n-1)/6 .
$$

Cada piso tiene al menos dos partes. En los pisos de marcas hay al menos $W$ unidades sueltas. En el prefijo hay al menos $T$ unidades después de los intervalos de marca antes de formar parejas. En el sufijo se respetó la restricción en la última fila. Se satisfacen el balance de serie y las ventanas. Al volver a los pesos originales y tomar el espesor de cada pivote, todas las esquinas máximas tienen grado igual al peso total menos tres. Esto prueba el resultado. $\square$

## 6. El problema de un corte interno

No basta con iniciar todas las parejas indivisas en la posición nominal cuando aún no se pasó el incompleto. Por ejemplo, con $w=10$ se pueden tener dos marcas de peso normalizado $2{,}3$ y dos de peso $1{,}3$ después de borrar una marca de peso mayor. En ese piso cada una de las dos marcas más pesadas se fusiona con un ordinario. Al borrar una de ellas las dos más livianas se fusionan entre sí. Son tres ternas compatibles, sin repetir ningún par de puntos.

El primer bloque inicial tiene prioridad. Su segunda parte prohíbe cortes en $(S_1+2{,}3,S_1+3{,}3)$. El bloque siguiente de índice uno es la pareja de masa $2{,}6$ porque supera a la marca restante de peso $2{,}3$. Su final nominal estaría estrictamente en el intervalo prohibido. De ahí el ajuste a la derecha de §3.

Con residuos distintos puede haber partes de una sola marca que prohíban cortes pese a tener peso de marca menor que $b$. También cambia el residuo de los huecos según las identidades de las marcas anteriores. La prueba usa el residuo común en ambos pasos.

[Revisión independiente](REVISION_RESIDUO_COMUN_LIBRE.md).
