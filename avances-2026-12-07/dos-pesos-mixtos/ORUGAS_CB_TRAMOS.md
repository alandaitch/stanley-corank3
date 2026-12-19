# Dos tramos para orugas de clase liviana impar más numerosa

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado y notación

Tomamos las hipótesis de [Orugas con la clase liviana impar y más numerosa](ORUGAS_CB.md), §1, con $c>b=2n$, $c$ impar y $\gamma\le\beta\le2\gamma$. Se conserva el recorrido por progenitores, con el único hijo interior, si existe, al final de la lista de hijos. En las dos letras que califican a un interior se indica primero la marca entrante y después la saliente.

**Teorema.** Se puede reemplazar la condición sobre los hijos de los interiores que reciben $C$ por esta otra condición. En cada interior $BC$ de índice $j=2n-1$ hay al menos una terna del centro con dos puntos de $C$. Bajo esta hipótesis, el vector $h$ del dual de la expansión es una O-sucesión pura.

El índice $j$ es la cantidad de ternas del centro con un punto de cada clase inferior. Se permiten los interiores saturados, con $j=2n$. La nueva condición no se exige a una hoja que reciba $B$. Para $\beta\ge2\gamma$ ya se retiró toda condición de este tipo en [Pesos separados](ORUGAS_CB_SEPARADAS.md).

Conservamos la cola fija y las reglas de cierre de [Caminos con la clase liviana impar y más numerosa](CAMINOS_CB.md), en adelante CB. La parte activa tiene $2n,2n+1$ letras de $B,C$. Usamos $L=[BB]$, $S=[CC]$, $X=[BC]$. El exceso $z$ de un prefijo de longitud $m$ es la cantidad de $B$ menos la de $C$. Para $j<2n$ escribimos
$$
 W=X^j,\qquad h=n-1-\lfloor j/2\rfloor,\qquad T=(SL)^h.
$$

Permitimos abrir puras para obtener las cantidades reales. Se dice que una $L$ se abre si no se necesita para el inventario real de ternas de ese centro con dos $B$. No hay $B$ en la cola. Para una $S$ podemos asignar a la parte activa las que hagan falta antes de recurrir a la cola o dejar las necesarias en la cola si queremos abrir alguna en la parte activa. Respetaremos siempre los máximos simultáneos posibles. Un interior necesita al menos dos letras individualmente disponibles de sus marcas por la unicidad de la recta de un par. Por paridad, para $CC$ de índice par son al menos tres $C$, para $BC$ o $CB$ de índice impar al menos dos $C$, para $BB$ de índice impar al menos tres $B$, y así sucesivamente. Al reservar una letra por la entrada se la deja individual en las fórmulas antes de fusionar el centro correspondiente.

Los casos sin mixtas superiores se pueden cubrir por la frontera de [Orugas con mínimo impar, §1](ORUGAS_MINIMO_IMPAR.md).

## 2. Regla ampliada para los signos

Se usan los signos de CB. El signo $+$ pide un avance local en $[0,\beta]$ y el signo $-$ en $[-\beta,0]$. A igual longitud se admite respectivamente una diferencia de exceso en $\{0,2\}$ o en $\{0,-2\}$. Al aumentar la longitud en uno para $+$ se admite una diferencia en $\{-3,-1,1\}$. Al disminuirla en uno para $-$ se admite una diferencia en $\{-1,1,3\}$. En efecto el caso adicional del primer sentido da masa $2\gamma-\beta\in[0,\beta]$ y el del segundo da la opuesta.

Usamos libremente una orientación y su reflejada para toda la parte activa. Una comprobación con signo $+$ se refleja en otra con signo $-$ al invertir **ambas** palabras, si tienen la misma masa. También se intercambian derecha e izquierda para la posición del centro. No se invierten las letras ya insertadas que quedan fuera de la parte activa. Al cambiar de progenitor se abre el pago anterior para la comparación.

Escribimos las longitudes positivas en grupos de cuatro, seguidos de la última longitud $4n+1$ de exceso $-1$. Cada grupo comienza en residuo 1 y termina en residuo 0. Las longitudes de un grupo no tienen que ser todas cortes. En las reglas siguientes solo se especifica el exceso de los cortes existentes, incluso al abrir las puras sobrantes.

