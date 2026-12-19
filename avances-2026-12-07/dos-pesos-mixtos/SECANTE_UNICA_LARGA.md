# Cuatro marcas y a lo sumo una secante, sin cota de longitudes

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Enunciado y casos

**Teorema.** Existe un entero absoluto $n_0$ con la propiedad siguiente. En un matroide simple de rango tres hay cuatro marcas de pesos enteros positivos arbitrarios y $n\ge n_0$ ordinarios de peso entero positivo común $w$. A lo sumo una recta contiene dos o más marcas y al menos un ordinario. Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

No se restringen los pesos ni los tamaños de las rectas. La prueba es a mano y no da un valor de $n_0$.

Suponemos una sucesión de fallos con $n\to\infty$. Usaremos subsucesiones libremente. Si las marcas son colineales basta [CENTROS_FIJOS](CENTROS_FIJOS.md). Sin secantes sirve [EXTENSION_CENTROS](EXTENSION_CENTROS.md), §§1 y 3. Llamemos $F$ a la única secante, $C$ a sus marcas y $g\ge1$ a sus ordinarios. Ponemos $k=n-g$. Escribimos $K$ para el máximo número de ordinarios en una recta. Por [SECANTE_UNICA](SECANTE_UNICA.md) podemos suponer $K/n\to c>0$.

Usamos el balance de [MARCAS_LIVIANAS](MARCAS_LIVIANAS.md), §2. En los primeros $k$ pisos ponemos las cuatro marcas individuales con incrementos y partes ordinarias. En el piso $s$ la masa además de los pesos propios es $(n-s)w$. Después ponemos los $g$ pisos de $F$ como en SECANTE_UNICA, §5. Las marcas de $C$ van en una sola parte de incrementos $g-1,\ldots,0$ y las exteriores van individuales sin incrementos. Medimos los incrementos y las partes ordinarias en unidades de $w$.

Por cada marca $v$ usamos en los primeros $k$ pisos los incrementos $0,\ldots,h-1$ de cada grupo de $h$ ordinarios en una recta que tiene esa única marca. Para $v\notin C$ retiramos $g$ ceros de esa lista. Es posible porque hay al menos $g$ grupos por las intersecciones con $F$. En orden no creciente obtenemos alturas $j_s(v)$. Como en SECANTE_UNICA, §2, se cumple
$$
 z_i(v)=\sum_h(h-i)^+,\qquad j_s(v)=\#\{i\ge1:z_i(v)\ge s\}.
$$
En particular $z_1(v)\le k$, y los $z_i(v)$ positivos son estrictamente decrecientes. Luego $j_k(v)\le1$ y $j_s(v)\le k-s+1$. Cada restante, es decir, recta sin marcas, de tamaño $h$ pide las partes ordinarias $h-1,\ldots,2$. Se completa con unidades.

Usaremos los siguientes hechos sobre la transición al piso $k+1$.

1. Si hay una marca exterior a cada lado de $C$, basta que en el piso $k$ cada una esté contra su extremo y tenga incremento a lo sumo uno. Los cortes anteriores a $C$ se comprueban desde la izquierda y los posteriores desde la derecha. Si todas las exteriores están juntas y sin incremento en el extremo izquierdo, también basta. El mismo argumento vale reflejado.
2. En cualquier orden de esos tipos cabe la proyección de una pieza pura para las marcas tras reunir $C$. Para cuatro marcas uniformes sirve la palabra del orden previo a la reunión, por [SECANTE_UNICA](SECANTE_UNICA.md), §6. Para una terna y una exterior se usa el producto de su escalera por el intervalo de la exterior. Si $C$ es la terna se proyecta en el eje de la exterior y uno de la escalera. Si $C$ es pareja, contiene la exterior y una de la terna. Al proyectar en los dos ejes de la escalera basta agrandar la letra de esa terna por el peso de la exterior. Esto vale para cualquier lugar de esa letra.

