# Revisión independiente de dos puntos en la clase superior

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen.** No encontré un fallo en [Dos arriba](DOS_ARRIBA.md). La construcción paga simultáneamente los tipos con una y con dos letras de $A$, admite aperturas independientes de las parejas puras y conserva las ventanas. Revisé en papel los contactos con las colas y el cambio de perfiles. También obtuve un refuerzo de la frontera que permite exigir ambas sueltas impares a la vez. Se prueba en la segunda ronda. No leí código del autor ni hice búsquedas numéricas.

La notación es la del borrador. Las clases $C,B,A$ pesan $\gamma\le\beta\le\alpha$ y tienen tamaños $c,b,2$. Las letras fusionadas se escriben $X=[BC]$, $L=[BB]$, $S=[CC]$. En una potencia de letras puras se cierran tantas parejas como sea posible, salvo aperturas expresamente elegidas. La entrada desde las filas de $B$ se interpreta en el sentido de [Dos primeras](DOS_PRIMERAS.md).

## Ronda 1. Ventanas de la entrada y libertad de la cola

Para esta comprobación llamo $P$ a la primera fila de $A$ y $R$ a la última de $B$. Cada corte $l$ de $R$ debe encontrar en $P$ un corte en $[l,l+\beta]$. Abrir una pareja pura en $P$ agrega un corte y no destruye testigos. En cambio, para verificar que se puede mover una suelta antes de abrir las parejas hay que comprobar las posiciones de los cortes que sobreviven. Verifiqué por separado las tres formas de las colas.

**Cuando $k\le s$.** El argumento de [CT, §3](CINCO_TIPOS_TRES_COLORES.md) deja $X^s C^q B^p$ arriba. Para el transporte se abre todo el tramo posterior a las $k$ parejas comunes. Cada corte requerido de la lista inferior tiene un testigo en esa palabra abierta en $l$ o en $l+\beta$. Si cae dentro de una pareja superior, se usa su final en el primer caso o su comienzo en el segundo. La corrección es de una letra de peso a lo sumo $\beta$. Por tanto la elección de qué letra queda suelta en las potencias puras no compromete el empalme. Se puede dejar la última $C$ y la primera $B$ sin emparejar cuando sus longitudes respectivas son impares. Para conservar el prefijo $X^s$ importa usar esta versión de CT. Una fórmula alternativa para una única columna que distribuya las $X$ entre varios tramos no daría por sí sola ese prefijo.

**Cuando $k>s$ y $l=k-s$ es par.** Tras las $s$ parejas comunes, las palabras de la [revisión de Dos primeras, §5](REVISION_DOS_PRIMERAS.md) son
$$
 P_*=(LS)^{l/2} C^e B^{d+1},\qquad
 R_*=X^l C^e B^d,\qquad d=p-l-1,\quad e=q-l.
$$
Cada $XX$ inferior usa el final de $L$ y el final de $LS$, con diferencias $\beta-\gamma$ y cero. La cola coincide en abierto hasta la última $B$ adicional de arriba. Todo corte perdido por cierre de una pareja puede avanzar al final de esa pareja. Si $e>0$, las sueltas impares se colocan a ambos lados de la frontera de las potencias. Si $e=0$, entonces $q=l$ es par y la última $S$ toca la potencia no vacía de $B$.

**Cuando $k>s$ y $l$ es impar.** Escribo $m=(l-1)/2$ y $\varepsilon=e\bmod2$. Las palabras tras el prefijo común son
$$
 P_*=(LS)^m C^{1+\varepsilon} L C^{e-\varepsilon} B^d,\qquad
 R_*=X^{2m} C^\varepsilon X C^{e-\varepsilon} B^d.
$$
La posible suelta de $C$ se pide cuando $q$ es impar, es decir, cuando $e$ es par. Entonces $C^{1+\varepsilon}$ es una sola letra en contacto con $L$. Para $p$ impar se tiene $d$ impar. Si $e-\varepsilon>0$, la primera $B$ de la potencia final puede quedar suelta. Después del último $X$ la lista superior está adelantada en $\beta$ y, si un corte se pierde al cerrar una pareja, basta usar el comienzo de esa pareja.

El caso sensible es $e-\varepsilon=0$ con $d$ impar. Unir la $L$ a la potencia final y dejar la primera $B$ suelta modifica la posición del corte de esa $L$. Tomando como origen el final superior de $C^{1+\varepsilon}$, los cortes inferiores desde el final de la última $X$ tienen posiciones $j\beta$, $1\le j\le d+1$. Los superiores de la nueva potencia son $\beta,3\beta,\ldots,(d+2)\beta$. Todo $j$ tiene testigo en $j$ o $j+1$ en unidades de $\beta$. Antes de ese tramo, si $\varepsilon=1$, el corte inferior $\gamma$ alcanza el superior $2\gamma$. Por tanto se puede poner la suelta inicial sin perder el empalme, también para $d=1$.

