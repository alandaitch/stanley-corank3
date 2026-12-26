# Caminos con la clase liviana impar y más numerosa

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Teorema y orden

**Teorema.** En el marco de [Caminos con dos colores](CAMINOS_RANURAS.md), con todos los centros de peso al menos $\beta$, basta que $c>b$ con $c$ impar y $b$ par positivo. El vector $h$ del dual de la expansión es una O-sucesión pura. Se admiten todos los cambios de marca y todas las frecuencias de ternas con un solo centro.

Conservamos la notación y el método de [Caminos con la clase pesada impar y más numerosa](CAMINOS_BC.md), §1. Si todos los índices $s_a=\#aBC$ son cero vale el caso 1 de Caminos con dos colores. En adelante hay alguna mixta superior. Tras separar $(c-b-1)/2$ parejas $S$ a la cola fija quedan $2n,2n+1$ letras activas de $B,C$, con $b=2n$ y $n\ge1$. El índice inferior $k$ cumple $k\le2n-1$.

Llamamos saturado a un centro de índice $2n$. Tiene todas las $B$ emparejadas, luego solo puede incidir en aristas de marca $C$. Puede ser interior de camino si se han retirado parejas $S$. Para pagar su arista entrante se usa la única $C$ suelta en la parte activa. Si hay dos aristas incidentes, en el tamaño original son necesarias al menos dos $C$ libres y su número es impar, así que existe al menos una pareja $S$ en la cola. Al abrir las puras sobrantes se recuperan las sueltas requeridas.

Un tramo de $C$ es una sucesión maximal de aristas consecutivas de esa marca. Una punta de camino se dirá alta si es saturada o si en el tramo de $C$ que la toca hay un vértice interior saturado. Si el camino entero es de marca $C$ y hay algún saturado, se cuentan ambas puntas como altas. Las demás puntas se dirán bajas. Para los aislados la clasificación se hace solo por saturación.

Se colocan primero las componentes con todas sus puntas altas, orientando sus caminos como se quiera, con una convención. Si todo el camino es de marca $C$, tiene una única punta saturada y no hay interiores saturados, se orienta desde la punta no saturada hacia la saturada. La última de estas componentes saldrá en modo bajo y las anteriores en modo alto. Se colocan a continuación las demás componentes orientando cada camino desde una punta baja. Todas estas componentes saldrán en modo bajo. La orientación determina la arista entrante en cada vértice salvo el primero, llamado raíz. Los aislados también son raíces.

## 2. Patrones

Con las notaciones de [Marcas impares, §3](MARCAS_IMPARES.md), $m$ es la longitud y $z$ el exceso del número de $B$ sobre el de $C$. Usamos tres patrones para $1\le m\le4n+1$, todos con valor 0 en longitud cero.
$$
\begin{array}{c|rrrr}
 m\bmod4&0&1&2&3\\\hline
 f&-2&-1&-2&-3\\
 H&-2&-1&0&-1\\
 g&0&-1&0&1
\end{array}
$$
Las palabras que siguen un patrón tienen esos valores en los cortes con las puras abiertas. Se admiten ambos signos dentro de un patrón. De $f$ a $H$ y de $H$ a $g$ se admite $+$, y el regreso admite $-$. En efecto, en cada par ordenado de patrones consecutivos $P,Q$ se tiene
$$
 Q(m)-P(m)\in\{0,2\},\qquad |Q(m+1)-P(m)|=1
$$
donde correspondan las longitudes. Como en las referencias, si falta la longitud buscada en la llegada se usa la vecina en la dirección del signo. También se puede usar la regla corte por corte. Por ejemplo una palabra con cada corte en $f$ o $H$ recibe con $-$ desde $H$ y sale con $-$ hacia $f$.

Ponemos $E=C X^{2n}$, que sigue $H$. En todas las fórmulas que usan $0\le j<2n$ ponemos
$$
 h=n-1-\lfloor j/2\rfloor,\qquad W=X^j,\qquad T=(SL)^h,\qquad U=(LS)^h .
$$

## 3. Palabras

**Raíces.** Si están saturadas usan $E$. En otro caso elegimos la fila $f$ o $g$ de la tabla siguiente según §4.

| Patrón | $j$ par | $j$ impar |
|---|---|---|
| $f$ | $SWCUL$ | $SWBT$ |
| $g$ | $WCLS U$ | $WBS U$ |

