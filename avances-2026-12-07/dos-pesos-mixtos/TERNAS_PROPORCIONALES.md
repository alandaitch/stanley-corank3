# Centros con una proporción positiva de ternas en cada perfil grande

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $T$ una recta completa de un matroide simple de rango tres. Los centros en $T$ tienen pesos enteros positivos arbitrarios. Los $n$ exteriores tienen un peso común entero positivo $w$. Toda recta distinta de $T$ tiene a lo sumo tres exteriores. En el perfil $(t,s)$ de cada centro, $t$ cuenta las ternas de exteriores y $s$ cuenta sus pares y ternas como grupos.

**Teorema.** Para cada $\eta>0$ hay $n_0(\eta)$ con la propiedad siguiente. Si $n\ge n_0(\eta)$ y cada centro con $t>0$ y $s\ge2$ cumple
$$
 t\ge\eta n ,
$$
el vector $h$ del dual de la expansión es una O-sucesión pura.

No hay cota sobre la cantidad de centros, sobre los pesos ni sobre la cantidad de perfiles distintos. Se admiten todos los centros binarios $(0,s)$ y los de perfil $(1,1)$. Se permite que todos los pares exteriores estén en rectas que tocan a $T$.

Usamos [BANDAS_ROTATIVAS](BANDAS_ROTATIVAS.md), abreviada BR. La novedad adicional es poder cumplir las hipótesis de ese lema aunque falten unidades libres. Cuando hace falta, reservamos dos bloques de centros en los extremos de la tabla. La prueba es a mano y no calcula el umbral.

## 2. Preparación

Si el resultado fallara habría una sucesión de fallos con $n\to\infty$. Llamamos grandes a los $p_0$ centros con $t>0$ y $s\ge2$. Por [RESERVAS_CENTROS](RESERVAS_CENTROS.md) y por la cuenta de pares exteriores se cumple
$$
 n/4-O(1)\le p_0\le n/(6\eta).
$$
Su coste individual es $2t+s\le n$. Sean
$$
 F_0=\binom n2-\sum_{\text{grandes}}(2t_i+s_i),\qquad
 \lambda_0=\frac{\binom n2-F_0}{np_0}.
$$
Pasando a una subsucesión suponemos que $\lambda_0$ tiene límite.

Recordamos la tabla de [COLUMNAS_RAYOS, §2](COLUMNAS_RAYOS.md). En las filas $r=0,\ldots,n-1$ el centro $i$ recibe su peso más $w$ veces una entrada. En su columna hay $t_i$ doses, $s_i$ unos y los demás valores son cero. Un par que evita los centros da una unidad libre de masa $w$. Una terna que los evita da una unidad y una parte doble. Se piden sumas de fila $r$ en unidades, sin los pesos propios. La condición (P) exige incrementos de cero o uno en cada prefijo de esta tabla.

Podemos usar primero unidades libres en lugar de las partes dobles. Una vez obtenida (P), fusionamos parejas disjuntas de unidades contiguas en cualquier fila. Si al fusionar se borra un testigo de la ventana, uno de los dos extremos de esa pareja es el otro testigo posible. La serie solo requiere las multiplicidades globales de las partes libres. Usaremos también la reinserción de las cadenas de [TRES_BANDAS_DENSAS, §9](TRES_BANDAS_DENSAS.md), abreviada TB.

Fijemos los $v_j$ y $b$ de BR. Sean $m$ la cantidad de bordes y $\alpha>0$ tan pequeño que $6\alpha<\min_j v_j$. Fijemos constantes enteras
$$
 H>10/\alpha,\qquad C>10(H/\alpha+2bm+10),\qquad K=10C .
$$

## 3. Cuando hay bastantes unidades libres

Tratamos dos situaciones.

