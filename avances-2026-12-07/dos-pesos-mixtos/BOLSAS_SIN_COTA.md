# Dos caras en bolsas de tamaño arbitrario

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Tomamos bolsas $Q_1,\ldots,Q_m$ de al menos cuatro puntos en un matroide simple de rango tres. Las bolsas cubren todos los puntos, las consecutivas tienen dos puntos comunes y las no consecutivas son disjuntas. Cada recta de tres o más puntos está contenida en una bolsa. Los pesos de los puntos son enteros positivos arbitrarios.

En cada bolsa llamamos **pares** a sus intersecciones con las bolsas vecinas. Las condiciones sobre los pares solo se imponen a los que existen.

**Teorema.** El vector $h$ del dual de la expansión es una O-sucesión pura si en cada bolsa se cumple al menos uno de los criterios siguientes. No hay cota para el número ni el tamaño de las bolsas.

1. Hay a lo sumo dos pesos distintos en la bolsa. Las rectas de cuatro o más puntos de esa bolsa están contenidas en la clase de peso menor. No hay condición sobre los pares.
2. Hay tres pesos distintos $\alpha>\beta>\gamma$ en la bolsa. Las rectas de cuatro o más puntos están contenidas en la clase de peso $\gamma$. Cada par tiene masa a lo sumo $\alpha+\gamma$. Además se requiere al menos una de las siguientes condiciones.
   - $\alpha\le\beta+\gamma$.
   - Un par está formado por dos letras de peso $\gamma$.
   - Cada par tiene una letra de peso $\alpha$ y otra de peso $\gamma$.
3. La bolsa tiene una pila real, o una pila virtual como en §2, en cualquier orden de inserción. El peso $f$ del último centro no supera la suma de los dos pesos menores entre los puntos anteriores. Cada par tiene masa a lo sumo $f+\mu$, donde $\mu$ es el mínimo de la bolsa. En particular, si todos los pesos están entre $\mu$ y $2\mu$ y la masa de cada par no supera $2\mu$, sirve cualquier pila de ese tipo, sin condiciones sobre sus centros.

También se pueden intercalar las bolsas de hasta siete puntos con solo ternas de [Dos caras](DOS_CARAS_ARBOL.md) y [Caras de Fano](CARAS_FANO.md). El criterio nuevo es local. Por ejemplo, se pueden elegir dos pesos comunes $\gamma<\alpha\le2\gamma$ y en cada bolsa un tercer peso $\beta_i$ estrictamente intermedio distinto de los de las demás. Cada unión se hace por una pareja de pesos $\gamma,\alpha$. Todas las ternas interiores son admisibles mientras se respeten las incidencias de un espacio lineal. Al variar $\gamma$ se obtiene un número sin cota de pesos distintos en la unión.

Usamos el pegado de [Dos caras, §§2–4](DOS_CARAS_ARBOL.md). Basta que el ideal de cada bolsa tenga una cara para cada uno de los dos pares, en los ejes $x,z$ respectivamente y con altura $y$. La palabra de cada cara debe ser una lista de los pesos individuales del complemento del par. Las piezas finales son vacías por el rango de los pares. En los extremos de la cadena solo se necesita una cara. Ninguna recta de tres o más puntos atraviesa un corte de la cadena tocando ambos lados exclusivos. Esto garantiza la aplicación del pegado y la transmisión de las caras restantes.

## 2. Cuánta precisión se necesita en cada fila

Sea $D$ la masa de la bolsa. Una cara por $x$ con palabra $W$ del complemento de un par equivale a que para cada punto del ideal haya un corte $q$ de $W$ con
$$
 x<q\le D-y-1.
$$
Se admite el corte final de $W$. De hecho, si existe tal $q$, puede tomarse el primer corte que supera $x$. Para la otra cara se usa $z$ en lugar de $x$.

Una pila se da aquí en orden de inserción, con las letras de pesos $w_1,\ldots,w_n$. Sea $P_j=\sum_{i<j} w_i$ y sea $\mu_j=\min_{i<j} w_i$ para $j\ge2$. Se admite una pila virtual siempre que sea un certificado puro de la serie de la bolsa y que su fila $j$ sea la escalera de una palabra en las letras anteriores, agrupadas en bloques no vacíos. Se admite que un tramo inicial de $c$ letras de peso común $\gamma$ esté sustituido por la dilatación de un ideal puro de grado $c-3$ en tres coordenadas, o por el ideal vacío si el rango es menor que tres. Ésta es la base monocroma de [Extremos](EXTREMOS_TIPOS.md). Las filas están anidadas y el tramo inicial encaja en la primera escalera posterior.

**Espesores en $y$.** La fila $j$ ocupa el intervalo de espesores $[D-P_j-w_j,D-P_j)$. Todo corte propio de su palabra mide entre $\mu_j$ y $P_j-\mu_j$. Por lo tanto las coordenadas $x,z$ son menores que $P_j-\mu_j$ en la fila. Basta que la palabra de cada cara tenga un corte en
$$
 [P_j-\mu_j,P_j]\qquad (3\le j\le n). \tag{1}
