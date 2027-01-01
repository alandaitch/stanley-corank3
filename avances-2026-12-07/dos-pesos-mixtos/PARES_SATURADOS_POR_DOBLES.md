# Pares saturados por dobles junto a los demás tipos con margen

14 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres con rectas de hasta tres puntos. Hay $r$ clases de pesos enteros positivos $\beta_1\le\cdots\le\beta_r$. Se permiten empates. Los tamaños son $m_i$. Es el marco de [RESERVAS_POR_TRAMOS](RESERVAS_POR_TRAMOS.md).

**Definición.** Sean $i<A$ dos clases. El par $(A,i)$ está *saturado por dobles* si cada par formado por un punto de $A$ y un punto de $i$ está en una terna cuyo tercer punto es de $i$. Llamamos $\mathrm{Sat}(A)$ al conjunto de esas clases $i$.

En ese caso $m_i$ es par. Cada punto de $A$ induce un emparejamiento perfecto de la clase $i$. Hay $am_i/2$ ternas de tipo $Aii$. Ninguna otra terna contiene un punto de $A$ y un punto de $i$. Los emparejamientos de puntos distintos no comparten parejas. Por eso la suma de los tamaños de las clases $A$ con $i\in\mathrm{Sat}(A)$ es a lo sumo $m_i-1$. Es el caso límite de [RESERVAS_POR_TRAMOS, §6](RESERVAS_POR_TRAMOS.md).

**Ingreso y salida.** Sea $i\in\mathrm{Sat}(A)$. Su *ingreso* $e_A(i)$ es la menor clase $C$ tal que $i\in\mathrm{Sat}(C')$ para todo $C\le C'\le A$. Su *salida* es la menor clase $C'>A$ con $i\notin\mathrm{Sat}(C')$, o $r+1$ si no existe.

**Teorema.** Fijemos $r$ y $0<\delta<1$. Supongamos lo siguiente.