- El patrón $q$ tiene en todo grupo $(-1,-2,-1,0)$. El patrón $r$ cambia solo el primer grupo por $(1,0,-1,0)$.
- Diremos que una palabra es de tipo $P_a$ si en sus primeros $a$ grupos no hay corte en residuo 2, los cortes impares valen $\pm1$ y los de residuo 0 valen 0. En los demás grupos se sigue $q$, permitiendo también $-2$ en residuo 0. Permitimos $0\le a\le n$.
- Una palabra de tipo $A_t$ tiene todos los cortes pares. Los de residuo 0 valen 0 y los de residuo 2 valen 0 en los primeros $t$ grupos y $-2$ en los restantes. Los cortes impares que haya valen $\pm1$.

Desde cualquier $P_a$ se llega a cualquier $A_t$ con $+$. Para los cortes pares se conserva la longitud, para los impares internos se usa la siguiente. La diferencia $-3$ puede intervenir si se pasa de $1$ a $-2$. Se conserva el final.

Desde $A_t$ con todos los cortes impares de valor $-1$ se llega a $A_u$ con $+$ si $t\le u$ y con $-$ si $t\ge u$. Para $-$ se usan los mismos cortes pares y el anterior en longitud impar interna. En ambos sentidos se conserva el extremo final. Estas reglas también valen si el corte de longitud uno tenía exceso 1. Dentro de $q$ o de $r$ valen ambos signos por la regla usual de los cortes vecinos. En efecto no faltan dos longitudes seguidas, y cada uno de esos patrones da pasos de tamaño uno.

## 3. Hijos de marca C

En la orientación actual, cada progenitor que emite $C$ tendrá tipo $P_a$. Ponemos la reserva de sus hijos a la derecha y entramos al primero con $+$. Todos los bloques antiguos del borde pesan al menos $\gamma$.

Las hojas van por índice no decreciente. Usamos
$$
 X^j(SL)^{n-j/2}C\quad(j\text{ par}),\qquad
 WCBTC\quad(j\text{ impar}).
$$
Son $A_{\lceil j/2\rceil}$ con todos los cortes impares de valor $-1$. En las hojas de índice par se admite $j=2n$. Se llega con $+$ desde el progenitor y entre hojas.

### 3.1. Hijo interior CC

Si ya hubo hojas, para $j<2n$ se usan las palabras de tipo $q$
$$
 CWCLTC\quad(j\text{ par}),\qquad CW BTC\quad(j\text{ impar}).
$$
En efecto $W$ da cortes impares de exceso $-1$. Se llega con $-$ desde la última hoja. En longitudes pares el exceso antiguo vale $0$ o $-2$ en residuo 2, y 0 en residuo 0. Se conserva la longitud o se usa la anterior si falta el corte. En impares la misma regla sirve desde $-1$. El nuevo progenitor es $P_0$.

Cuando no hubo hojas debemos llegar con $+$. Damos reglas para ello. Para $j=2n$ se usa siempre $X^{2n} C$, también después de hojas. Es $A_n$ y al invertirla se obtiene $P_0$. Si dos aristas obligan a dejar más de una $C$ libre, se abren parejas de la cola como en CB.

Para $j=0$ se usa $CCLTC$, de tipo $A_0$ y $q$. Para $0<j<2n$ distinguimos dos casos.

**Si todas las $L$ posibles son reales**, usamos
$$
 X^j T CC L C\quad(j\text{ par}),\qquad X^{j-1}BCX T C\quad(j\text{ impar}).
$$
Son $A_{\lceil j/2\rceil}$ y se invierte la orientación después de entrar. En el caso par se lee $CLCC(LS)^h X^j$ y en el impar $C(LS)^h XCB X^{j-1}$. En el primero los $h+1$ grupos iniciales no tienen corte en residuo 2 porque todas las $L$ siguen cerradas. Sus longitudes impares tienen valores $\pm1$ y el resto de la palabra es de tipo $q$. En el segundo los primeros $h$ grupos sirven del mismo modo. Después de ellos, contando la $C$ inicial, se está en residuo 1 con exceso $-1$. El bloque $XCB$ lleva a $-1,-2,-1$ en residuos $3,0,1$. Por tanto se obtienen respectivamente $P_{h+1},P_h$.