Una raíz no paga arista entrante y se usan las máximas puras, abriendo luego las sobrantes.

**Vértices interiores.** Se indica en orden la marca entrante y la saliente. Las fórmulas de la tabla se aplican a $j<2n$.

| Patrón y marcas | $j$ par | $j$ impar |
|---|---|---|
| $f$, $BB$ | $SWCUBB$ | $SWBS(LS)^{h-1}BB$ |
| $f$, $BC$ | $SWCUBB$ | $CTCWB$ |
| $f$, $CB$ | $CSUBWB$ | $CTCWB$ |
| $f$, $CC$ | $CCWCUL$ | $CTCWB$ |
| $H$, $BC$ | $CWBSUB$ | $CWCUB$ |
| $g$, $CC$ | $WCULCC$ | $WBTCC$ |

Un interior $BB$ tiene al menos dos $B$ libres, de modo que con índice impar $h\ge1$. En un interior saturado, necesariamente $CC$, se usa $X^{2n}C$ para $g$ y $E$ para $H$. La llegada de marca $B$ usa reserva derecha. La de marca $C$ usa reserva derecha en $g$ e izquierda en $f,H$.

Cada fila tiene $2n,2n+1$ letras de $B,C$ y $j$ mixtas. Para un interior no saturado se ven las dos letras libres de las marcas y una sola suelta adicional. Las dos primeras están disponibles por unicidad de la recta por cada par. Las puras alcanzan los máximos permitidos. En un interior saturado vale lo visto en §1.

Los patrones se verifican por suma. En $f$ una copia de $SL$ desde longitud $1\bmod4$ recorre $-2,-3,-2,-1$, y una de $LS$ desde longitud $3\bmod4$ recorre $-2,-1,-2,-3$. Una racha $W$ tiene cortes de longitud par con valor $-2$. En $H$ la racha deja $-1$ en longitudes impares y $LS$ desde un múltiplo positivo de cuatro recorre $-1,0,-1,-2$. En $g$ las mixtas iniciales tienen cortes pares de valor cero y las copias de $LS,SL$ empiezan respectivamente en residuos $1,3$ y vuelven a sus valores iniciales $-1,1$. El final $CC$ recorre $0,-1$.

## 4. Recorrido hasta la última punta

Se aplica esta regla a cada tramo de $C$. Los interiores $BB$ siempre usan $f$ y los $CB$ también usan $f$.

- Si el tramo termina la componente y se ha pedido salida alta o la punta final es saturada, todos sus interiores $CC$ usan $g$, incluso los saturados.
- En los demás tramos, si hay vértices interiores saturados, se localiza el último de ellos. Hasta ese vértice, sin incluirlo, todos los interiores $CC$ del tramo usan $g$. Ese vértice usa $E$ y los $CC$ posteriores usan $f$.
- Si no cabe ninguno de los casos anteriores, los $CC$ usan $f$.

Para el comienzo del tramo, en los dos primeros casos se elige raíz $g$ o interior $BC$ de patrón $H$, según comience o no el camino en ese tramo. En el tercer caso se usa $f$ para la raíz o el $BC$. Una raíz saturada siempre usa $E$ como se indicó. Si el camino comienza por marca $B$ la raíz usa $f$. Un aislado no saturado usa $f$.

Así todos los interiores con marca entrante $B$ reciben de $f$ hacia $f$ o $H$ con $+$. En un tramo de $C$, el paso a $g$ usa $+$ desde $g$ o $H$, el paso al último interior saturado con palabra $E$ usa $-$ desde $g$ o $H$ y el paso a $f$ usa $-$ desde $f$ o $H$. Se han respetado los extremos de reserva.

## 5. Última punta y enlace entre componentes

Si la última punta es saturada usamos siempre $E$, con $-$ desde $H$ o $g$. Esto se debe a la primera regla del §4. Un aislado saturado usa $E$ sin pago entrante.

Para las demás últimas puntas usamos estas palabras. La reserva $B$ va a la derecha y la $C$ a la izquierda. Solo se usa la fila de salida alta si se ha pedido ese modo. Todas las fórmulas alcanzan las máximas puras tras la reserva.