$$
En una fila concreta se puede reemplazar $\mu_j$ para la cara $x$ por la masa del último bloque si $x$ mide los prefijos, y para la cara $z$ por la del primer bloque. No se requiere la misma palabra en las dos caras.

El criterio (1) sirve incluso para el tramo inicial dilatado. Basta comprobarlo en un maximal de ese tramo. Sus coordenadas antes del traslado en $y$ son
$$
 ((u+1)\gamma-1,(v+1)\gamma-1,(s+1)\gamma-1),\quad u+v+s=c-3.
$$
Para la cara $x$ tomamos $j=u+3$. El intervalo de (1) es $[(u+1)\gamma,(u+2)\gamma]$ y su extremo superior no supera $(u+s+2)\gamma=D-y-1$ después del traslado. Para $z$ usamos $j=s+3$.

**Espesores en $x$.** Si los dos primeros pesos corresponden a un par, esta cara es automática con la lista en orden inverso de inserción, omitiendo los dos primeros puntos. En efecto cada losa usa el corte en su extremo derecho. En la base monocroma dilatada el extremo derecho de cada bloque de ancho $\gamma$ de un maximal también es un corte, con abscisa a lo sumo $D-2\gamma$. La cota de altura se sigue de la suma de las tres coordenadas de ese maximal y de $z\ge\gamma-1$.

Para la cara $z$ basta mirar la última escalera por anidamiento. Si su centro pesa lo máximo de la bolsa, el intervalo $[t,t+f]$ contiene un corte de cualquier palabra complementaria de longitud total al menos $t$, pues cada salto pesa a lo sumo $f$. Se aplica esto a cada corte propio $t$ de la última escalera, con $z<t$ e $y<D-f-t$. En particular basta que el último bloque de esa palabra de fila tenga masa al menos $\theta-f$ para un par de masa $\theta$ en la cara $z$.

## 3. Una pila en cualquier orden

Demostramos el criterio 3. Orientamos los espesores en $y$. Construiremos las palabras de las dos caras por separado. Fijemos el par $R$ de una de ellas. Leemos las $n-1$ letras anteriores al centro final en orden de inserción. Durante la lectura emitimos letras en orden para formar $W$. Después de leer $j-1$ letras la suma emitida deberá cumplir (1).

Si el centro final pertenece a $R$, la otra letra del par es de peso $\mu$ por la hipótesis de masa. Retenemos siempre una letra de peso mínimo entre las leídas y emitimos las demás, prefiriendo retener esa letra del par en los empates. La masa aún sin emitir es $\mu_j$ tras leer $j-1$ letras. El resultado contiene exactamente el complemento de $R$.

Supongamos que el centro final no pertenece a $R$. Los dos miembros de $R$ pesan a lo sumo $f$, pues cada uno pesa al menos $\mu$. Hasta leer dos letras de peso a lo sumo $f$, retenemos una mínima como antes. Cuando llega la segunda de esas letras, la primera sigue retenida. Retenemos ambas y emitimos en su lugar el centro final de peso $f$.

A partir de allí, al leer la letra siguiente consideramos las dos retenidas y la nueva. Retenemos las de $R$ que haya entre ellas y completamos hasta dos con las más livianas de las otras. Emitimos la que sobra. Así se conserva todo miembro de $R$ ya leído y ambas retenidas tienen peso a lo sumo $f$. Mientras no hayan llegado las dos de $R$, una de las retenidas alcanza el mínimo del prefijo. Esto vale inicialmente y se mantiene porque, si tal mínimo deja de estar retenido, es por un empate, por la llegada de una menor o porque se completó el par.

Sean $r,s$ los pesos retenidos después de leer $j-1$ letras en esta segunda fase. La diferencia entre $P_j$ y la suma emitida es $r+s-f$. Es no negativa porque $f$ no supera la suma de los dos pesos menores entre las $n-1$ letras anteriores. Si una retenida pesa $\mu_j$, la diferencia no supera $\mu_j$. Si ya están ambas letras de $R$, la diferencia no supera $\mu\le\mu_j$ por la hipótesis de masa del par. Esto prueba (1) en todas las filas. Al terminar se ha emitido cada letra fuera de $R$ exactamente una vez, incluso el centro final. El argumento vale para cada par y no cambia la pila.

## 4. Tres pesos

Usamos directamente la construcción de [Tres pesos](TRES_PESOS_TODAS_LAS_TERNAS.md). Tiene el tramo inicial dilatado de peso $\gamma$ y los espesores siguientes de pesos $\beta$ y $\alpha$ en ese orden. Llamamos $C,B,A$ a las tres clases respectivamente. El primer peso es $\gamma$ y el último $\alpha$.

Si existe un par $CC$, asignamos a ese par la cara por el eje de espesores. Podemos identificar los dos primeros pesos con los del par. Toda otra cara se obtiene por la última escalera, pues $\theta\le\alpha+\gamma$ y cualquier bloque pesa al menos $\gamma$. Esto también sirve si ambos pares son $CC$.