**Si se puede abrir al menos una $L$**, utilizamos esa pareja como dos $B$ individuales. Describimos la construcción según las puras de $C$.

Un tramo de longitud $4t$ con $t\ge1$ se puede escribir
$$
 B X^{2t-1} C\quad\text{o}\quad C X^{2t-1} B .
$$
En el primero hay solo cortes impares internos de valor $1$ y en el segundo de valor $-1$. Llamamos a esos tramos alto y bajo, respectivamente. Ambos terminan en 0. Desde los primeros $a$ grupos de $P_a$ se llega con $+$ a un tramo alto en la misma zona, conservando las longitudes impares y usando la siguiente en las pares sin corte de llegada. En efecto no hay cortes antiguos en residuo 2. Desde los demás grupos se llega del mismo modo a un tramo bajo. En los extremos de cada tramo se mantiene la longitud al estar disponible, con avance de exceso 0 o 2. Una continuación $(SL)^e$ recibe desde cualquiera de las dos zonas usando las longitudes pares.

Para $j$ par ponemos $d=2$. Para $j$ impar, si se dispone de cuatro $C$ libres en el inventario real, ponemos $d=3$. En este último caso $h\ge1$ porque tenemos al menos una $L$ disponible para abrir. Hay pues $d$ letras sueltas de cada color antes de la reserva, con una $C$ más para la reserva, y se pueden mantener todas las puras necesarias. Sea $s=(j+d)/2$. Se tiene $d\le s\le n$. Partimos los primeros $s$ grupos en $d$ tramos no vacíos, sin cruzar la separación entre los primeros $a$ y los siguientes. Esto se puede hacer porque hay a lo sumo dos partes iniciales y al menos $d$ grupos. Usamos en cada tramo la palabra alta o baja que corresponde. Se termina con $(SL)^{n-s}C$. Se usan $2s-d=j$ mixtas. La palabra obtenida es $P_{\min(a,s)}$, incluso abriendo las puras sobrantes.

Para $j$ impar con solo dos $C$ libres en el inventario real, sea
$$
 s=(j+1)/2,\quad u=\min(a,s-1),\quad v=s-1-u.
$$
Se cumple $s+1\le n$. Usamos
$$
 B X^{2u} S X^{2v} B\ D\ (SL)^{n-s-1}C,
$$
donde $D=BXC$ si $a\ge s+1$ y $D=CXB$ en otro caso. La primera $S$ se deja cerrada, pues es real. Antes y después de esa $S$ hay solo longitudes impares internas con valores $1$ y $-1$ respectivamente, hasta alcanzar el corte de longitud $4s$ con valor 0. En los primeros $u$ grupos sirve el argumento de tramo alto. En los grupos desde $u+2$ hasta $s$ sirve el de tramo bajo. En el grupo $u+1$ la $S$ une el valor $1$ en residuo 1 con el valor $-1$ en residuo 3. Si el grupo viejo estaba entre los primeros $a$, su corte de residuo 3 podría tener valor $1$, en cuyo caso usa la longitud siguiente de valor 0, disponible porque entonces $u=s-1$. Si estaba entre los últimos, el corte viejo de residuo 2 usa la longitud siguiente de valor $-1$. El residuo 1 conserva la longitud. Para el final del grupo sin corte de llegada sirve el siguiente, de valor $-1$. El bloque $D$ usa la regla de tramo alto o bajo según su posición. Se usaron tres $B$ libres y dos $C$ libres incluida la reserva. La palabra es de tipo $P_{u+1}$, salvo cuando $D=BXC$, en cuyo caso es $P_{s+1}$.

### 3.2. Hijo interior CB

La palabra habitual es la de hoja de índice impar y, para índice par, es $W T S B B C$. Son $A_{\lceil j/2\rceil}$ con todos los cortes impares de valor $-1$. Al venir de una hoja se usa el signo apropiado por §2. Para $j>0$ empiezan en $X$ y para $j=0$ se conserva cerrada la primera $S$ si hay alguna real. En ambos casos el primer bloque pesa al menos $\beta$, usando $2\gamma\ge\beta$.