En los demás pasos finales solo disminuye la parte de $F$. El balance, los testigos en $[l,l+w]$ para cada corte propio nuevo $l$ y el encaje de la pieza de las marcas dan la serie y la pureza. Siempre hay al menos dos partes, pues las marcas tienen rango tres.

## 2. Una recta dominante

Sea $c=1$. Tomamos una recta $M$ con $K$ ordinarios y escribimos $t=n-K=o(n)$. Si $M=F$ aplicamos [RECTA_LARGA](../h-salto/RECTA_LARGA.md). Hay a lo sumo dos marcas fuera, y el término $S$ de aquella nota es $O(t)$.

En otro caso $M$ contiene a lo sumo una marca $u$. Tenemos $g\le t+1$ y $k\ge K-1$. Ponemos al final de las composiciones la parte de $M$.

- Si $M$ no tiene marca, esa parte mide $K-s$ hasta $s=K-2$. Desde el piso $K-1$ se suprime, dejando libre la unidad residual.
- Si $M$ tiene a $u$, usamos su torre en orden no creciente, siempre última. Durante cualquier cantidad $O(t+1)$ de pisos iniciales su incremento es $K-s$. En efecto, los otros grupos miden a lo sumo $t$ porque no pueden cortar $M$ en un ordinario.

Así al comienzo hay una zona de $t$ unidades disponibles antes de esa parte, además de los pesos propios de las otras marcas. Su masa permanece constante durante $O(t+1)$ pisos, tantos como necesitemos con cualquier constante fija. El caso $t=0$ no requiere operaciones en esa zona.

### Partes ordinarias secundarias

Para cada restante distinta de $M$ de tamaño $h\ge3$ escribimos $b=h-1$. Tiene al menos $b$ ordinarios fuera de $M$, luego
$$
 2\le b\le t,\qquad \sum b(b-1)\le t(t-1),\qquad \sum b^2\le2t^2 .
$$
En el intervalo de $t$ unidades antes de las marcas de la zona constante reservamos rectángulos de ancho y duración $b$. Ordenamos los $b$ de mayor a menor. En una tanda de duración igual al mayor de los que quedan ponemos tantos anchos sucesivos como entren en $t$. Al no entrar el siguiente, pasamos a otra tanda.

La duración total es $O(t)$. En efecto, el ancho usado por cada tanda no final es al menos $t/2$. Si el siguiente mide a lo sumo $t/2$ se deduce del fallo de entrada, y si mide más, ya el primero de la tanda supera $t/2$. La suma de cuadrados de los anchos de una tanda no final es al menos $t/2$ por la duración de la siguiente. Así basta $t+2\sum b^2/t\le5t$ cuando hay tandas.

En cada rectángulo se hace una parte de tamaño $b$ que baja de uno en uno hasta dos y termina en unidades. Conservamos su comienzo y soltamos por la derecha. Al cambiar de tanda solo se fusionan unidades. El intervalo de $t$ unidades empieza y termina cada operación con extremos fijos. Esto verifica la ventana.

### Torres secundarias

Seguimos el orden de las marcas de la zona constante, de izquierda a derecha. Transferimos las $t$ unidades de antes a después de cada marca $v$ por separado. El máximo incremento $h_v$ de su lista es a lo sumo $t$. Movemos primero $t-h_v$ unidades, una por paso, desde la izquierda de $v$ a su derecha. La marca se desplaza $w$ a la izquierda en cada paso, sin cambiar su peso. Después fusionamos las $h_v$ unidades anteriores a $v$ con esa marca. Recorremos en orden no creciente sus incrementos positivos. Al acortarse la parte soltamos cada unidad por la derecha hasta terminar con su peso propio. Cada nuevo corte tiene testigo exacto o adelantado en $w$.

Los incrementos positivos de $v$ son a lo sumo $t$ en cantidad porque cada grupo deja al menos $h-1$ de sus $h$ ordinarios fuera de $M$. Los intervalos de incrementos aseguran que se llega a cero por pasos de una unidad. En los demás pisos la marca lleva incremento cero. Usamos $O(t+1)$ pisos en total y hay $k-O(t)$ pisos disponibles después. Así las cantidades de ceros son las requeridas.

