# Centros con cociente acotado y sin límite de franjas

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Sea $N$ simple de rango tres con pesos enteros positivos. Los puntos se dividen en una base $Q$ y una lista de centros $T$, ambas no vacías. Ninguna recta contiene tres centros. Cada centro agrupa los puntos de la base según las rectas que forman con él. Contamos también las sueltas. Sea $K$ la masa máxima de esos grupos. Se elige un último centro de peso libre y se ordena el resto por peso no decreciente.

Pedimos la entrada de [Masa media por centro](MEDIA_POR_CENTRO.md), en adelante MC, §2, para ese orden. Es decir, el ideal de la base admite proyección en la escalera de la lista del primer centro con el grupo de la recta por los dos primeros en un extremo si existe. En rango inferior a tres se toma el vacío. Sirve en particular una base uniforme con grupos de uno o dos puntos en la primera lista. Si hay un solo centro basta la entrada.

**Teorema.** Para todo real $R\ge1$ existe una constante explícita $C_R$ tal que, si los pesos de los centros salvo el último están en
$$
 [B,RB],\qquad B\ge C_R K ,
$$
el vector $h$ del dual de la expansión es una O-sucesión pura.

No se acota la cantidad de pesos distintos, no se exigen huecos entre ellos ni se piden tamaños mínimos de las clases. La base puede tener pesos arbitrarios. Se permiten todas las ternas mixtas y también rectas mixtas largas con la entrada indicada. Por ejemplo sirve todo el intervalo $[B,2B]$ con una misma cota para $B/K$, aunque los pesos ocupen todos sus enteros.

Usaremos [Número de franjas](NUMERO_DE_FRANJAS.md), en adelante NF, para el arranque. El paso principal combina [Balance por color](BALANCE_COLORES.md) con dos auxiliares que se intercambian como en [Dos auxiliares](DOS_AUXILIARES.md). Al intercalar los colores en todas las filas se pueden comparar **cortes del mismo rango**, aun al cambiar de franja y aun si las masas de base adheridas a los centros de una franja varían mucho. Aquí rango de un corte solo significa número de bloques de centro interiores que preceden al corte en la lectura indicada.

## 2. Elección de los auxiliares

Ponemos $s=\lceil4R\rceil+2$ y tomamos $F_s,\eta_s$ de NF. Elegimos
$$
 \xi=\min(1/16,\eta_s/2),\qquad
 l=\left\lceil(10^4 R/\xi)^2\right\rceil,\qquad
 C_R=\max(F_s,10^4 l/\xi).
$$
En la prueba todas las masas se dividen por $K$. Escribimos $b=B/K$ y $D=w(Q)/K$. Así un aporte de base a un bloque de centro mide a lo sumo uno y también un bloque ordinario mide a lo sumo uno.

Recorremos en orden creciente los centros salvo el último. Al menor pendiente lo llamamos provisionalmente $J$, identificando un centro con su peso cuando no haya confusión. Buscamos el primer $H$ con $H-J\ge\xi b$. Solo en el primer tramo, si el segundo peso $w(y)$ existe y es menor que $J+\xi b$, elevamos para esa búsqueda el umbral a $H-J\ge2\xi b$.

- Si no existe, cerramos el tramo restante y terminamos el recorrido.
- Si $H-J>b/4$, cerramos todos los puntos pendientes hasta justo antes de $H$ y repetimos desde $H$.
- Si $\xi b\le H-J\le b/4$, fijamos esos dos auxiliares y terminamos el recorrido.

Los mínimos sucesivos están separados por más de $b/4$. Hay a lo sumo $s$ tramos y cada tramo cerrado tiene ancho a lo sumo $2\xi b$. Si no se fijaron auxiliares, NF da el resultado para la lista completa, ya que el ancho relativo es a lo sumo $\eta_s$. Si se fijaron, las letras de los tramos cerrados, que llamaremos anteriores, pesan a lo sumo $J-b/4+2\xi b\le J-1$. Las demás, fuera de $J,H$ y del último libre, se llamarán posteriores y pesan al menos $J$.

Usamos el orden de inserción
$$
 \text{anteriores},\quad J,\quad H,\quad
 \text{posteriores por peso no decreciente},\quad \text{último libre}.
$$
Solo se ha adelantado $H$. Si no hay anteriores, el primer centro sigue siendo $J$. El grupo para $H$ en la palabra de $J$ podría ser diferente del reservado en la entrada. Tratamos este detalle en §3.

## 3. Entrada en la primera fila con ambos auxiliares

Si hay anteriores, aplicamos NF a ellos con $J$ como último libre. La primera lista y su reserva son las del orden inicial. En la palabra de $J$ podemos reservar en un extremo el grupo de la recta $JH$ si existe. Es un bloque ordinario de masa a lo sumo uno, porque esa recta no contiene otros centros. Vale el argumento de la última reserva de NF, §4.