Si $j=0$ y no hay $S$ real se usa $BCBC(SL)^{n-1}C$, que empieza con $B$. Es $A_1$ y se llega por las mismas reglas. El primer bloque del nuevo emisor de $B$ pesa por tanto lo necesario para cerrar a izquierda.

## 4. Hijos de marca B

Se usa reserva izquierda y se llega al primero con $-$. Los emisores de $B$ empiezan por un bloque de masa al menos $\beta$. Para describirlos ampliamos levemente los tipos de §2.

Llamamos $R_t$ a las palabras con valores de $A_t$ donde pueden faltar longitudes pares y los cortes impares valen $-1$, salvo el primero que puede valer $1$. Se pide que en los grupos $2,\ldots,t$ no haya corte en residuo 1. Permitimos además el valor $1$ en longitud 3 si $t=1$. Las palabras $CB$ del §3.2 son de este tipo, como también las palabras regulares de patrón $r$ que se usan a continuación, con $t=1$.

### 4.1. Filas regulares y hojas con todas las puras cerradas

Los interiores $BB$ y las hojas de índice par usan
$$
 B S B T C W\quad(j\text{ par}),\qquad
 B S B (SL)^{h-1} S B W\quad(j\text{ impar, interior}).
$$
En la segunda se exige $h\ge1$ porque hacen falta tres $B$ libres. Ambas son de patrón $r$. Las hojas impares en que se pueda abrir una $L$ usan también la segunda palabra. Si una hoja impar no puede abrir una $L$ pero puede abrir una $S$ usa $BCX T C X^{j-1}$, también de patrón $r$. Solo la apertura de una pareja es necesaria y puede hacerse en la parte activa aun cuando antes se había asignado a la cola.

Desde cualquier $R_t$ se llega con $-$ a $r$. Fuera del primer grupo sirve la misma regla de llegada a $q$ de §3.1. En el primer grupo el corte de longitud 1 puede usar el origen y el de longitud 2 puede usar el corte de longitud 1 con valor $1$, incluso desde $-2$. El de longitud 3 usa el de longitud 3 o el de longitud 2, con valores $-1$ y 0 respectivamente. El de longitud 4 usa el correspondiente o el de longitud 3. Entre las regulares valen ambos signos. Cada nuevo $BB$ tiene el bloque inicial $B$.

Ponemos primero las hojas regulares, en cualquier orden. Después van las hojas impares sin apertura posible, en orden de índice **no creciente**. En todo este último grupo usamos un mismo parámetro $a$. Si el emisor inmediato que precede al grupo es $R_t$, y $h_*$ es el valor de $h$ para su primera hoja, ponemos $a=\min(h_*,\max(0,t-1))$. Cada hoja del grupo usa
$$
 Z_a=B(SL)^a S (SL)^{h-a} W .
$$
Todas las puras quedan cerradas. Por el orden, $h\ge a$. Hay cortes en todas las longitudes impares y en ninguna par positiva. En residuo 3 valen $-1$. En residuo 1 valen $1$ en los primeros $a+1$ grupos, después $-3$ hasta el grupo $h+1$ incluido y en adelante $-1$.

Comprobemos $R_t\to Z_a$ para la primera hoja con signo $-$. La longitud 1 puede usar el origen. Ningún corte antiguo de residuo 1 en los grupos $2,\ldots,a+1$ está presente. En los demás se mantiene la longitud impar con variación 0 o $-2$. Los cortes en residuo 0 usan el anterior de valor $-1$. Desde el residuo 2 también se retrocede una posición. Donde el antiguo valor es 0, el anterior de destino vale $1$ o $-1$ porque estamos a lo sumo en el grupo $t$ y se tomó el mínimo indicado. Donde el antiguo valor es $-2$ sirven $1,-1,-3$. Entre las $Z_a$ se usa $-$ a igual longitud impar, pues al crecer $h$ los únicos cambios posibles son de $-1$ a $-3$.

### 4.2. Interior BB después de una hoja $Z_a$

En lugar de las regulares se usan estas dos palabras
$$
 BSB W T C\quad(j\text{ par}),\qquad
 BSB X^{j-1} (SL)^{h-1} S B X\quad(j\text{ impar}).