### Salida

Terminadas esas operaciones, la zona anterior a la parte de $M$ contiene las marcas en su orden propio y después solo unidades. Si $M$ no tiene marca, dejamos todas las marcas exteriores a la izquierda, seguidas por $C$. Al acabar la parte de $M$ se sigue quitando una unidad por paso. Si $M$ tiene a $u$, la cantidad de unidades libres inmediatamente antes de su torre es $n-s-j_s(u)\ge0$. La desigualdad se sigue de $j_s(u)\le k-s+1$ y $g\ge1$. Esa cantidad baja en cero o uno por paso. Esto conserva la ventana.

Si $u\in C$ ponemos $C$ al final con $u$ última. Si $u\notin C$, ponemos primero las otras exteriores, luego $C$ y por último $u$. Cuando $u$ es la única exterior se usa solo $C,u$. En el piso $k$ las exteriores de la izquierda llevan solo sus pesos y $u$ tiene a lo sumo una unidad extra. Sirve la transición de §1. Esto concluye la rama dominante.

## 3. Las alturas para longitudes proporcionales

Supongamos $0<c<1$. Entonces $k=\Theta(n)$. Sea $e$ la cantidad de restantes. La cuenta de Cauchy de [MARCAS_LIVIANAS](MARCAS_LIVIANAS.md), §4, da
$$
 (K-4)^2(n-K)\le en
$$
desde cierto índice. En efecto, hacia una máxima se pierden a lo sumo cuatro pares por cada ordinario exterior a ella. Se obtiene $e=\Theta(n^2)$.

Vamos a usar [MT_COMPARABLE](MT_COMPARABLE.md) con cuatro torres y una cadena ordinaria. Verificamos los cambios debidos a las marcas fuera de $F$. Llamamos $h_v$ al máximo incremento de cada marca y $H$ al máximo tamaño de una restante. El índice cero corresponde a la cadena ordinaria, con $h_0=H-1$ si $H\ge3$ y $h_0=0$ en otro caso. Elegimos una recta por cada máximo positivo. Cada una tiene al menos $h_v$ ordinarios fuera de $F$, también para $v=0$. Son distintas porque se eligieron por un solo índice cada una. Por intersecciones,
$$
 \sum_{v=0}^4 h_v\le k+10 .\tag{1}
$$
En particular $H\le k+1$. Tomamos límites de $g/k$ y de cada $h_v/k$. Diremos que un índice es grande si su último límite es positivo. Si $g=o(k)$ todos los máximos son a lo sumo $(1-\epsilon)k$ para alguna $\epsilon>0$ desde cierto índice, por $c<1$.

Ponemos $B=15$ y usamos
$$
 D_i=\sum_{M\text{ restante}}(|M|-1-i)^+,\qquad
 q_i=\min(D_i,b_i)
$$
en los niveles $1\le i\le H-2$, y $q_i=0$ si no hay demanda. El tope es
$$
 b_i=
 \begin{cases}
 k-i & \lim g/k>0,\\
 k-B-i-1 & g=o(k),\quad 0\text{ grande},\\
 k-B-D(i+1) & g=o(k),\quad 0\text{ no grande}.
 \end{cases}\tag{2}
$$
En el tercer caso elegimos $D$ entero positivo con $1/D<1-\theta$ si $\theta=\lim\sum_{v=1}^4 h_v/k<1$. Si $\theta=1$ ponemos $D=1$. Los topes son positivos en los niveles de demanda y no negativos en el siguiente. Las etiquetas positivas $q_i$ son estrictamente decrecientes. El tamaño de la cadena en el piso $s$ es uno más la cantidad de etiquetas que alcanzan $s$ si hay alguna, y cero en otro caso. Su máximo es $h_0$.