| Marca y salida | $j$ par | $j$ impar |
|---|---|---|
| $B$, baja | $SWCUBB$ | $XS X^{j-1} U B$ |
| $C$, baja desde $f$ | $CSWUL$ | $CTCWB$ |
| $C$, baja desde $H$ | $C SL T W$ | $CTCWB$ |
| $C$, alta | $CWLSU$ | $C W B C U$ |

La marca $B$ solo puede dar salida baja y se viene de $f$. El caso par sigue $f$ y el impar tiene cada corte en $f$ o $H$. En efecto $XS$ deja valor $-2$ en longitud cuatro, $X^{j-1}$ mantiene ese valor en longitudes pares y $U$ desde un múltiplo de cuatro sigue $H$. Se entra con $+$ y se sale a $f$ con $-$.

Para $C$ con salida baja, la fila anterior sigue $f$ o $H$ por el recorrido. Las palabras de índice impar siguen $f$. La de índice par desde $H$ sigue $f$ hasta $W$ y en $W$ tiene valor $-1$ en longitudes impares. Son cortes de $f$ o $H$. Se entra con $-$ y se sale a $f$ con $-$. En la palabra par desde $f$, la única diferencia con $f$ se da dentro de $W$, donde puede aparecer $-3$ en residuo 1. Desde $f$ se entra con $-$ y hacia $f$ se sale con $+$. La variación de dos unidades a igual longitud está permitida y el valor de $f$ en la longitud siguiente es $-2$.

Para $C$ con salida alta y punta no saturada se viene de un interior $CC$ de patrón $g$. En efecto la clasificación alta de esa punta exige un interior saturado en su tramo. Los dos términos de la última fila de la tabla tienen cortes de $g$ o $H$, pues hasta el final de $CW$ el valor en longitudes impares es $-1$ y después se sigue $g$. La entrada desde $g$ usa $-$.

Dentro del conjunto de componentes de puntas altas, las salidas altas llegan a una raíz $g$ con $+$ o a $E$ con $-$. Una punta inicial alta no saturada tiene un interior saturado en el tramo inicial o pertenece al caso especial de orientación de §1. En ambos casos arranca con $g$. Las salidas bajas de todas las clases llegan a una raíz $f$ con los signos ya dados, usando $-$ desde $E$. Estas son exactamente las raíces que siguen a las salidas bajas, pues las componentes correspondientes se orientaron desde punta baja.

## 6. Entrada y cierres

Para el índice inferior $j=k$ usamos las abreviaturas de §2.

- Ante una raíz $f$ ponemos $SWCBT$ para $k$ par y $SWT$ para impar. El segmento $SW$ y la eventual continuación $CB$ siguen $f$. Las copias finales de $SL$ parten de valor $-2$ en múltiples de cuatro. En los residuos 1 y 2 están dos unidades por debajo de $f$, en los demás coinciden. Es válido $+$ porque en la longitud siguiente a cada diferencia el valor de $f$ está una unidad por encima del corte antiguo.
- Ante $g$ o $E$ ponemos $WCBSU$ para $k$ par y $WSU$ para impar. Cada corte sigue $g$ o $H$. En efecto $W$ tiene valor cero en longitudes pares, el posible $CB$ recorre $-1,0$ y desde ahí se sigue $H$ a partir de la pareja $S$. Por tanto se entra a $g$ con $+$. Para $E$ se conservan las longitudes impares, de valor $-1$, y se aumentan en una las pares, de valor 0 o $-2$.

Ambas entradas tienen $2n-1,2n+1$ letras de $B,C$, las máximas puras y contacto de la $C$ suelta con $X$ cuando se requiere.

En cada paso a un hijo se aplica [EC, §2](MATCHING_EXTERIORES.md) abriendo en el origen el pago previo. Para cerrar una pareja de marca $C$, en cualquier borde la letra antigua pesa al menos $\gamma$. Para una de marca $B$ se llega desde $f$ y la palabra de origen termina en $L$ o $B$ de modo que se dispone al menos de $\beta$ incluso con las puras abiertas. Así se paga exactamente cada arista. El resto de la construcción, la proyección, la serie y la pureza son las de las referencias. $\square$

El [control](control_caminos_cb.py) comprueba inventarios y comparaciones de las familias para $n=1,2$. La prueba es independiente del control.

[Revisión independiente](REVISION_CAMINOS_CB.md) y [registro del control](control_caminos_cb.log).