$$
Son $R_{1+\lfloor j/2\rfloor}$ y empiezan en $B$. Para entrar desde $Z_a$ usamos $-$. Para las longitudes internas de residuo 1 se usa la anterior, de valor 0. Para las de residuo 3 se usa la anterior de valor 0 o $-2$, salvo en el primer grupo donde se conserva la longitud 3. Todos esos cortes existen. La longitud par que falta al final de la segunda palabra no se necesita.

## 5. Cambio BC

El origen para este interior es $R_t$ si es hijo único o sigue a una hoja regular. Si sigue a otra hoja el origen es $Z_a$. La entrada desde $R_t$ exige $-$ y desde $Z_a$ se permite cualquiera de los dos signos. El centro que llega usará orientación propia o reflejada para emitir $C$, según se indica.

### 5.1. Con una S real

Usamos $u=0$ al venir de $R_t$ y $u=\min(a,\lfloor j/2\rfloor)$ al venir de $Z_a$. Se escribe
$$
 B X^{2u} S X^{j-2u}
$$
seguido de esta terminación.

- Si $j$ es par se añade $B T C$.
- Si $j$ es impar y $h\ge1$ se añade $C L (SL)^{h-1} C$.
- Si $j=2n-1$ no se añade nada.

La primera $S$ se conserva cerrada. En el último caso la $S$ es real por hipótesis. Las dos $C$ libres necesarias para las incidencias de marca $C$ y la paridad se recuperan en la cola. En efecto el índice $2n-1$ deja exactamente dos $C$ activas fuera de las mixtas y al menos dos más en la cola si hay una $S$ real y suelta de marca $C$. En las otras dos terminaciones se dejan respectivamente una y dos $C$ libres dentro de la parte activa.

Con $u=0$ se sigue $r$ donde hay cortes, de modo que se llega desde $R_t$ como en §4.1. Desde $Z_a$ se usa $+$. Los cortes de residuo 3 valen $-1$ en el origen y llegan a $1$ o $-1$, o al corte par siguiente de valor 0. En residuo 1 la longitud antigua vale $1$ hasta el grupo $a+1$. Se mantiene $1$ en destino hasta el grupo $u+1$. Si $u<a$, desde el grupo $u+2$ hay corte de residuo 2 con valor $-2$ en todos los grupos restantes. Es la zona que ya ha salido de las mixtas. Por eso se puede pasar de $1$ a ese $-2$ aumentando la longitud. Desde $-1$ o $-3$ en los demás grupos se llega a $-1$ o al $-2$ siguiente.

Los primeros $u+1$ grupos son altos en el sentido de $P_{u+1}$ porque las mixtas van en longitudes impares y no se abre la primera $S$. Después se sigue $q$. Por tanto se conserva la orientación para los hijos.

### 5.2. Sin ninguna S real

Aquí $j<2n-1$. Escribimos $d$ para el número de $L$ que pueden abrirse de las $h$ posibles después de dejar las sueltas exigidas. Las $h-d$ restantes están realmente cerradas.

Si $d<h$ usamos
$$
 A (CCL)^{h-d-1} CC X^{2\lfloor j/2\rfloor} L C,
\qquad
 A=\begin{cases}
 (BCBC)^{d+1}&j\text{ par},\\
 BCX (BCBC)^d&j\text{ impar}.
 \end{cases}
$$
Si $d=h$ usamos las palabras siguientes.
$$
\begin{array}{c|l}
 j=0 &(BCBC)^n C\\
 j>0\text{ par} &(BCBC)^h BCX CC X^{j-1} B\\
 j\text{ impar} &(BCBC)^h CC X^j B .
\end{array}
$$
En la última fila $h\ge1$, por la exclusión de $j=2n-1$. Siempre se empieza en $B$. Por suma, se mantienen los recuentos $2n,2n+1$, con $j$ mixtas y $h-d$ parejas $L$. No se necesita ninguna $S$.

Desde $R_t$ se llega con $-$. En los bloques iniciales $BCBC,BCX$ se usa para el residuo 1 el corte anterior de valor 0, para el residuo 2 ese mismo residuo con valor 0 o el anterior con $1$, y para el residuo 3 el anterior con 0. Se conserva el residuo 0. En cada $CCL$ las primeras dos longitudes dan $-1,-2$. La tercera, ausente, se sirve retrocediendo una. La eventual excepción del origen con valor $1$ en longitud 3 no cae aquí, pues el primer bloque siempre es $BCBC$ o $BCX$. En el último tramo $CC X^l$ las longitudes pares tienen valor $-2$, lo que permite conservar las pares y retroceder desde las impares. La primera $C$ conserva además su longitud. La posible $L$ final devuelve a 0 y la última letra individual termina en $-1$.