1. En cada par de clases $i\le j$ con $j\ge2$ que no está saturado por dobles, al menos una fracción $\delta$ de los pares de puntos no está en ternas. Para $i=j$ contamos los pares internos.
2. Para cada clase $A\ge3$ vale uno de estos casos, con $B=A-1$.
   - (a) $\mathrm{Sat}(B)\subseteq\mathrm{Sat}(A)$.
   - (b) $\mathrm{Sat}(B)\cap\mathrm{Sat}(A)=\varnothing$.
   - (c) $\mathrm{Sat}(A)\subseteq\mathrm{Sat}(B)$ y $e_B(i)\le e_B(i')$ para todo $i\in\mathrm{Sat}(A)$ y todo $i'\in\mathrm{Sat}(B)\setminus\mathrm{Sat}(A)$.

Si $\min m_i$ es suficientemente grande en función de $r,\delta$, el vector $h$ del dual de la expansión es una O-sucesión pura.

El caso (c) pide que salgan primero las clases que ingresaron último. La hipótesis 2 vale en estos casos.

- Hay un solo par saturado.
- Todos los pares saturados comparten la clase superior.
- Cada clase superior tiene a lo sumo una clase saturada.
- Una clase saturada con $A$ queda saturada con todas las clases posteriores.

Sin pares saturados se recupera el teorema de RESERVAS_POR_TRAMOS. La primera clase no necesita margen interno. La prueba es a mano. El §6 da un test finito. El §7 describe un control por programa.

## 2. Pilas de palabras

Fijamos un orden de inserción $p_1,\dots,p_\nu$ de los puntos. Sus pesos son $w_1,\dots,w_\nu$. Ponemos $D_k=w_1+\cdots+w_{k-1}$ y $n=D_{\nu+1}$.

Una **palabra** $W_k$ ordena las letras $p_1,\dots,p_{k-1}$. Algunas parejas de letras contiguas y disjuntas están fusionadas. Un **bloque** es una letra suelta o una pareja fusionada. Su masa es la suma de sus pesos. Los **cortes** son las sumas parciales de las masas de los bloques, con $0$ y $D_k$. Para $0\le z<D_k$ llamamos $P_k(z)$ al menor corte mayor que $z$. La **escalera** es
$$
 E_k=\{(z,y):\ 0\le z<D_k,\ 0\le y<D_k-P_k(z)\}.
$$
Definimos $G_0=\varnothing$ y
$$
 G_k=\{(x,y,z):\ 0\le x<w_k,\ (z,y)\in E_k\}\ \cup\ (G_{k-1}+w_ke_x).
$$

**Proposición 1.** Supongamos $E_{k-1}\subseteq E_k$ para todo $k\ge2$. Entonces cada $G_k$ es un ideal de orden y su proyección sobre $(z,y)$ es $E_k$. Si $G_k$ no es vacío, todos sus maximales tienen grado $D_{k+1}-3$.

*Prueba.* Por inducción la proyección de $G_{k-1}$ es $E_{k-1}\subseteq E_k$. Los divisores de un punto trasladado con $x<w_k$ caen entonces en la losa. Esto da el ideal y la proyección. Un maximal de $G_{k-1}$ trasladado sigue maximal y gana $w_k$ en grado. Un punto de la losa con $(z,y)\in E_{k-1}$ está debajo de un punto trasladado. Si $(z,y)\notin E_{k-1}$, subimos dentro de $E_k$ hasta una esquina $(P-1,\,D_k-P-1)$ con $P$ corte de $W_k$. La esquina no está en $E_{k-1}$. El punto de la losa con $x=w_k-1$ sobre esa esquina es maximal. Su grado es $w_k-1+D_k-2=D_{k+1}-3$. $\square$

**Lema 1 (criterio de zonas).** Sea $w=w_{k-1}$. Vale $E_{k-1}\subseteq E_k$ si y solo si, para cada bloque $[s,s+c)$ de $W_k$, ningún corte de $W_{k-1}$ cae en el intervalo abierto $(s,\,s+c-w)$.

*Prueba.* La inclusión equivale a $P_k(z)\le P_{k-1}(z)+w$ para todo $z<D_{k-1}$ con columna no vacía en $E_{k-1}$. Supongamos el criterio. Sea $z<D_{k-1}$ en el bloque $[s,s+c)$ de $W_k$. El corte $q=P_{k-1}(z)$ cumple $q>s$. Como no está en la zona, $q\ge s+c-w$. Luego $P_k(z)=s+c\le q+w$. Recíprocamente, sea $q$ un corte de $W_{k-1}$ en la zona de un bloque $[s,s+c)$. Como $s+c\le D_k$, resulta $q<D_{k-1}$. Tomamos $z=q-1\ge s$. Su columna en $E_{k-1}$ no es vacía y $P_{k-1}(z)=q$. Además $P_k(z)=s+c>q+w$. $\square$

El criterio no usa el tamaño de los bloques. Sirve también para rectas largas.

**Lema 2 (orden maestro).** Supongamos que toda letra de $W_k$ pesa a lo sumo $w=w_{k-1}$. Supongamos que $W_k$ conserva el orden relativo de las letras de $W_{k-1}$ e inserta $p_{k-1}$ en cualquier lugar. Entonces $E_{k-1}\subseteq E_k$, para fusiones arbitrarias en las dos palabras.

*Prueba.* Una letra suelta de peso $c\le w$ tiene zona vacía. Sea una pareja $(u,v)$ de $W_k$ con comienzo $s$ y pesos $c_u,c_v$. Su zona es $(s,\,s+c_u+c_v-w)$. Supongamos que $u,v$ son letras viejas. Eran contiguas en $W_{k-1}$. Si $p_{k-1}$ se insertó después, $u$ ocupaba $[s,s+c_u)$. Ese intervalo contiene la zona porque $c_v\le w$. Si se insertó antes, $v$ ocupaba $[s-w+c_u,\,s-w+c_u+c_v)$. Ese intervalo contiene la zona porque $c_u\le w$. Si $v=p_{k-1}$, la zona es $(s,s+c_u)$ y $u$ ocupaba ese lugar. Si $u=p_{k-1}$, la zona es $(s,s+c_v)$ y $v$ ocupaba ese lugar. En el interior de una letra vieja no hay cortes. $\square$

**Lema 3 (parejas alojadas).** Supongamos que toda letra de $W_k$ pesa a lo sumo $w=w_{k-1}$. Supongamos que cada pareja fusionada de $W_k$, de comienzo $s$ y masa $c$, cumple una de estas condiciones.

- Es liviana: $c\le w+1$.
- Tiene anfitrión: un bloque $[u,v)$ de $W_{k-1}$ con $u\le s$ y $s+c-w\le v$.

Entonces $E_{k-1}\subseteq E_k$. En particular, una pareja fusionada en $W_{k-1}$ con comienzo $u$ aloja a la misma pareja con comienzo en $[u,u+w]$. Una palabra sin fusiones siempre es admisible.

*Prueba.* La zona de cada bloque es vacía o cae en el interior de un bloque viejo. Se aplica el Lema 1. $\square$

**Serie.** Por el [Lema 1 de RESULTADO](../../RESULTADO.md), la serie de una escalera solo depende del multiconjunto de masas de sus bloques. Sea $N_0$ el matroide con los mismos puntos y pesos y sin ternas. Tomemos el orden de inserción de la construcción y todas las palabras sin fusiones. Sea $H_U$ la serie de esa pila. No depende del orden de las letras en cada palabra. Es la pila real de $N_0$ para ese orden de inserción. La pila de RESULTADO termina cuando los puntos restantes son colineales. Las palabras de menos de dos bloques tienen escalera vacía, de modo que $G$ coincide con el multicomplejo de RESULTADO. El orden de inserción es de pesos no decrecientes. La pila es entonces anidada, por el Lema 3. Por el [Teorema 1 de RESULTADO](../../RESULTADO.md), $H_U$ es la serie de $N_0$.

Fusionar dos letras de pesos $c,c'$ en la palabra de un punto de peso $\alpha$ resta
$$
 t^{\,n-\alpha-c-c'}\,[\alpha][c][c'],\qquad [a]=1+t+\cdots+t^{a-1}.
$$
En efecto, la escalera pierde un rectángulo $c\times c'$ cuya esquina menor tiene grado $D_k-c-c'$. La losa multiplica por $[\alpha]$ y los puntos posteriores trasladan. Las fusiones de una misma palabra restan rectángulos disjuntos.

Por otro lado, $T_N(1,x)(x-1)^3$ suma $(x-1)^{|S|}$ sobre los conjuntos generadores $S$. Cambiemos tres rectas de dos puntos por una terna de pesos $a,b,c$. Dejan de generar los subconjuntos de la terna que tocan sus tres puntos. Su suma es $(x^a-1)(x^b-1)(x^c-1)$. Luego cada terna resta $t^{\,n-a-b-c}[a][b][c]$ a la serie de $N_0$.

Por lo tanto la pila tiene la serie de $N$ si los tipos de sus fusiones coinciden, con multiplicidad, con los tipos de las ternas. El tipo es el multiconjunto de los tres pesos. No hace falta que cada fusión corresponda a una terna real.

## 3. Bloques y lados

Insertamos las clases en orden. Todas las letras de una palabra pesan entonces a lo sumo el peso del último punto insertado. Los Lemas 2 y 3 se aplican en cada paso.

**Primera clase.** Usamos la pila real en cualquier orden. La palabra de un punto fusiona las parejas alineadas con él. Todas las letras pesan $\beta_1$. Los cortes son múltiplos de $\beta_1$. La zona de una pareja es $(s,s+\beta_1)$ con $s$ múltiplo de $\beta_1$. El Lema 1 vale para cualquier orden de las letras.

**Bloques.** Sea $A\ge2$ de tamaño $a$ y peso $\alpha$. Para cada $i\in\mathrm{Sat}(A)$ fijamos un orden de las $m_i$ letras de $i$ y fusionamos las parejas consecutivas. Es el bloque de $i$. El orden se fija en el ingreso y no cambia hasta la salida. El bloque total $\mathfrak B(A)$ concatena los bloques de las clases de $\mathrm{Sat}(A)$. Desde el extremo, van por ingreso creciente. A igual ingreso, va primero la clase de salida más tardía. Ese desempate hace que (c) baste cuando los ingresos coinciden. A igual ingreso y salida se usa cualquier orden fijo. **Toda palabra de un punto de $A$ tiene $\mathfrak B(A)$ fusionado y contiguo en un extremo.** Las demás letras forman la parte libre. Con lado izquierdo la palabra es $[\mathfrak B(A)][\text{libre}]$. Con lado derecho es $[\text{libre}][\mathfrak B(A)]$. El *borde libre* es el extremo de la palabra opuesto a $\mathfrak B(A)$.

**Lado.** Sea $B=A-1$. Si $\mathrm{Sat}(A)=\varnothing$ o $\mathrm{Sat}(B)=\varnothing$, la clase $A$ usa el lado izquierdo. Supongamos que ninguno es vacío. En el caso (a), la clase $A$ conserva el lado de $B$. El bloque $\mathfrak B(B)$ queda en el extremo. Los bloques nuevos van entre $\mathfrak B(B)$ y la parte libre. En el caso (c), la clase $A$ conserva el lado. Por el orden de los bloques y la condición (c), los bloques que persisten son los más cercanos al extremo. Los bloques que se disuelven quedan junto a la parte libre. En el caso (b), la clase $A$ usa el lado opuesto al de $B$.

## 4. Los pisos de una clase

Partimos los $a$ puntos de $A$ así.
$$
 a=\iota+\sum_{j=1}^{K}(p_j+1)+1,\qquad \iota\ge1,\ p_j\ge1 .
$$
Hay un tramo inicial de $\iota$ puntos, $K$ tramos con un separador y $p_j$ pisos, y un punto final. Las reservas de RESERVAS_POR_TRAMOS se toman solo entre letras de la parte libre.

El **orden maestro** del tramo $j$ es una palabra abierta sobre las letras presentes en su primer piso. Tiene $\mathfrak B(A)$ en su extremo. En la parte libre pone contiguas las dos letras de cada pareja reservada. Las demás letras libres van en cualquier orden. La letra del separador está en la parte libre y puede integrar una reserva.

1. **Primer punto de $A$.** Su palabra conserva el orden de la palabra del punto final de $B$ e inserta la última letra de $B$. El lugar se indica abajo, en las corridas. Fusiona exactamente las parejas de $\mathfrak B(A)$. Vale por el Lema 2.
2. **Resto del tramo inicial.** Cada palabra conserva el orden anterior. Inserta la letra nueva en el borde libre. Fusiona solo $\mathfrak B(A)$. Vale por el Lema 2.
3. **Separador del tramo $j$.** La parte libre queda suelta. Su orden es el orden maestro del tramo sin la letra del separador. El bloque $\mathfrak B(A)$ sigue fusionado. Con lado izquierdo no se mueve. Con lado derecho se desplaza exactamente $\alpha$, porque la parte libre gana una letra de peso $\alpha$. Vale por el Lema 3.
4. **Pisos del tramo $j$.** El primer piso usa el orden maestro. Inserta así la letra del separador en su lugar. Cada piso siguiente inserta la letra nueva en el borde libre. Se fusionan $\mathfrak B(A)$ y las parejas reservadas activas. Vale por el Lema 2.
5. **Punto final de $A$.** La parte libre queda suelta y $\mathfrak B(A)$ fusionado. Vale por el Lema 3. El orden de la parte libre prepara la clase $C=A+1$, como sigue.

**Corridas.** Sea $\mathrm{New}=\mathrm{Sat}(C)\setminus\mathrm{Sat}(A)$. En la palabra del punto final de $A$, las letras de cada clase $i\in\mathrm{New}$ forman una corrida contigua. Las corridas siguen el orden de bloques del §3. Si $C$ conserva el lado y $\mathrm{Sat}(A)\ne\varnothing$, las corridas van pegadas a $\mathfrak B(A)$. En otro caso van en el extremo del lado de $C$. En el caso (c) no hay corridas. Si $A\in\mathrm{New}$, su corrida tiene $a-1$ letras.

En el paso 1 de la clase $C$, la última letra de $A$ se inserta en un extremo de la corrida de $A$, si $A\in\mathrm{New}$. Si no, se inserta en el extremo de la palabra opuesto al lado de $C$. Las parejas consecutivas de cada corrida completa forman el bloque nuevo. Las letras de $\mathrm{Sat}(A)\setminus\mathrm{Sat}(C)$ quedan sueltas. Así la palabra tiene la forma del §3 para $C$. En el caso (a) el bloque viejo sigue en el extremo. En el caso (b) el bloque nuevo ocupa el extremo opuesto y las letras disueltas pasan a la parte libre. En el caso (c) las letras disueltas quedan junto a la parte libre y pasan a ella.

Para $A=2$ la clase anterior es la primera. Su última palabra admite cualquier orden de sus bloques. Las letras de la clase 1 son la palabra entera. Si $1\in\mathrm{Sat}(2)$, el orden del bloque de la clase 1 es esa palabra seguida de la última letra. El primer punto de la clase 2 fusiona las parejas consecutivas.

Cada transición usa el Lema 2 o el Lema 3. Por la Proposición 1 el resultado es un ideal de orden puro.

## 5. Cuentas

Sea $A\ge2$. Contamos las ternas en que $A$ es la clase de mayor índice, como en RESERVAS_POR_TRAMOS, §2.

- Para $i\in\mathrm{Sat}(A)$ hay $am_i/2$ ternas $Aii$. Cada uno de los $a$ puntos de $A$ fusiona las $m_i/2$ parejas del bloque de $i$. Las cuentas coinciden. No hay ternas $AAi$ ni $Aih$ con $h\ne i$.
- Para los demás tipos se usan las reservas por tramos. Cada reserva se activa en algunos pisos de su tramo. Para cada tipo se elige la cantidad exacta de activaciones. Suman $F$, $P_i$ y $Z_{ih}$, con $i,h\notin\mathrm{Sat}(A)$.

Las ternas internas de la primera clase se pagan en su pila real. Por la identidad del §2, la pila completa tiene la serie de $N$. Las fusiones de un bloque repiten las mismas parejas en todos los pisos. Solo importa la cantidad por tipo.

## 6. Test finito y prueba del teorema

Sea $s_j$ la cantidad de letras de $A$ en el primer piso del tramo $j$. Cuenta la letra del separador. Vale $s_j=\iota+\sum_{l<j}(p_l+1)+1$. Ponemos $L=\sum_jp_j$ y $T=\sum_jp_js_j$. Las reservas son $f_j=\lceil Fs_j/T\rceil$, $q_{ji}=\lceil P_is_j/T\rceil$ y $z_{ih}=z_{hi}=\lceil Z_{ih}/L\rceil$. Los índices $i,h$ recorren las clases menores que $A$ fuera de $\mathrm{Sat}(A)$. El test es
$$
 2f_j+\sum_i q_{ji}\le s_j,\qquad q_{ji}+2z_{ii}+\sum_{h\ne i}z_{ih}\le m_i .
$$
**Si la hipótesis 2 vale y el test pasa en cada clase $A\ge2$ para alguna partición del §4, el vector $h$ es una O-sucesión pura.** No se pide margen. La partición con $K\ge1$ exige $a\ge4$. Si $F=P_i=Z_{ih}=0$, se toma $K=0$ sin reservas y basta $a\ge2$. La prueba es la de los §4 y §5. Las desigualdades permiten elegir reservas disjuntas en la parte libre.

Para el teorema tomamos $\iota=\lceil\sqrt a\rceil$ y $K$ fijo con $1/K<\delta/2$. Los tramos tienen tamaños lo más iguales posible. El par $(A,A)$ nunca está saturado. La hipótesis 1 le da
$$
 3F+\sum_iP_i\le(1-\delta)\binom a2 .
$$
La suma recorre las clases menores que $A$, con $P_i=0$ si $i\in\mathrm{Sat}(A)$. Para $i\notin\mathrm{Sat}(A)$, la hipótesis 1 da para el par $(A,i)$
$$
 U_i+2P_i\le(1-\delta)am_i,\qquad U_i=2Z_{ii}+\sum_{h\ne i}Z_{ih}.
$$
El punto final y el tramo inicial no cambian los límites $L/a\to1$ y $2T/a^2\to1-1/K$. El argumento de RESERVAS_POR_TRAMOS, §5 da el test para tamaños grandes. $\square$

## 7. Control

El [programa de control](control_pares_saturados.py) es de otra instancia. Arma matroides reales con pares saturados y ternas de los demás tipos. Construye las palabras del §4 y el ideal completo. Verifica la inclusión de escaleras por definición y por el Lema 1. Verifica el cierre por divisores y el grado de los maximales en cada paso. Compara la serie con la del matroide, calculada por la función de Möbius de sus planos. Compara los tipos de las fusiones con los de las ternas. Incluye variantes incorrectas que el verificador detecta. Los resultados figuran en el [registro](control_pares_saturados.log). El control comprueba ejemplos de hasta cinco clases. No reemplaza la prueba.

~~~text
python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre stanley-saturados -- python3 -B avances-2026-12-07/dos-pesos-mixtos/control_pares_saturados.py
~~~

## 8. Límite

La hipótesis 2 no es el borde exacto del método. Describe los patrones que caben en una sola fila de bloques.

- Una pareja fusionada de masa mayor que $w+1$ necesita anfitrión. Si su anfitrión es ella misma, su comienzo no retrocede y avanza a lo sumo $w$ por piso. En ese caso la masa a cada lado del bloque no disminuye.
- Los mismos lemas admiten bloques en los dos extremos a la vez. Los bloques derechos se desplazan el peso de la letra nueva. Cada extremo funciona como una fila con ingreso y salida por el lado de la parte libre. Esa variante no está escrita ni controlada.
- Supongamos que un bloque se disuelve entre el extremo y otro bloque que persiste. Si cada pareja que persiste es su propio anfitrión, la masa a su izquierda varía entre $0$ y $w$ por piso. Las letras disueltas quedan entonces del lado exterior. Sirven para parejas internas. Para parejas mixtas con letras de afuera hay que intercambiar masas casi iguales a través del bloque.
- Una pareja de peso $2\beta_i$ también se aloja en una letra suelta de peso al menos $2\beta_i-w$. Una letra así puede cruzar un bloque entero en una sola transición. Esta variante puede ampliar la hipótesis 2 cuando los pesos lo permiten. No está desarrollada.
- Falta probar que esos ajustes siempre son posibles. El caso dudoso ocurre cuando todas las letras libres deben quedar en parejas alineadas y ninguna letra suelta ajusta la masa.

Tampoco se tratan otros tipos de saturación. Un par saturado solo por ternas $AAi$ admite un orden maestro único. Cada letra nueva de $A$ se inserta junto a una letra fija de $i$. Las mezclas de $Aii$, $AAi$ y $Aih$ piden regiones de orden maestro con inserciones. No están verificadas. Siguen vigentes el margen de los demás pares y el tamaño grande de las clases.

Los intentos de quitar las cotas de multiplicidad con un criterio independiente de los pesos figuran en [CRITERIO_SIN_PESOS](CRITERIO_SIN_PESOS.md).

[Revisión independiente](REVISION_PARES_SATURADOS_POR_DOBLES.md).