Los restos $R_i=D_i-q_i$ dan cantidades no crecientes $N_j=R_{j-1}-R_j$ de partes de tamaño exacto $j\ge2$. En efecto $R$ es convexa por ser la parte positiva de una sucesión convexa hasta el primer cero posterior a las demandas. Como en MT_COMPARABLE, §2.1, los $N_j$ se anulan para $j>m=\lceil4\sqrt k\rceil$. Solo se usa que cada restante tiene al menos $|M|-1$ ordinarios fuera de $F$. Para recordar el cálculo, si $i\ge m$ hay $f\le i/8$ activas por Cauchy en esos $k$ puntos. Entonces
$$
 D_i\le k+\binom f2-if .
$$
Para $f\ge1$ basta en la primera rama de (2). En la segunda basta para $f\ge2$ y en la tercera para $f\ge2D$. En los demás casos de la segunda rama se usa $H\le(1-\epsilon)k$ y en la tercera $H=o(k)$.

## 4. Espacio y relleno

En esta sección permitimos aplazar algunas listas $B$ pisos, solo cuando
$$
 \sum_{v=0}^4 h_v>n-1 .\tag{3}
$$
Es el caso en que no entran todos los máximos en el primer piso. Por (1) implica $g\le10$ y $\lim\sum h_v/k=1$. Hay por lo menos dos índices grandes pues $c<1$. Para cada marca la existencia de una recta grande de otro índice fuerza una cantidad de grupos de orden $k$ al cortar esa recta. Basta contar sus ordinarios fuera de $F$. Al quitar $g$ ceros quedan muchos más que $B$. En la cadena ordinaria hay al menos $B$ pisos finales vacíos por (2). Así podemos anteponer $B$ entradas nulas quitando otras tantas del final. Las marcas aplazadas siguen aportando su peso propio desde el principio.

Escribimos $a_s(v)$ para el incremento tras el posible aplazamiento, o el tamaño de la cadena si $v=0$. Probaremos
$$
 \sum_{v=0}^4 a_s(v)\le n-s .\tag{4}
$$
En el caso (3) se comprueban aparte los primeros $B$ pisos en §5. Allí dejaremos sin aplazar al menos dos índices de altura máxima tendiente a infinito, que bajarán una unidad por paso durante los primeros $B$ pasos.

**Pisos con $s=o(k)$.** Si $\lim g/k>0$ o $\lim\sum h_v/k<1$, basta (1) y la cota por los máximos. En el resto hay al menos dos índices grandes y la unión de las rectas elegidas para los máximos cubre $k-o(k)$ ordinarios fuera de $F$. Cualquier recta no elegida distinta de $F$ tiene $o(k)$ ordinarios. Así, durante $o(k)$ pasos, cada lista grande baja de uno en uno una vez iniciada. Para una torre solo cuenta su grupo máximo a esas alturas. Para la cadena solo cuenta la restante máxima y el tope del último nivel de (2) es de orden $k$. Sin aplazamientos basta $\sum h_v\le n-1$ y el descenso de uno de esos índices. En (3), desde $s=B+1$ los primeros $B$ pasos ya descontaron al menos $2B$. Después hay al menos un índice grande que sigue bajando. Tenemos
$$
 \sum_v a_s(v)\le k+10-2B-(s-B-1)\le n-s.
$$

**Pisos con $s/k\to1$.** Cada altura es a lo sumo $k-s+B+1$. Para los centros vale por §1 y para la cadena por (2). Si $\lim g/k>0$ basta. Supongamos $g=o(k)$. Si hay al menos dos índices grandes o el índice ordinario es grande, todas las marcas tienen una cantidad de grupos de orden $k$ por una recta grande de otro índice. Por eso $a_s(v)=0$ en todas las marcas desde cierto término. La cadena mide a lo sumo $k-s$ por (2) aun con aplazamiento. Si hay a lo sumo un índice grande y la cadena no es grande, entonces $\theta<1$ y no hay aplazamientos. Para todas las marcas, usando la suma de tamaños de sus grupos a lo sumo $n$, tenemos
$$
 z_i(v)\le n(1-i/(h_v+1))\quad (1\le i\le h_v),\qquad
 a_s(v)\le(h_v+1)(n-s)/n .
$$
La cadena mide a lo sumo $(k-s)/D$, suficiente por la elección estricta de $D$.