Desde $Z_a$ usamos $-$ si todos sus cortes de valor $1$ en residuo 1 encuentran valor 0 en la longitud anterior, contando el origen. Los valores $-3,-1$ en ese residuo pueden retroceder a 0 o $-2$, y los de residuo 3 siempre retroceden a 0 o $-2$. Si no se cumple la condición para $1$, el tramo final de mixtas ya empezó antes de terminar los valores $1$ del origen. En ese caso usamos $+$. Antes de ese tramo el residuo 1 viene con valor $1$ y puede conservarlo o alcanzar el siguiente $-2$. Ya en las mixtas el siguiente $-2$ sirve para cualquiera de $1,-1,-3$. El residuo 3 de valor $-1$ usa el siguiente 0 o $-2$.

Después de entrar invertimos la orientación. Las palabras reflejadas tienen tipo $P_e$ para algún $e$. Si $d<h$ se empieza por $CL X^{2\lfloor j/2\rfloor} CC$ y se sigue por las copias de $LCC$. En esa zona el único valor impar alto es $1$, los residuos 2 faltan y los de residuo 0 tienen valor 0 cuando existen. Si $d=h$ y $j>0$ la zona inicial es $B X^l CC$ con $l$ impar. Tiene las mismas propiedades hasta el primer $C$ inclusive. Las zonas altas terminan en residuo 0. Tras ellas se parte de un corte de residuo 1 de valor $-1$. Los bloques $CBCB$ recorren $-2,-1,-2,-1$ en residuos $2,3,0,1$ y el posible $XCB$ recorre $-1,-2,-1$ en residuos $3,0,1$. Para $j=0,d=h$ se empieza directamente por $C$ y esos bloques. Se obtiene el tipo afirmado.

## 6. Raíces y enlaces de componentes

Se usa cualquier orden de componentes. Tratamos a cada aislado como raíz emisora de $C$ si su índice es par, y de $B$ si es impar. En el primer caso hay al menos una $C$ libre y en el segundo al menos una $B$ libre. Para un aislado usaremos las palabras indicadas específicamente abajo sin necesidad de emitir ninguna arista.

La salida de cualquier componente no aislada es $R_t$ o $Z_a$. En efecto, la última hoja $C$ es $A_t$ con todas las longitudes impares de valor $-1$ y sin cortes en residuo 1 en los primeros $t$ grupos. También es $R_t$. La última hoja $B$ se describió en §4.1. Dejamos libre el signo del enlace, pues en la raíz no se cobra una arista. Las palabras de esta sección se escriben en la orientación de la componente que termina y se pueden reflejar para la continuación donde se indica.

### 6.1. Raíces de marca B

Para $j$ par se usan las palabras $CB$ de §3.2, con la misma condición sobre la presencia de una primera $S$ cerrada. Para $j$ impar se usa
$$
 X^{j-1} T S B X.
$$
Esta palabra es $R_{(j-1)/2}$. Tiene los cortes pares de $A_{(j-1)/2}$ con la posible falta de la longitud $4n$. La longitud $4n-1$ está presente con valor $-1$. Si $j=1$ y no hay una $S$ real, usamos en cambio $BCX T C$, de tipo $A_1$ y $R_1$. Así el comienzo siempre pesa al menos $\beta$.

En consecuencia los destinos son de tipo $A_u$ con la posible falta descrita. Desde $R_t$ se usa la regla de comparación de $A_t$ con $A_u$ de §2. La excepción de valor $1$ en longitud 3 de $R_t$ solo aparece en un interior $CB$ de §3.2 o en la misma palabra si se usa como raíz que emitirá aristas. Ninguna hoja ni aislado sale de la componente con esa excepción. Para la longitud $4n$ ausente se usa $4n+1$ con $+$ y $4n-1$ con $-$. Si el origen tenía un corte en longitud $4n-1$ se lo puede conservar en ese destino, pues su valor antiguo es $-1$.