- Si $F_0\ge Cn$, quitamos en una cadena los centros binarios y en otra los de perfil $(1,1)$. Ponemos $L=0$.
- Si $F_0<Cn$ y $\lambda_0\to1$, quitamos los de perfil $(1,1)$ y $100K$ centros grandes de igual $t$ en la misma cadena. Conservamos los binarios. Ponemos $L=K$.

En la segunda situación existe la cadena desde cierto índice. En efecto $2t+s\le(n+3t)/2$, luego el promedio de $n/3-t$ entre los grandes es $o(n)$. Al menos la mitad de ellos están en un intervalo de $o(n)$ valores de $t$ junto a $n/3$, por la cota del doble del promedio. Podemos seleccionar $100K$ de un mismo valor allí. Sus perfiles son comparables ordenando por $s$. Cada uno cuesta $n+o(n)$.

Quedan $p=p_0-O(1)$ grandes de coste total $E=np\lambda$. Ponemos $F=\binom n2-E$. Se cumple $F\ge Cn$ en la primera situación y $F\ge90Kn$ en la segunda. Fijamos $h_j$ por redondeo de $nv_j$.

### Las sumas de fila

Elegimos $k_r$ como en TB, §4, ahora con $m$ bordes. Detallamos las constantes necesarias. Empezamos en $f_0=0$ y hacemos subir $f$ en uno por fila salvo dentro de $[0,L+4]$ y de los $[h_j-b,h_j+b]$, donde queda constante. Para $S=\sum_r f_r$ y $c=E/S$ se tiene
$$
 S\ge\binom n2-(L+4+2bm)n,\qquad
 c\ge\eta,\qquad 1-c\ge C/n
$$
desde cierto índice. La segunda cota usa $p\ge n/4-O(1)$ y la última usa la cota de $F$ correspondiente a cada situación.

Tomamos $k_r=\min(2p,\lfloor c f_r\rfloor)$. Se tiene $c f_r=2p\lambda r/n+O(1)$. El recorte afecta a lo sumo $O(1)$ filas y cuesta $O(1)$ en total porque $\lambda\le1$ y $p$ es de orden $n$. Faltan menos de $2n$ unidades para llegar a $E$. Entre $a=\lfloor\alpha n\rfloor$ y $d=\lfloor5\alpha n\rfloor$ podemos aumentar hasta
$$
 \min(k_a+r-a,\ k_d,\ k_r+H).
$$
No hay recorte ni tramos constantes de $f$ en este intervalo. Entre $2\alpha n$ y $4\alpha n$ el mínimo vale $k_r+H$ desde cierto índice por $(1-c)\alpha n\ge C\alpha>H+2$ y $c\alpha n\to\infty$. Se pueden ganar más de $2n$ unidades. El argumento de TB, §4, permite subir de una en una conservando los incrementos en cero o uno hasta sumar $E$.

Sea $q_r=\min(L,(r-2)^+)$ y $R_r=r-k_r-q_r$. El bloque de coste $q_r$ se reserva para los binarios conservados. Dividimos $R_r$ entre $A_r$ y $B_r$ por techo y piso de la mitad. Si $L>0$ ponemos las dos primeras unidades a la izquierda en $A$ y dividimos así solo las que sobran. Tenemos todas las hipótesis de BR para $A,k$. En las mitades de los intervalos de borde se alternan los incrementos de $A,B$, pues $q$ ya es constante allí.

### Completar la tabla

Aplicamos BR a los $p$ grandes. Como en TB, §9, ponemos las unidades $A$ a la izquierda y las $B$ a la derecha. Después de ellas ponemos el bloque $q$ si corresponde. Su coste total supera $Cn$ si $L>0$. Entre los binarios conservados hay menos de $Cn$ unos y cada carga es a lo sumo $n/2$. Completamos con columnas libres de un solo uno. Para las $j\le K$ mayores cargas alcanza $j(n-K-2)\ge jn/2$ en el criterio de flujo de COLUMNAS_RAYOS, §3. Para $j>K$ basta la suma total. Así se obtiene (P).