**Límite de $s/k$ interior.** Tomamos además límites de cada $a_s(v)/k$. Para cada límite positivo, sea $j=a_s(v)$. Se tienen grupos de tamaño mayor que $j$ con $\sum(h-j)\ge s-B$ por la fórmula de $z_j(v)$ o de $D_{j-1}$ en la cadena. Cada grupo usa al menos $h-1$ ordinarios fuera de $F$. Si hay $l$ grupos para ese índice, contribuyen al menos $s-B+l(j-1)$ incidencias en esos ordinarios. Hay solo $O(1)$ grupos en conjunto, por sus pares exteriores, y las intersecciones cuestan $O(1)$. Si hay dos o más límites positivos, la suma de las alturas correspondientes es a lo sumo $k-2s+O(1)$. Si hay uno proveniente de dos o más grupos, la altura es a lo sumo $(k-s)/2+O(1)$. Con uno de un solo grupo basta $k-s+O(1)$ cuando $g/k$ tiene límite positivo. Cuando $g=o(k)$ basta el máximo $K\le(1-\epsilon)k$, que da $j\le(1-\epsilon)k-s+O(1)$. En todos los casos queda margen de orden $k$. Esto completa la prueba de (4) por subsucesiones.

### Relleno y ventana

Para las partes faltantes de tamaños $2,\ldots,m$ se usan las franjas de [MT_COMPARABLE](MT_COMPARABLE.md), §§5 y 6. Indicamos las condiciones exactas que conservaremos en todos los casos.

Desde el piso $B+1$ o desde el primero si no hubo aplazamiento, las partes de las torres y la cadena están en un orden fijo. Se completan con unidades. Se aplica la transición de MT, también permitida dentro de dos zonas como en [SECANTE_FINAL](SECANTE_FINAL.md), §5.2. Una zona que pierde masa mantiene el origen. Cada parte que baja suelta una unidad por su derecha, salvo la última afectada. Sin bajas se quita una unidad libre por un extremo de su tramo. Al morir la cadena se libera también su unidad residual. En una zona de masa constante se suelta por la derecha si el origen es fijo y por la izquierda si el origen retrocede $w$. Así los cortes tienen testigos en la misma posición o $w$ más adelante, incluidas las fronteras de las zonas.

Hay una cantidad acotada de tramos de unidades. En cada paso entran y salen $O(1)$ unidades por los extremos y las persistentes de un tramo se mueven juntas cero o $w$ a la izquierda. Al desaparecer la cadena se puede conservar un separador de ancho cero. El margen antes de reponer las partes faltantes es
$$
 e+\sum_{j=2}^{m}jN_j ,
$$
por el balance de [SECANTE_UNICA](SECANTE_UNICA.md), §3. El argumento de franjas de largo $\lfloor k^{3/4}\rfloor$ descarta los primeros $B+1$ pisos y el último si hace falta, a coste adicional $O(k)$. Todas las pérdidas son $o(k^2)$ y $e=\Theta(k^2)$. Así se reponen las partes restantes sin afectar el primer piso después de la espera ni el último piso del tablero.

### Cuando no aparece (3)

Por (4) se usan todas las listas desde el primer piso. Ponemos las marcas exteriores en los extremos, una por extremo si son dos. En el medio van las marcas de $C$, la cadena ordinaria y las unidades. La primera torre permanece primera. La última permanece última, porque si baja es la última afectada y no deja unidades detrás. Cuando ninguna parte baja solo se borra una unidad suelta. Por §1, $j_k(v)\le1$ y la transición a $F$ está resuelta.

## 5. El caso de sobrecarga inicial

Suponemos (3). Pasamos a una subsucesión en la que cada $h_v$ es acotado o tiende a infinito. Hay una observación más fuerte que la de §4. Las rectas elegidas para los máximos cubren al menos $\sum h_v-10\ge n-10$ ordinarios fuera de $F$. Una recta distinta de esas y de $F$ contiene a lo sumo $10+5$ ordinarios, por intersección con las elegidas. De aquí se deduce que **cada índice con $h_v\to\infty$**, incluso si $h_v=o(k)$, empieza su lista por $h_v,h_v-1,\ldots,h_v-B$. En efecto, sobre todas esas alturas contribuye solo la recta elegida, y para la cadena el tope del último nivel excede $B$ por (2).