En estas palabras la cola inferior permite los cupos de [SC, §5](CINCO_TIPOS_SIN_COTA.md). La $C$ sobrante está al comienzo de la cola o inmediatamente antes de la última $X$. Al liberar la $C$ de esa $X$ se juntan ambas. Si no había sobrante, la recién liberada queda libre. Las parejas puras de $B$ se conservan al retirar primero la posible $B$ no emparejada o un miembro de una pareja si todas estaban emparejadas. Desde la segunda bajada ya no quedan letras de $B$ fuera de las mixtas en el momento de bajar. La posición superior elegida para la suelta no cambia ninguna de estas operaciones.

## Ronda 2. Refuerzo de la frontera

Se puede pedir que **cada color con cantidad impar de letras puras deje su suelta en la misma frontera** cuando $p,q>0$. Los casos $k\le s$ y $l$ par ya están cubiertos. Si $l$ es impar y $d$ par, $p$ es par, y basta el caso de $C$ de la primera ronda. Para $l$ impar y $d$ impar propongo las palabras
$$
 P_*=(LS)^m B C^{1+\varepsilon} L C^{e-\varepsilon} B^{d-1},
 \qquad
 R_*=X^{2m} X C^\varepsilon B C^{e-\varepsilon} B^{d-1}.
$$
La letra $B$ superior aislada toca a la única $C$ de ese tramo si $\varepsilon=0$, o a una $S$ si $\varepsilon=1$. Los exponentes $e-\varepsilon$ y $d-1$ son pares. Quedan todas las parejas puras previstas.

Después de la parte repetida, los cortes inferiores tras $X$ y tras $XC^\varepsilon$ usan el final superior de $BC^{1+\varepsilon}$ con diferencias $\varepsilon\gamma$ y cero. Si $\varepsilon=0$ se trata del mismo corte. El final inferior de $XC^\varepsilon B$ usa el de la $L$ superior con diferencia $\beta$. Los sufijos abiertos vuelven a coincidir con ese desplazamiento. La posible $C$ sobrante de abajo está inmediatamente después de la última $X$. La $B$ no emparejada de abajo puede ser la que sigue a $C^\varepsilon$. Los dos grupos finales tienen longitud par y se aplica la misma regla de borrado de la primera ronda.

Este refuerzo permite elegir simultáneamente las dos sueltas si los dos colores las tienen. La prueba original con una sola suelta prescrita ya basta cuando hay terna con ambas $A$.

## Ronda 3. Equilibrio de las dos filas y elección de sus cupos

Los dos puntos de $A$ pertenecen a lo sumo a una terna común. Si existe, su tercer punto de color $T$ no puede usarse en otra pareja de ninguna de las dos contracciones inferiores. Cualquier uso repetiría el par formado por ese punto y el centro. Se retira una letra de $T$ del inventario de cada fila para el cálculo de capacidades. Escribo $M_i$ para las cantidades reducidas de $i=B,C$.

Con $s_j$ mixtas en la fila $j$, el cupo puro del color $i$ es $\lfloor(M_i-s_j)/2\rfloor$. Los emparejamientos reales prueban que los totales requeridos caben en la suma de los cupos originales. Si $s_0\ge s_1+3$, al reemplazar el par por $s_0-2,s_1+2$ se respetan los límites de ambas coordenadas. El cupo de cada color aumenta uno en la primera fila y disminuye uno en la segunda. La suma no cambia. La diferencia absoluta baja de $D$ a $|D-4|<D$. El argumento simétrico sirve para la desigualdad opuesta. Así se alcanza una diferencia de cero, uno o dos.

La permutación de filas es lícita porque los centros tienen el mismo peso y la cuenta es virtual. La letra de $T$ se repone como suelta en la primera fila y como pareja de la nueva $A$ en la segunda. Si después de quitar las mixtas de una fila hay $n$ letras de $T$, el cupo es $\lfloor(n-1)/2\rfloor$, incluso si la suelta cambia de nombre al pasar de fila. Los totales de parejas puras de cada color pueden dividirse entre las dos filas dentro de sus capacidades porque no hay restricciones adicionales de identidad.

## Ronda 4. Transición entre las dos filas y aperturas