En los demás casos usamos los espesores en $y$. Para cualquier par $AC$ basta tomar como palabra complementaria la lista de los pesos interiores $w_2,\ldots,w_{n-1}$. Los pesos omitidos son los del par. La suma de sus primeras $j-2$ letras vale $P_j-\gamma$. Esto sirve para cualquier relación entre los tres pesos.

Queda $\alpha\le\beta+\gamma$ y pares que no son $CC$ ni $AC$. Por la cota de masa solo pueden ser $BC$ o $BB$. Para $BC$ omitimos la primera letra $C$ y sustituimos en la lista interior una $B$ por la $A$ final. La diferencia entre $P_j$ y la masa de las primeras $j-2$ letras vale $\gamma$ antes de la sustitución y $\gamma+\beta-\alpha$ después. Está entre cero y $\gamma$.

Para $BB$ sustituimos en la lista interior una primera $B$ por la última $A$ y una $B$ posterior por la primera $C$. Los déficits sucesivos son $\gamma$, $\gamma+\beta-\alpha$ y $2\beta-\alpha$. El último es no negativo porque $\alpha\le\beta+\gamma\le2\beta$ y no supera $\gamma$ por la hipótesis de masa del par. Así cada cara satisface (1) para toda la pila. Las palabras de las caras solo indican pesos individuales, por lo que estos reemplazos son válidos sin cambiar la identidad de los puntos de las ternas.

## 5. Dos pesos sin restricciones en los pares

Con un único peso $\gamma$ basta la dilatación de [D′](../../continuacion-2026-11-27/informe.md) y el argumento del tramo inicial en §2, usando en cada cara $n-2$ letras de peso $\gamma$. Si la bolsa tiene rango inferior a tres, su certificado es vacío.

Con dos pesos $\beta>\gamma$ llamamos $B,C$ a sus clases y $b,c$ a los tamaños. Construimos las filas de $B$ sobre el tramo inicial de $C$ mediante [Exteriores, §5](EXTERIORES_PESOS.md). No hay puntos superiores adicionales. La última fila tiene $b-1$ letras $B$, $c$ letras $C$ y $k$ mixtas $X=[BC]$ con el valor de $k$ de esa referencia. Se puede partir de cualquier palabra con esas cantidades, cupos máximos de parejas puras de ambos colores y, si $k>0$ y $c-k$ es impar, la $C$ suelta en contacto con una $X$. En efecto la bajada del §5 citado solo usa esas propiedades. Al bajar las mixtas se elige una vecina de la suelta, y después de la primera bajada todas las $B$ restantes están en mixtas. Las puras sobrantes se pueden abrir.

Pedimos un extremo distinto de la última palabra por cada par $BB$ de las uniones de la bolsa. El bloque en ese extremo debe contener una $B$. Podemos elegir cualquiera de los dos extremos cuando solo se pide uno, por inversión de la disposición inicial de toda la bajada. Las condiciones de cupos y contacto se mantienen con estas elecciones. En las potencias siguientes se cierran todas las parejas puras posibles.

- Si se pide un extremo, $b\ge2$. Para $k>0$ sirve $X^k C^{c-k} B^{b-1-k}$ y para $k=0$ sirve $B^{b-1}C^c$.
- Si se piden ambos extremos, los pares son disjuntos y $b\ge4$. Con $0<k<b-1$ sirve la primera palabra anterior. Con $k=b-1$ usamos $X C^{c-k} X^{k-1}$. Con $k=0$ usamos $B^2 C^c B^{b-3}$, que conserva el máximo de parejas por ser par la primera potencia.
- Sin extremos pedidos se usa cualquier palabra de la primera regla con los inventarios dados, incluso $C^c$ cuando $b=1$.

En cada potencia impar de $C$ junto a las mixtas dejamos la suelta en el contacto que se necesita. Abrir parejas puras conserva la presencia de una $B$ en el bloque extremo elegido.

Si algún par es $CC$, usamos los espesores para su cara y la última escalera para la otra como en §2. El peso final es $\beta$. Ante un par $BB$ el extremo reservado aporta al menos $\beta$ y ante $BC$ o $CC$ basta cualquier bloque, pues pesa al menos $\gamma$.

Si no hay par $CC$ usamos los espesores en $y$. Para $BC$ tomamos $C^{c-1} B^{b-1}$ como palabra de pesos individuales. En el tramo inicial y en las filas de $B$ se dispone siempre del corte $P_j-\gamma$. Para $BB$ tomamos $C^c B^{b-2}$. Hay un corte en $P_j$ hasta la penúltima fila inclusive. En la última se dispone del corte $P_n-\beta$. Usamos para cada par $BB$ la cara cuyo lado máximo está acotado por el extremo reservado de masa al menos $\beta$, como permite §2. Esto demuestra ambas caras y completa la prueba. $\square$