### 5.1. Dos índices en los extremos

Seleccionamos dos índices de máximos tendientes a infinito para dejarlos sin aplazar. Los usamos como extremos de la composición, con todas las demás listas aplazadas, incluidas las de altura acotada. Para dos torres de tamaños de grupos $h_v+1$ y $h_u+1$, sus grupos juntos cuentan a lo sumo $n+1$ ordinarios. Lo mismo vale con una cadena en lugar de una torre porque $h_0=H-1$. Por tanto la suma de esas dos alturas es a lo sumo $n-1$ y caben desde el primer piso.

Durante los primeros $B$ pasos ambos extremos bajan una unidad. Dejamos entre ellos todos los pesos de las marcas aplazadas y las unidades necesarias para completar la masa. En cada paso se gana una unidad entre los extremos. Se puede insertar en cualquier frontera entre dos partes, pues los cortes anteriores a la inserción retroceden $w$ y los posteriores se conservan. La frontera usada da los dos testigos. Los pisos cumplen (4) y la ventana. En el piso $B+1$ se fusionan las unidades previstas con las marcas para iniciar sus listas y se forma la parte ordinaria si estaba aplazada. No hay exigencias nuevas por las fusiones. Se puede fijar de antemano cualquier distribución intermedia de las unidades para ese piso. Para ello abrimos las fusiones, retiramos $B$ unidades de entre los extremos y después las insertamos una a una. Hay al menos $B$ por la ganancia recién calculada.

Si las dos marcas exteriores son grandes elegimos esas dos como extremos. En el medio van las marcas de $C$ y la cadena. Siguen la regla de MT y el relleno de §4. Se hace el paso a $F$ por §1.

### 5.2. Una frontera para dejar libres las marcas de la izquierda

Para las demás elecciones de extremos de §5.1 usaremos dos zonas, izquierda y derecha. Ponemos el índice extremo izquierdo en la primera y el derecho en la segunda. El derecho será grande. Sean $P_s,Q_s$ las sumas de alturas necesarias en cada zona, sin contar pesos propios, desde $s_0=B+1$ hasta $k$. Son no crecientes y $P_s+Q_s\le n-s$. Además
$$
 P_s\le k-s .\tag{5}
$$
Para $s=o(k)$ se sigue de (1) porque el extremo derecho tiene máximo de orden $k$. En los límites interiores de $s/k$ se sigue de la holgura de orden $k$ de §4 y $g\le10$. Cuando $s/k\to1$ todas las marcas tienen altura cero y la cadena mide a lo sumo $k-s$.

Damos a la izquierda la siguiente cantidad de unidades de masa, contando las que forman los incrementos o la cadena de esa zona.
$$
 l_s=\max_{s_0\le u\le s}(P_u-s+u).
$$
Se cumple $l_{s_0}=P_{s_0}$, $l_{s+1}=\max(P_{s+1},l_s-1)$ y $l_k=0$ por (5). La capacidad derecha es
$$
 n-s-l_s=\min_{s_0\le u\le s}(n-u-P_u)\ \ge Q_s
$$
pues $Q$ no crece. En cada paso una sola zona pierde masa. Podemos realizar esas capacidades desde $s_0$ por la libertad de distribución al final de §5.1. El sobrante de la derecha se sitúa antes del extremo derecho. Usamos §4 en las dos zonas. Al terminar, a la izquierda solo están los pesos individuales. En la derecha hay todas las $g$ unidades finales.

Supongamos que algún índice ajeno a las torres de $C$ tiene máximo tendiente a infinito. Si hay una torre grande de $C$, la elegimos como extremo derecho. A la izquierda ponemos como extremo ese índice ajeno y en su zona todas las marcas exteriores. La cadena va a la derecha salvo si era el extremo izquierdo. Todas las torres de $C$ van a la derecha.