Si $V$ cuenta las ternas que ahora evitan a los centros, se tiene $3V\le F$. Los tramos de $A,B$ permiten al menos $(F-Ln-2n)/2\ge F/3$ fusiones. Hacemos $V$ de ellas. Si $L=0$, hay una unidad inicial en cada fila positiva. Reservamos la última pareja de la fila $n-1$ para la cadena de perfil $(1,1)$ si existe. Si $L>0$, hay una unidad inicial en la fila uno y dos desde la fila dos. Para el mayor perfil de la cadena quitada fusionamos al principio de cada fila requerida por sus ternas. Las unidades y los doses alcanzan igual que en TB, §9. Reinsertamos las cadenas por sus paredes. Se descartan ambas situaciones.

## 4. Dos bloques laterales cuando faltan unidades

Resta $F_0<Cn$ y $\lim\lambda_0<1$. Quitamos solo los centros de perfil $(1,1)$ en una cadena. Conservamos todos los binarios, incluso los de carga cero. Escribimos
$$
 F_0=B+U,\qquad U=P+3V,
$$
donde $B$ es la suma de las cargas binarias y $P,V$ cuentan las rectas de dos y tres exteriores que ahora evitan a los centros.

Un salto en el instante $d\in[1,n-1]$ agrega uno desde la fila $d$ en adelante. Su longitud es $n-d$ y su coste es esa longitud. Para una lista de longitudes distintas la suma de sus indicadores de salto da una secuencia de incrementos cero o uno.

### 4.1. Los dos tramos extremos

A la izquierda ponemos las columnas binarias. Para su suma de fila usamos una lista de longitudes distintas de suma $B$. Tomamos sucesivamente $n-1,n-2,\ldots$ mientras alcancen los fondos y, si sobra algo, terminamos con ese resto menor que la próxima longitud. Hay $O(1)$ longitudes por $B<Cn$. Mayorizan las cargas binarias. En efecto, mientras la suma parcial use solo longitudes de la lista inicial, cada una supera $n/2$ desde cierto índice. Al llegar al resto basta el total. El criterio de [COLUMNAS_RAYOS, §3](COLUMNAS_RAYOS.md) da este tramo con (P). Denotamos por $Q_r$ su suma de fila.

A la derecha de toda la tabla pondremos un tramo de unidades libres de suma $G_r$. Queremos saltos distintos de coste total $U$ que permitan $V$ fusiones.

- Si $U$ es cero, uno o dos, basta la lista vacía o la única longitud $U$ positiva.
- Si $3\le U\le 2n/3$, usamos las longitudes $\lfloor(U-1)/2\rfloor$ y $U-\lfloor(U-1)/2\rfloor$. Son distintas y la menor alcanza $\lfloor U/3\rfloor$.
- Si $U>2n/3$, usamos el menor entero par $a$ con $U/a\le n/3$. Es acotado y $U/a$ es de orden $n$. Tomamos $a$ longitudes distintas de suma $U$ a distancia a lo sumo $a+1$ de la media. Se consiguen tomando $a$ enteros consecutivos con suma máxima que no supere $U$, y aumentando en uno los últimos tantos como indique el defecto. Emparejadas de dos en dos, la suma de las menores es $U/2-O(1)\ge U/3$ desde cierto índice.

En cada caso las unidades necesarias para una pareja coexisten durante la menor de las dos longitudes. La capacidad fila por fila emparejando unidades contiguas alcanza la suma de esas cotas. Todas las longitudes libres son a lo sumo $n/3+O(1)$. Así $G$ empieza en cero durante al menos la primera mitad de las filas. Si se retiró la cadena de perfil $(1,1)$, $V\ge1$ y haremos una de las fusiones al final de la fila $n-1$, emparejando desde la derecha.

Los saltos de $Q$ y $G$ pueden coincidir. Están en lados opuestos y BR admite un descenso de $k$.