Desde $Z_a$ se usa $-$. En residuo 1 se usa el anterior de valor 0 y en residuo 3 el anterior de valor 0 o $-2$. El origen y el final se conservan.

### 6.2. Raíces de marca C

En un aislado de índice par tomamos $X^j (SL)^{n-j/2} C$, sin reflejar. Es $A_{j/2}$ y $R_{j/2}$, apta para volver a enlazar.

Para las raíces con aristas se distinguen dos casos.

- Si todas las $L$ posibles son reales, usamos para $j$ par la misma palabra que para un aislado y para $j$ impar la de §3.1 con todas las $L$ reales. Ambas son $A_{\lceil j/2\rceil}$. Se llega desde $R_t$ o $Z_a$ como en §6.1, sin cortes pares ausentes. Para emitir se invierte la orientación. La palabra par empieza entonces por $C(LS)^{n-j/2}$ y termina en $X^j$, por tanto es $P_{n-j/2}$ incluso al abrir las $S$ necesarias. La impar es del tipo $P_h$ ya verificado.
- Si se puede abrir alguna $L$, usamos directamente la regla de cambio $BC$ del §5, incluida la elección de $u$ y del signo según el origen. En efecto, en índice par se dispone de las dos $B$ sueltas y en impar la paridad garantiza una. Las $C$ libres que exige la regla ya están disponibles por la arista saliente y la paridad. El caso $j=2n-1$ no se presenta aquí, pues no quedaría ninguna $L$ para abrir. Cuando se usa §5.2 se toma $d$ después de haber reservado individualmente las $B$ indicadas. La primera letra de la palabra no necesita cobrar una arista. Si esta raíz es la primera de toda la pila usamos en cambio las palabras $q$ de §3.1, $CWCLTC$ o $CWBTC$, siempre que haya respectivamente tres o dos $C$ libres. Si es par y no hay tres $C$ libres, hay una $S$ real y se usa la palabra $BS X^j B T C$ de §5.1 con $u=0$.

### 6.3. Entrada inferior

Para $j=k$, el índice de la última fila inferior de $B$, usamos
$$
 T S B C W\quad(k\text{ par}),\qquad T S W\quad(k\text{ impar}).
$$
Hay $2n-1,2n+1$ letras de $B,C$, las máximas puras y contacto de la $C$ suelta con la primera mixta si hace falta. En cuanto a los cortes, se sigue $q$ hasta terminar $TSB$ si $k$ es par y hasta terminar $TS$ si es impar. A partir del siguiente corte todas las longitudes son pares con valor $-2$. Los cortes de residuo 2 tienen siempre valor $-2$. Por tanto se entra con $+$ a cualquier $A_u$ por la misma comprobación del §2. En la palabra con ausencia de la longitud $4n$ se llega desde esa longitud al final, pasando de $-2$ a $-1$. Desde $4n-1$ se conserva la longitud si existe en el origen. También se entra a $q$ y a la primera palabra especial de §6.2 de la forma $BS X^j B T C$. En ambos casos se conserva la longitud o se usa la siguiente si falta. Para la segunda palabra, el corte antiguo de longitud 1 usa la primera $B$ y el de longitud 2 alcanza $BS$.

Esto cubre todos los inicios. La cola fija funciona como en CB y se puede mantener físicamente del mismo lado durante toda la construcción. Los cambios de orientación son elecciones de lectura para probar ventanas. Al conservar un progenitor en sus hijos no se invierte la orientación entre ellos. Las inversiones para la emisión posterior solo se hacen al empezar a pagar al nuevo progenitor, tras abrir la pareja anterior. El descenso, la proyección, la cuenta de la serie y la pureza son los de CB. Esto prueba el enunciado con la condición indicada. $\square$

El [control local](control_orugas_cb_tramos.py) verifica 571 comparaciones simbólicas de prefijos para $n=1,2$. Para cada transición se comprueba el signo y la regla de §2. En varios casos se probaron simultáneamente todos los cortes posibles de una familia de origen. La prueba general para estos tamaños y los mayores es la de §§2–6.

[Revisión](REVISION_ORUGAS_CB_TRAMOS.md), [registro](control_orugas_cb_tramos.log) y [cierre sin la condición sobre interiores](ORUGAS_CB_COMPLETO.md).