Si no hay torre grande de $C$, hay dos marcas exteriores grandes o hay una y la cadena es grande. El primer caso ya se trató en §5.1. En el segundo, la marca exterior grande es el extremo izquierdo y la cadena el derecho. Todas las marcas exteriores van a la izquierda y las de $C$ a la derecha. En cualquiera de estas elecciones, en el piso $k$ la izquierda contiene exactamente las marcas exteriores en su orden propio. Podemos pasar al tramo de $F$.

### 5.3. Tres máximos no acotados en la secante

Nos quedan solo índices de máximo acotado fuera de las torres de $C$. Supongamos primero que hay tres máximos tendientes a infinito en $C$. Entonces $C$ es terna y hay una única marca exterior $p$. Elegimos dos torres grandes de $C$ y usamos §5.1 entre ellas. La tercera torre y la cadena se aplazan. La marca $p$ se coloca primera, antes de ese intervalo, con su lista sin aplazar. Las dos torres elegidas y la de $p$ caben inicialmente porque en (1) se ha omitido la tercera altura no acotada.

Reservamos al inicio un tramo fijo para $p$ con su peso y $h_p$ unidades de capacidad. En cada paso en que baja su incremento soltamos la unidad a su derecha, dentro del tramo. Las inserciones de §5.1 se hacen solo entre las dos torres elegidas. Estas dos torres y $p$ son las únicas activas antes de $s_0$. Al llegar a $s_0$, hay sitio entre las dos elegidas para los aplazamientos incluso descontando el tramo fijo. En efecto $n-1-\sum h_v+B\ge0$ por (1). Desde $s_0$ permitimos de nuevo la regla ordinaria de MT sobre toda la composición. La marca $p$ permanece primera y termina con incremento cero. Esto basta para §1.

## 6. Solo dos máximos no acotados, ambos en la secante

Llamamos $u,v$ a las dos marcas correspondientes. Ambas son grandes porque debe haber al menos dos índices grandes. Sus pesos son $a,b$. Las rectas de sus máximos cubren $n-O(1)$ ordinarios. En efecto, por (3) los dos máximos suman al menos $n-O(1)$ y las dos rectas se cortan a lo sumo una vez.

### 6.1. Alguno de los dos pesos es a lo sumo $w$

Supongamos $a\le w$. Elegimos $u,v$ como extremos izquierdo y derecho de §5.1. La zona izquierda de §5.2 recibe $u$ y después todas las marcas exteriores. La derecha recibe las otras marcas de $C$ y la cadena ordinaria. El extremo derecho es grande, así que funciona (5). El piso $k$ empieza por el peso $a$ y los pesos individuales de las exteriores, sin unidades intermedias.

En el piso $k+1$ escribimos solo las exteriores en ese orden y después la parte de $F$, que ahora incluye a $u$. Cada corte exigido es el fin de un prefijo de las exteriores. Su testigo anterior se encuentra exactamente $a$ más adelante y sirve porque $a\le w$. En los pasos siguientes solo baja la última parte. Vale el encaje de §1.

### 6.2. Ambos pesos son al menos $w$

Usamos dos paredes como en [CUATRO_PESADAS](CUATRO_PESADAS.md), con estas cotas en lugar de una hipótesis sobre el peso relativo a $K$. Quitamos las otras dos marcas $p,q$ y conservamos $u,v$ en el núcleo $Q$. La recta $F$ sigue conteniendo $u,v$ y $g$ ordinarios. Las rectas que evitan a $u,v$ en el núcleo son al menos $e$, pues conservan las restantes originales. Así se aplica [MT_COMPARABLE](MT_COMPARABLE.md) a las dos torres, con $d=g=O(1)$ y $k=n-g$. Los dos máximos de torre se conservan. En efecto, al retirar $p,q$ no cambia ninguna recta por $u$ o $v$ que contenga ordinarios fuera de $F$, por unicidad de la secante. Las dos torres son grandes y sus máximos suman $k+O(1)$. Si hay aplazamientos en §3 de esa nota elegimos como extremos precisamente esas dos torres. En todo caso quedan sin aplazar. Se mantienen primera y última, respectivamente, en todos los pisos por la regla de MT.