### 4.2. Reparto de los instantes de borde

Elegimos los $h_j$ a distancia $O(1)$ de $nv_j$ de forma que ningún salto de $Q,G$ caiga en los $2b$ pasos de cada intervalo de borde. Se puede porque el número de instantes prohibidos es acotado. Repartimos los $2b$ pasos de cada intervalo alternativamente entre un bloque izquierdo y uno derecho. Cada bloque tendrá esos saltos prescritos para su suma de fila. Los pasos restantes se elegirán lejos de las coincidencias.

Usaremos una cantidad constante $M$ de centros grandes en cada bloque. Por compacidad, pasando a una subsucesión, podemos tomarlos con
$$
 t_i/n\to\tau,\qquad (t_i+s_i)/n\to x
$$
uniformemente entre los dos bloques. Se puede fijar el límite antes que $M$. Por ejemplo, particionamos el cuadrado en celdas de lado de orden $n^{-1/4}$. La más poblada tiene cardinal creciente y podemos tomar una subsucesión convergente de sus centros geométricos. Tenemos $0<\tau<x<1$ por (1) de BR. Elegimos $\tau<\omega<x$ y fijamos $d_*=\lfloor n(1-\omega)\rfloor$.

En cada bloque de $M$ centros queremos dos listas de longitudes distintas. En la primera, los instantes serán $\le d_*$ y las cargas de columna a mayorizar serán los $t_i+s_i$. En la segunda los instantes serán $>d_*$ y las cargas serán los $t_i$. La longitud de cada lista será $M$ y su suma será la de sus cargas. Los instantes prescritos del bloque se asignan a las listas según $d_*$. En las demás elecciones evitamos todos los saltos de $Q,G$, los prescritos de ambos lados y los nuevos que ya se hayan usado.

### 4.3. Completar una lista con suma y mayoración

Damos los detalles válidos para las cuatro listas. Sea $u=x$ o $\tau$ según la lista. Su intervalo abierto de longitudes normalizadas es $(\omega,1)$ o $(0,\omega)$ respectivamente para los instantes nuevos. Tomemos $\beta>0$ con $[u-4\beta,u+4\beta]$ contenido en ese intervalo para los dos casos. Hay a lo sumo $2bm$ instantes prescritos por lista.

Fijamos $M$ suficientemente grande en función de $b,m,\beta$. Sea $D$ el número de longitudes nuevas en la lista. La media $\bar u$ de las nuevas longitudes que necesitamos, dividida por $n$, difiere de $u$ en menos de $\beta/4$ desde cierto índice. En efecto, se retiran a lo sumo $2bm$ valores en $[0,1]$ de una suma de $M$ valores medios convergentes a $u$. Tomamos $D\ge 10$.

Elegimos $D-2$ enteros distintos a distancia $O(1)$ de $n\bar u$, evitando todos los prohibidos. Es posible porque su cantidad es acotada. Para los dos últimos queda una suma $2n\bar u+O(1)$. Elegimos el penúltimo en
$$
 [n(\bar u-2\beta),\,n(\bar u-\beta)] .
$$
Los prohibidos para ese entero y para el complementario quitan solo $O(1)$ opciones. El último se obtiene por la suma y ambos están dentro del intervalo pedido. Todas las nuevas longitudes quedan a distancia proporcional a $n$ de cero y de $n$.

Se cumple la mayoración. La menor longitud de la lista completa es menor que cada carga y la mayor es mayor que cada carga, en ambos casos con margen de al menos $\beta n/2$ desde cierto índice. Si ordenamos las longitudes de mayor a menor y les restamos la media común, las sumas parciales son cóncavas. En los índices uno y $M-1$ son al menos $\beta n/2$. Lo son por tanto en todos los índices intermedios. En las cargas ordenadas las sumas centradas son $o(n)$ uniformemente porque $M$ es fijo. Las sumas finales son iguales por construcción.