Cuando no hay anteriores y $H$ es el segundo del orden original, la entrada ya pide esa reserva. En estos dos casos, en la palabra de $H$ ponemos el bloque de $J$ en el extremo correspondiente al grupo $JH$ de la palabra anterior, si existe. El avance permitido es $J$. Ese bloque tiene masa $J$ más la reserva, y los demás bloques no exceden $J$. En el extremo opuesto colocamos el grupo de base de la recta por $H$ y el centro siguiente, si existe. Es ordinario y distinto del bloque de $J$.

La fila que sigue es la primera con ambos auxiliares como letras. Ponemos $H$ en el borde que se acaba de preparar y $J$ en el opuesto. El avance permitido es $H$. Solo el bloque de $H$ puede dar una zona prohibida, de longitud igual a la reserva en ese borde. Queda así libertad completa para los bloques interiores.

**Ajuste si no hay anteriores y el segundo centro original es $y\ne H$.** Usamos $J,y,H$ y luego los posteriores restantes en orden creciente y el último libre. En la palabra de $y$ ponemos el bloque de $J$ en el borde preparado por la entrada, y la reserva $yH$ en el opuesto si existe. En la palabra de $H$ ponemos el bloque de $y$ en este segundo borde y el de $J$ en el primero. El avance permitido es $w(y)\ge J$. La zona de $y$ se cubre con la reserva y la de $J$, de longitud a lo sumo uno, con el antiguo bloque de $J$. En la primera fila con ambos auxiliares el avance permitido es $H$, y $w(y)<J+\xi b\le H-1$ por el ajuste de §2. Podemos poner a $H$ en cualquiera de los bordes, pues su zona de longitud a lo sumo uno queda dentro de un bloque de centro viejo. Ningún otro bloque tiene zona. Por tanto se mantiene la libertad interior.

## 4. Orden de los bloques interiores

En cada fila a partir de la primera con ambos auxiliares llamamos lectura propia a la que empieza en $H$ y termina en $J$. Intercambiamos los bordes físicos de $H,J$ al avanzar una fila. En las comparaciones se leen las dos palabras en la lectura propia de la **nueva**. Por tanto en ese sentido la antigua comienza en $J$ y termina en $H$.

Sean $n$ los centros interiores de una fila, es decir, todos los presentes como letras salvo $J,H$. Dividimos el intervalo $[0,Rb]$ en $l$ colores consecutivos de ancho $h=Rb/l$, asignando cada frontera a un solo color. En un color con $n_i$ letras interiores damos a sus posiciones los parámetros
$$
 \frac{a-1/2}{n_i},\qquad 1\le a\le n_i .
$$
En un sentido físico fijo ordenamos todas las posiciones por parámetro creciente, desempatando por un orden fijo de colores. Al invertir, los parámetros se complementan y se obtiene la misma regla con el desempate inverso. Las letras de un color se asignan libremente a sus lugares, manteniendo cada bloque real con su aporte de base.

Sea $\bar w_i$ la media de las masas de las letras de centro de ese color en la fila, sin los aportes de base, y $V_i$ la suma de esos aportes. Omitimos en las sumas los colores vacíos. Por Balance por color, con $\delta=h+1$, podemos ordenar las letras dentro de cada color de modo que en cada prefijo de $k$ bloques interiores, de cantidades $k_i$ por color, la masa de esos bloques difiera de
$$
 \sum_i k_i\bar w_i+\sum_i \frac{k_i}{n_i} V_i
$$
en a lo sumo $E=(h+1)(7\sqrt l+2)$. En efecto los bloques de un color tienen masas en un intervalo de ancho $h+1$. La cota se conserva en el sentido contrario por complemento.

Si $n>0$, sea $u=k/n$. Hay un parámetro $x$ del corte, por ejemplo el último incluido, tal que $|k_i-x n_i|\le1$ para todos los colores, incluso en un empate. Para el origen usamos cero. Entonces $|k-xn|\le l$ y $\sum_i|k_i-u n_i|\le2l$. Como $V_i\le n_i$, podemos sustituir el segundo sumando por $u\sum_i V_i$ con error adicional a lo sumo $2l$.

## 5. Relleno y excedente de la base

Hay $n+1$ huecos interiores de rango $k=0,\ldots,n$ entre bloques con centro. El corte de comparación de rango $k$ es el que sigue a todo el relleno ordinario de ese hueco, inmediatamente antes del siguiente bloque con centro. Denotamos por $v_H,v_J$ los aportes de la base a ambos auxiliares, por $U$ la masa de los bloques ordinarios de la fila y ponemos
$$
 L_n=\max(0,D-2(n+2)),\qquad Z_n=D-L_n .
$$
Como mucho $n+2$ unidades están adheridas a centros, por lo que $U\ge L_n$.

Elegimos un hueco distinguido cualquiera en la primera fila con ambos auxiliares. En cada paso siguiente elegimos en la nueva el hueco del **mismo rango en el sentido de la comparación** que en la vieja. Es posible porque el número de interiores crece en uno. Si una fila tiene hueco distinguido de rango $j$, los objetivos de relleno ordinario acumulado hasta el final de cada hueco de rango $k$, en el sentido en que se construye, son
$$
 (U-L_n)\frac{k}{n}+L_n [k\ge j]\qquad(n>0).