Sea $W=nw+a+b$. El núcleo tiene una realización pura en pisos de espesor $w$ sobre el eje $z$. En el piso $s$ sus monomios cumplen
$$
 z<sw,\qquad y<W-sw-a-j_s(u)w,\qquad x<W-sw-b-j_s(v)w .
$$
Aquí las torres de $u,v$ corresponden a los grupos fuera de $F$, como antes. Para la pared de $p$ en $y,z$ basta un corte propio $L$ de la composición de sus clases, medido en $z$, con
$$
 sw\le L\le sw+a+j_s(u)w .\tag{6}
$$
Para la de $q$ se usan $b,j_s(v)$. Son las inclusiones de [CUBO](../h-salto/CUBO.md).

En cada pared ponemos primero todas las clases puramente ordinarias. Si el punto de la pared está en $F$, estas clases cubren exactamente $k$ unidades, pues queda una clase conjunta de $u,v$ con los $g$ ordinarios. Si está fuera de $F$ cubren $n$ unidades. Una clase por una marca de $Q$ no puede incorporar ordinarios salvo en $F$, por la unicidad de la secante. Por tanto los cortes finales de las clases puramente ordinarias llegan al menos hasta $kw$ y todos son propios.

Entre esas clases puramente ordinarias ponemos primero las de tamaño al menos tres en unidades de $w$. Su suma de tamaños es $O(1)$. En efecto, cada una corta las dos rectas de los máximos a lo sumo una vez a cada una. Por tanto necesita al menos un ordinario fuera de su unión, y los conjuntos de ordinarios de las clases de una misma pared son disjuntos. Solo quedan $O(1)$ ordinarios fuera. Mientras $sw$ está dentro de ese primer tramo, el exceso del primer corte suficiente es $O(w)$ y $j_s(u),j_s(v)$ tienden a infinito uniformemente en los $O(1)$ pisos considerados. En el resto el exceso es a lo sumo $w$ porque los tamaños son uno o dos. Así vale (6) en ambas paredes.

Falta la arista común. La recta $pq$ no contiene ordinarios porque no es $F$. Puede contener una de las dos marcas $u,v$, pero no ambas. Si la contiene, ponemos su clase al final en las dos paredes. Esa clase solo tiene la masa de esa marca en $Q$. Si no la contiene, no hay prescripción. En ambos casos las escaleras son puras y satisfacen las exigencias de CUBO con dos vértices. El pegado concluye esta rama.

Esto contradice toda posible sucesión de fallos y prueba el teorema. $\square$

## 7. Obstáculos de los primeros intentos

La suma de los máximos puede exceder la capacidad inicial por intersecciones. Por ejemplo, tomemos dos marcas $u,v$ con un único ordinario en $F=uv$. Pongamos $d$ ordinarios en una recta por $u$ y otros $d$ en una por $v$, con un ordinario común entre esas dos listas y ninguno en $F$. Hay $n=2d$ ordinarios. Para cada una de las otras dos marcas hagamos una terna con un ordinario no común de cada lista, usando cuatro ordinarios distintos. Completamos por pares. Para $d\ge3$ los máximos de las cuatro torres suman $2(d-1)+2=n$ y el primer piso tiene solo $n-1$ unidades disponibles. No se puede empezar con todos los máximos.

En el caso de dos máximos no acotados solo en $C$, poner esos dos extremos en la pila puede separar las marcas de la secante. Al reunirlas en el tramo final, el desplazamiento de §6.1 puede superar $w$ si ambas son pesadas. El cambio a dos paredes de §6.2 usa precisamente que los grupos de tamaño al menos tres fuera de los máximos ocupan solo $O(1)$ posiciones por pared. Con varias secantes se perderían también las cotas sobre las clases de las marcas en esas paredes. El argumento no da el caso general.

[Revisión independiente](REVISION_SECANTE_UNICA_LARGA.md).