## 5. La tabla con los bloques

Denotamos por $L_r,D_r$ las sumas de los indicadores de salto del bloque izquierdo y del derecho respectivamente. La tabla tendrá en orden el tramo binario, el bloque izquierdo, los $p=p_0-2M$ centros grandes restantes, el bloque derecho y las unidades libres. En la parte central pedimos
$$
 A_r=Q_r+L_r,\qquad k_r=r-Q_r-L_r-D_r-G_r .
$$
Los incrementos de $A$ son cero o uno por disjunción de los saltos de $Q,L$. Los de $A+k=r-D-G$ también lo son. En los intervalos de borde $k$ es constante y $A$ gana exactamente $b/2$ en cada mitad. El entero $b$ de BR es par.

Se tiene $k_r\ge0$. En efecto, los cuatro tramos externos cuestan $O(1)$ unidades por fila. Hasta cualquier índice fijo solo puede haber saltos de $Q$ desde cierto tamaño, pues todos los del resto tienen instantes de orden $n$. Además $k_r\le2p$ pues $np_0\lambda_0=\binom n2-O(n)$ y $\lim\lambda_0<1$ implican $2p>n$ desde cierto índice. Las listas elegidas descuentan exactamente sus costes. Por tanto $\sum k_r$ es el coste de las columnas centrales y $k_r/p=2\lambda r/n+o(1)$ uniformemente para la media $\lambda$ de BR, ya que $k_r=r+O(1)$ y $np\lambda=\binom n2-O(n)$. El lema BR da toda la parte central.

Falta justificar (P) dentro de los bloques laterales, incluido el derecho donde el prefijo de entrada ya puede ser grande. Para uno cualquiera llamamos $Z_r$ al prefijo de entrada, $J_r$ a la suma de indicadores de la primera lista y $J'_r$ a la de la segunda. Se cumple que cada una de
$$
 Z,\qquad Z+J,\qquad Z+J+J'
$$
tiene incrementos cero o uno. Para el izquierdo esto resulta de $Z=Q$ y la elección de los instantes. Para el derecho vale $Z=r-D-G$, con $D=J+J'$ y saltos disjuntos de $G$.

Por COLUMNAS_RAYOS, §3, la mayoración de la primera lista permite una tabla binaria de cargas $t_i+s_i$ que va de $Z$ a $Z+J$. La segunda permite una de cargas $t_i$ que va de $Z+J$ a $Z+J+J'$. Usamos el mismo orden de centros en ambas. La segunda es nula hasta la fila $d_*$ inclusive. La primera es toda de unos desde esa fila, porque ya se alcanzaron sus $M$ saltos. Al sumar las dos entradas de cada centro salen exactamente los $t_i$ doses y los $s_i$ unos. Hasta $d_*$ los prefijos son los de la primera tabla. Desde $d_*$ difieren de los de la segunda en una constante para cada prefijo, pues la primera ya es toda de unos. Por eso (P) sigue valiendo.

Las unidades finales se ponen una por salto en $G$. Los prefijos van de $r-G_r$ a $r$ y conservan (P). Hacemos las $V$ fusiones de §4.1 y, si corresponde, reinsertamos la cadena de perfil $(1,1)$ por [PARED_LATERAL](PARED_LATERAL.md). Esto contradice la última sucesión posible de fallos y prueba el teorema. $\square$

**Obstrucción del intento previo.** Exigir $Cn$ unidades libres puede fallar aunque casi todos los perfiles sean distintos. Retirar primero una cadena suficientemente larga no se deduce del palomar cuando los valores de $t$ ocupan un intervalo de orden $n$. Los dos bloques evitan esa exigencia. Permanece la hipótesis de una cota inferior positiva para $t/n$ en los centros grandes.

[Revisión independiente](REVISION_TERNAS_PROPORCIONALES.md).