**Diferencia cero.** Si $n$ es impar hay una suelta de $T$ y quedan $(n-1)/2$ parejas. Si $n$ es par se abre una pareja de $T$, se elige una de sus dos mitades y quedan $n/2-1$ parejas. En ambos casos se alcanza exactamente el cupo. Se inserta la nueva $A$ junto a la letra elegida. Se mantienen las demás posiciones.

**Diferencia dos.** La fila con más mixtas va primero. Para el cambio $XX\to LS$ el corte interior se desplaza en $\beta-\gamma\in[0,\alpha]$. La masa total del tramo se conserva. Las aperturas de $L$ o $S$ solo agregan testigos. La primera fila nunca abre las $X$ de ese tramo. Fuera de él queda al menos la $T$ reservada. Se aplica el caso anterior, insertando $A$ después del tramo transformado. Al bajar dos el número de mixtas crece en uno cada cupo puro, exactamente las dos oportunidades nuevas del prefijo.

**Diferencia uno.** Va primero la fila con menos mixtas. Llamo $m$ al número de letras puras de $U$ y $n$ al de $T$ en ella, con la letra de reserva repuesta. La segunda fila requiere una mixta más y una pareja $AT$, de donde $m\ge1$ y $n\ge2$. La frontera del borrador permite pedir la suelta de $U$ si $m$ es impar. Los cupos de $U$ son $\lfloor m/2\rfloor$ y $\lfloor(m-1)/2\rfloor$. Al usar la suelta si $m$ es impar, o una mitad de la pareja de frontera si es par, se alcanzan ambos.

Los cupos de $T$ son $\lfloor(n-1)/2\rfloor$ y $\lfloor(n-2)/2\rfloor$. Si la frontera toca una pareja $TT$, una mitad va a la nueva mixta y la otra se empareja con $A$. Se inserta $A$ entre las dos mitades de $TT$. Por ejemplo, al leer las letras como $T,T,U$, el orden nuevo es $T,A,T,U$, con parejas $TA$ y $TU$. La reflexión cubre la orientación inversa. Si $n$ es par se había abierto esa pareja en la primera fila, lo que deja exactamente $n/2-1$ cupos allí. Si es impar, la otra suelta disponible da lugar a la reserva inicial.

Si toca una suelta de $T$, entonces $n$ es impar y $n\ge3$. Hay una pareja $TT$ en otro lugar. Se abre en la segunda fila para emparejar una mitad con $A$, y la suelta anterior forma la nueva mixta. Quedan $(n-3)/2=\lfloor(n-2)/2\rfloor$ parejas puras. La inserción no divide la nueva mixta.

En los pasos que conservan el orden de las letras anteriores, un corte antiguo se traslada en cero o en $\alpha$. Si el corte cae dentro de una pareja nueva sirve el final o el comienzo de esa pareja, respectivamente, porque cada letra pesa a lo sumo $\alpha$. Esto también vale para los cortes adicionales creados por abrir parejas puras en la primera fila. En la segunda, abrir parejas puras aumenta el conjunto de testigos. La única parte de la construcción que cambia el orden de letras es $XX\to LS$, ya comprobada por separado. De este modo se pueden escoger independientemente las aperturas necesarias para los totales.

## Ronda 5. Hipótesis de borde y conclusión

Si los dos puntos de $A$ no comparten terna se puede usar SC. También se obtiene una prueba directa con la segunda ronda. Se omite la reserva de $T$ y se equilibran los números de mixtas. Para diferencias cero y dos se conserva el procedimiento anterior dejando la nueva $A$ suelta. Para diferencia uno se pide cada suelta impar en la frontera. Cada color impar aporta su suelta sin perder cupo y cada color par una mitad de pareja con pérdida de un cupo, exactamente lo exigido al aumentar una mixta. Se inserta $A$ suelta fuera de la mixta nueva. En estos tres casos se conservan las ventanas.

Las clases de la entrada se entienden no vacías como en CT y SC. Si se permite omitir una de las inferiores, la base es monocroma. Basta su ideal dilatado o el vacío en rango bajo. La primera fila superior admite cualquier orden de unos y doses en unidades del peso común. La segunda se obtiene conservando el orden e insertando $A$ suelta o con una letra reservada según corresponda. Las desigualdades de ventanas incluyen los empates $\alpha=\beta$ y $\beta=\gamma$.

La base de $C$ recibe el tratamiento de [Extremos](EXTREMOS_TIPOS.md). Las filas de $B$ pagan las ternas inferiores pendientes. Las dos de $A$ pagan los totales con una $A$ y la posible única terna con ambas. La cuenta por soporte y la pureza de la pila enlazada son las de Dos primeras. El resultado concierne a la clase superior de tamaño dos y deja abierta la extensión a un tamaño superior arbitrario.