$$
Aquí los corchetes indican uno o cero según se cumpla o no la condición. Las metas son no decrecientes y terminan en $U$. Se alcanzan con error a lo sumo uno por defecto agregando bloques ordinarios enteros en cualquier orden. Para $n=0$ el único hueco recibe todos los ordinarios.

Al invertir la lectura, el final de un hueco pasa a ser el comienzo del hueco reflejado. En la lectura invertida, el relleno acumulado hasta el final del hueco $k<n$ es el complemento del relleno en la lectura original hasta el final del hueco $n-k-1$. Por ello la contribución $L_n$ se cuenta exactamente desde el rango reflejado del hueco distinguido y la fracción uniforme cambia de $k/n$ a $(k+1)/n$. La diferencia es a lo sumo
$$
 (U-L_n)/n\le 2(n+2)/n\le6.
$$
En $k=n$ se usa el total. Por tanto en ambas lecturas el error es a lo sumo siete.

Juntando §4 y el relleno, la masa antes del siguiente bloque con centro, **excluido el primer auxiliar**, difiere de
$$
 \sum_i k_i\bar w_i+u Z_n+L_n[k\ge j]                             \tag{1}
$$
en a lo sumo $E+2l+9$, porque $\sum_i V_i+U-L_n=Z_n-v_H-v_J$. En $n=0$ ponemos $u=0$ y sigue valiendo la cota pues $Z_0\le4$.

## 6. El mismo rango en dos filas

En la nueva hay $n$ interiores, en la antigua $n-1$. El nuevo centro incorporado es una letra de peso $W\ge J$, máximo entre los interiores. Hay un solo color $p$ cuya cantidad aumenta en uno. Sus parámetros nuevos entrelazan los antiguos, empezando y terminando por uno nuevo. En efecto
$$
 \frac{a-1/2}{n_p}<\frac{a-1/2}{n_p-1}<\frac{a+1/2}{n_p}
 \quad(1\le a<n_p).
$$
La posición de los demás colores respecto a los parámetros es fija.

Consideremos un bloque interior nuevo después de $k$ interiores, de color $i$, que empieza en $z$ y tiene masa $a>W$. Su zona prohibida es $(z,z+a-W)$, de longitud a lo sumo uno. Comparemos los primeros $k$ interiores de ambas palabras.

- Si $i=p$, los recuentos por color son idénticos. En efecto antes del parámetro nuevo hay tantos de color $p$ en ambas listas por el entrelazado, y los demás parámetros se cortan igual.
- Si $i\ne p$, antes de esa misma posición fija el número de $p$ nuevos excede al antiguo en cero o uno. En el primer caso hay igualdad de recuentos. En el segundo, para llegar a $k$ en la antigua hay que incluir justamente esa posición de color $i$. Los recuentos nuevos tienen entonces un $p$ más y un $i$ menos que los viejos.

Solo cambia la media de peso sin aporte del color $p$, y al multiplicar su variación por el recuento antiguo cuesta a lo sumo $h$, por la fórmula del promedio tras incorporar una letra. Si el color era vacío no hay coste. En el caso de intercambio, $W$ y la letra del bloque de color $i$ difieren en menos de uno porque hay zona. Así las dos medias nuevas difieren en a lo sumo $2h+1$. En total el primer sumando de (1) cambia en a lo sumo $3h+1$.

Los indicadores del último sumando de (1) son iguales por construcción. La variación de $L_n$ y la de $Z_n$ son a lo sumo dos cada una. Para $n\ge2$ la diferencia de fracciones es $k/(n(n-1))\le1/n$ y $Z_{n-1}\le2(n+1)$. Así el cambio del segundo sumando es a lo sumo cinco, también en $n=1$ donde $k=0$.

Sea $t$ el corte antiguo al final del hueco de rango $k$. Al restituir los primeros auxiliares llegamos a
$$
 |z-t-(H-J)|\le 2E+4l+3h+27\le \xi b/2 .
$$
En efecto $7\sqrt l+2\le9\sqrt l$, $R/\sqrt l\le\xi/10^4$ y $l\le\xi b/10^4$. Por tanto $0\le z-t\le b-1$. Inmediatamente tras $t$ hay un bloque antiguo con centro de masa al menos $b$, incluso en el último hueco porque sigue el segundo auxiliar. La zona queda dentro de ese bloque, sin cortes prohibidos.

El bloque inicial nuevo de $H$ puede tener zona de longitud a lo sumo $H-J+1$, cubierta por el bloque inicial antiguo de $J$ de masa al menos $b$. Desde el otro extremo el nuevo de $J$ tiene zona de longitud a lo sumo uno y allí estaba $H$. Los ordinarios pesan a lo sumo uno. Esto verifica simultáneamente todas las ventanas a partir de la primera fila con auxiliares. La entrada, los bloques reales y el [Teorema 1 de la raíz](../../RESULTADO.md) dan la serie y la pureza. $\square$

[Primera revisión independiente](REVISION_COCIENTE_ACOTADO.md) y [segunda](REVISION_COCIENTE_ACOTADO_B.md).
