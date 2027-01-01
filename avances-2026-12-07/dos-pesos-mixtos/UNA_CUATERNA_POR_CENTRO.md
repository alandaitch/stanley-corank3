# Centros con una cuaterna y pares en la pila exterior

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $H\ge3$ fijo. En un matroide simple de rango tres tenemos una recta completa $T$ de centros de pesos enteros positivos arbitrarios. Los $n$ exteriores tienen un peso común entero positivo $w$. Las rectas que evitan a $T$ tienen a lo sumo $H+1$ puntos. En cada centro admitimos cualquiera de los dos tipos siguientes de rayos.

- **Ordinario.** Todos los rayos tienen a lo sumo tres exteriores.
- **Especial.** Hay exactamente un rayo de cuatro exteriores. Todos los demás son de uno o dos.

**Teorema.** Existe $n_0(H)$ tal que, para $n\ge n_0(H)$, el vector $h$ del dual de la expansión es una O-sucesión pura. No hay cota sobre la cantidad de centros de cada tipo.

La prueba es a mano. Usa la construcción de [RECTAS_LIBRES_ACOTADAS](RECTAS_LIBRES_ACOTADAS.md), abreviada LA. Citamos también [CUATERNAS_LIBRES_ASINTOTICO](CUATERNAS_LIBRES_ASINTOTICO.md), abreviada CL, [RECTA_TRES_ASINTOTICO](RECTA_TRES_ASINTOTICO.md), abreviada RT, y [MEZCLA_HUECOS_BANDAS](MEZCLA_HUECOS_BANDAS.md), abreviada MH. Describimos los cambios en las cuatro ramas de LA. No basta aplicar el teorema de LA a un borrado. Hay que controlar las paredes de las cadenas de reinserción.

En los ordinarios usamos $(t,s)$ como en RT. Los activos son los ordinarios con $t\ge1,s\ge2$. Los binarios son los ordinarios de $t=0$. En un especial usamos $s$ para **uno más** que la cantidad de pares. Se tiene $2s+2\le n$. La columna recibe $s$ unos, un dos y un tres. Su coste es $s+5$. Los saltos en orden no decreciente de entradas tienen longitudes $1,2,s+2$.

## 2. Paredes y reservas

Usamos filas $r=0,\ldots,n-1$ en orden creciente. Una longitud $l$ significa un salto en el instante $n-l$. Trabajamos en unidades de $w$ para las entradas. La ventana se mide en el peso original.

### 2.1. Cadena de especiales

Los especiales forman una cadena por $s$ creciente. Para la composición mayor ponemos el cuatro primero, después los pares y luego los unos. Los demás se obtienen por refinamiento. Los ordinarios de perfil $(1,1)$ pueden ponerse al principio de esa cadena porque el cuatro se refina a tres y uno. También pueden ponerse al principio los binarios con $s$ a lo sumo el menor $s$ de los especiales más uno, si no incluimos a los de $(1,1)$. En efecto el cuatro da dos pares. Para usar esto último cuando hay varios especiales importa el **menor** y no solo el mayor.

Por [PARED_LATERAL, §2](PARED_LATERAL.md), para el especial máximo de parámetro $s$ basta disponer en un extremo de una parte de al menos $3w$ en $r=n-1$ y de al menos $w$ en las últimas
$$
 d=2s+1
$$
filas. En efecto el último comienzo de par está tras $2s$ lugares cuando hay pares. Para los binarios de máximo $s_B$ basta la parte de $w$ en las últimas $2s_B-1$ filas si $s_B>0$. Para una cadena de $(1,1)$ basta $2w$ en la última fila. Las dos paredes se pueden usar simultáneamente por [VIAJE_HUECOS, §3](VIAJE_HUECOS.md).

### 2.2. Tres longitudes para una pared

Supongamos que retiramos algún especial. Reservamos una cuaterna entera del fondo, de coste seis. Usaremos sus partes $1,2,3$ en el extremo correspondiente. Elegimos tres longitudes distintas grandes, con suma $W$. Usamos una unidad por salto y en cada fila las ordenamos contiguas. Fusionamos las dos primeras unidades desde el extremo en la penúltima fila y las tres en la última. Todas las longitudes son al menos tres. La primera fusión es ordinaria. La última conserva la ventana porque el único corte interior anterior de esas tres unidades estaba en dos. En ese extremo no hay desplazamiento exterior. El coste adicional $W-6$ se paga con unos. Obtenemos la pared si la longitud mayor es al menos $d$.

Si solo necesitamos la pared de $(1,1)$ podemos usar dos unidades finales fusionadas, con el coste de un dos libre. Para la pared binaria basta un salto de longitud suficiente.

### 2.3. Un especial conservado cuando escasean los unos

Conservamos como primer centro de la tabla un especial de parámetro máximo $s_1$ y peso $a$. Sea $s_2$ el mayor parámetro especial retirado si hay otro. La parte del conservado usa los tres saltos de longitudes $1,2,s_1+2$. Así alcanza $3w$ en la última fila. Si $a\ge w$ sirve para toda la pared. También basta cuando no hay otro especial o si $2s_2+1\le s_1+2$.

En el caso restante ponemos $D=2s_2+1$ y gastamos
$$
 D-(s_1+2)=2s_2-s_1-1\le s_2-1
$$
unos libres. Los aportan los pares del especial de parámetro $s_2$. En cada fila desde $n-D$ hasta $n-s_1-3$ inclusive ponemos una unidad antes de la parte del conservado. Al empezar la unidad se conserva la ventana. Al desaparecer, el conservado recibe su primer incremento. El antiguo corte en $w$ llega al nuevo de posición $a+w$ porque $a<w$. El extremo tras el conservado no cambia en esa transición. Así el estado entregado a la tabla tiene saltos de longitudes $1,2,D$.

En los casos sin gasto adicional escribimos $D=s_1+2$. En todos se puede retirar y reinsertar también la cadena de $(1,1)$ junto con los demás especiales.

## 3. Separación de los casos

Suponemos que hay una sucesión de fallos con $n\to\infty$. Si no hay especiales vale LA. Usamos subsucesiones. Denotamos por $F$ el coste de todos los pares exteriores menos el de los activos. Incluye los especiales, todos los binarios, los de perfil $(1,1)$ y las rectas libres. El coste binario es $B$.

Distinguimos primero el caso en que algún $c>0$ fijo y $u_n=o(n)$ cumplen
$$
 F+\sum_{\text{activos con }s\le u_n}(2t+s)\ge c n^2 . \tag{1}
$$
Al retirar un especial todos sus grupos no unitarios pasan al fondo de LA. En particular su cuaterna produce un uno, un dos y un tres libres. En las ramas con coste suficiente, cada vez que retiremos especiales reservaremos una cuaterna por §2.2 antes de hacer las franjas de LA. Cuando se crea una columna grande de base nula se usan solo las partes del fondo tras esa reserva.

## 4. Coste positivo y bloques grandes

Supongamos (1) y que hay columnas grandes o se pueden crear, en el sentido de LA, §3.1. Esto ocurre si $F$ es de orden $n^2$ o si los activos con $s\ge\zeta n$ cuestan una fracción positiva de $n^2$ para algún $\zeta>0$. En particular los binarios que se retiren y los pares de los especiales retirados pueden financiar columnas grandes artificiales. Precisamos los retiros. Podemos suponer que $F/n$ está acotado o tiende a infinito.

### 4.1. Si $F/n$ está acotado

Retiramos todos los especiales junto con los de $(1,1)$ a la izquierda. A la derecha retiraremos una cadena de activos de tamaño $s\le u_n$ con el mismo $t$, como en CL, §3. Podemos pedir de ella cualquier múltiplo fijo de $n$ en coste, porque esos activos cuestan una fracción positiva de $n^2$. Quedan muchos centros en el núcleo. Conservamos los binarios. Para las cuentas acumulamos sus $B$ unos en el fondo, pero los gastaremos en sus propias columnas.

Elegimos un entero fijo $L$ con $L>2B/n+2$ en toda la subsucesión. En la izquierda ponemos la pared de §2.2 con las longitudes $n-1,n-2,n-3$. Siguen las $L$ longitudes consecutivas inmediatamente menores. Las usamos para los binarios y completamos lo que falte de coste con columnas libres de carga uno. En efecto cada longitud supera $n/2$ y cada carga es a lo sumo $n/2$. Para las primeras $L$ sumas parciales hay mayoración y luego basta el total. El estado de entrada es disjunto. Aplica [COLUMNAS_RAYOS, §3](COLUMNAS_RAYOS.md). A la derecha se necesita la pared para los $t_*=o(n)$ grupos de tres del mayor activo retirado, como en MH.

### 4.2. Si $F/n$ tiende a infinito

Retiramos todos los especiales, los binarios y los de $(1,1)$, salvo la precaución siguiente. Si hay menos de dos activos conservamos hasta completar dos centros en el núcleo. En ese caso usamos **todos** los centros conservados, a lo sumo dos, como columnas individuales, una por lado. Las llamaremos reservadas. Sus costes son $O(n)$. No hay otras columnas de centro en ese caso y la masa de orden $n^2$ del fondo permite crear las grandes. Si hay al menos dos activos los conservamos a todos y no hay reservadas.

Una reservada se hace en orden de entradas no decreciente con sus propios saltos, a lo sumo tres y de longitudes a lo sumo $2n/3$ desde cierto índice. Precisaremos su inclusión en §4.3. Las demás cadenas se distribuyen como sigue.

- Si ambos máximos exigen soporte en las últimas $n-1$ filas, el máximo binario tiene $s_B=n/2$ y el máximo especial tiene $s=n/2-1$. Pasamos **solo** los especiales de ese máximo a la cadena de los binarios, después de todos los binarios. El cuatro se refina a dos pares y así se cumple la regla de §2.1. Esta cadena va a la izquierda. Los especiales menores y los de $(1,1)$ van a la derecha.
- Si no ocurre esa coincidencia, usamos dos cadenas, los especiales con $(1,1)$ y los binarios. Si faltan especiales le damos a $(1,1)$ su propia cadena. Ponemos a la izquierda una cadena que necesite el salto de longitud $n-1$, si la hay. La otra va a la derecha.

Si hay especiales retirados en ambos lados reservamos una cuaterna para cada lado. Cada una viene de un especial distinto. En el lado izquierdo usamos para la pared las tres longitudes $n-1,n-3,n-4$. En el derecho usamos $n-2,n-5,n-6$. El máximo de ese lado requiere a lo sumo $n-2$. Incluso en un lado sin pared, o con pared binaria, podemos usar las tres longitudes con unidades sueltas. Para una cadena de $(1,1)$ sin especiales reservamos una terna entera de uno de esos centros y aplicamos la fusión final de §2.2. Las reservas cuestan en conjunto $O(1)$ antes de completar con unos.

### 4.3. La tabla de MH

Separamos las reservas de cuaternas o ternas antes de la creación de las grandes. En §4.1 no hace falta crearlas y las cargas binarias que se anotaron como unos no se destinan a esa creación. En §4.2 la pérdida de hasta dos centros reservados cuesta $O(n)$, sin alterar las proporciones límite de §4. Siguen valiendo las cotas de LA, §3.1, disminuyendo la constante $c$ si hace falta. Se elige el corte fijo $\eta$ para los activos y se obtiene el parámetro $\beta\in(0,1)$ como en CL, §3.

Usamos LA, §3, con la misma constante $J=10(H+1)^2$. Escribimos $b,m$ para el radio y la cantidad de bordes de MH. Sea $L=0$ en §4.2. Elegimos la constante de reserva exterior $D_0$ de MH suficientemente grande para que cumpla sus condiciones y
$$
 D_0>10^5(J+bm+L+100).
$$
Podemos obtener el fondo inicial $U+2V\ge(D_0+10^8J)n$ por la cadena de §4.1 o directamente por $F/n\to\infty$ en §4.2. En efecto el fondo retiene una proporción positiva según LA, §3.1. Como en LA obtenemos el triángulo de $k+1$ filas, las franjas hasta $K$ con $K/n\to\beta$ y el coste exterior $D_0n\le R<(D_0+1)n$. Usamos la elección de $V_{\rm ext}$ de LA, §3.2. El fondo exterior tiene al menos
$$
 R-2V_{\rm ext}\ge (R-2Jn)/3-2
$$
unos. En §4.1 esto cubre en particular los $B$ que deberán gastarse en sus columnas. Para el triángulo se usa solo el fondo restante. La elección de los $t_*$ doses obligatorios de §4.1 tampoco cambia.

De izquierda a derecha ponemos la pared izquierda, el posible bloque binario de §4.1, el triángulo y las franjas. Las longitudes anteriores al triángulo superan $K$ desde cierto índice. Sus saltos ya se dieron cuando empieza a crecer el triángulo. Llegamos al estado de longitudes $[1,K]$ y las $3+L$ iniciales. En el extremo derecho, leído desde allí, ponemos la pared derecha de §4.2 si corresponde.

Si hay reservadas en §4.2 agregamos la derecha justo después de su pared leída desde ese lado. Para insertar la izquierda después de las franjas, primero quitamos de su estado los saltos que coinciden con los de esa reservada. Cada uno se sustituye por otro de longitud mayor, superior a $K$ y aún libre. Podemos escogerlos a distancia proporcional a $n$ de ambos extremos del intervalo $(\max(K,2n/3),n)$, evitando también las pocas reservas anteriores. Así aumentan los prefijos. Por COLUMNAS_RAYOS, §3, se paga con unos sueltos de coste total a lo sumo $3n$, igual a la diferencia de costes. Ahora se agrega la izquierda. La orientación de cada lado permite usar sus saltos propios por disjunción.

Ajustamos los bordes como en MH, §6. Elegimos las filas de borde a distancia $O(1)$ de sus filas límite redondeadas evitando los saltos de las reservadas y de las sustituciones. Ponemos el patrón izquierdo alternado en los pasos de borde, sustituyendo los saltos sobrantes por saltos anteriores, sin tocar los de las paredes. Para estas sustituciones hay una cantidad de orden $n$ de opciones porque los primeros bordes están a distancia de orden $n$ del inicio y $K/n\to\beta<1$. Se gastan a lo sumo $2bmn$ unos. A la derecha se prescriben los saltos complementarios.

Las paredes incluidas sus unidades adicionales, las longitudes binarias, las sustituciones y los dos lados de los bordes consumen del coste exterior $R$ a lo sumo
$$
 (L+9+4bm)n .
$$
En esta cuenta las partes de las ternas y cuaternas reservadas se pagaron de antemano. Para el resto de $R$ elegimos una cantidad acotada de longitudes derechas distintas entre $K$ y $n$, de suma exacta como en MH, §6. Evitamos las posiciones ocupadas por cualquiera de los lados, salvo las coincidencias que ya pueda haber entre reservadas y otros saltos anteriores. Se puede aumentar $D_0$ antes de la elección de la cadena para que $D_0(1-\beta)>100(L+10+4bm)$ y para respetar todas las cotas de MH. Los nuevos saltos van en un tramo de unidades a la derecha hacia dentro. En §4.1 este tramo es el extremo mismo. Por la cota sobre $D_0$ su capacidad de fusiones es al menos
$$
 \bigl(R-(L+10+4bm)n\bigr)/2\ \ge\ V_{\rm ext} .
$$
Las hacemos como en LA. En §4.1 dan la pared del activo mayor retirado por MH, §7.

Justificamos que se puede usar el lema de bandas de MH, §3. Llamamos $A_r,B_r$ a los valores de los estados de ambos lados y usamos $k_r=r-A_r-B_r$. El valor de $k_r$ es constante en cada intervalo de borde. Los incrementos de $A$ y de $A+k$ son los pedidos. Los costes son exactos y
$$
 k_r=\min(r,n-1-K)+O(1)
$$
uniformemente, pues solo se alteró una cantidad acotada de longitudes de $[1,K]$. Para la no negatividad, hasta la primera coincidencia de un salto izquierdo con uno derecho los incrementos de $k$ son no negativos. Las coincidencias solo pueden provenir de la reservada derecha, luego son posteriores a $n/4$. Desde allí la estimación uniforme da $k_r>0$ para $n$ grande. La curva y los márgenes de MH, §7, quedan intactos. Esto termina la tabla. El balance y las paredes opuestas concluyen esta rama.

## 5. Concentración sublineal

Resta en (1) la rama de LA, §4. Tenemos $F=o(n^2)$ y casi todo el coste se concentra en activos con $s=o(n)$ en el sentido de CL, §4. Retiramos a la izquierda la cadena elegida allí, incluidos todos los ordinarios de $s\le1$. Los binarios de $s\ge2$ permanecen. A la derecha retiramos todos los especiales en su cadena.

Reservamos una cuaterna para la pared derecha. Hacemos la pared de §2.2 con longitudes $n-1,n-2,n-3$. De los otros unos se gastan menos de $3n$ en ella. Por tanto hacemos el procedimiento de LA, §4, empezando las franjas en $K=n-4$. Si $F'$ es el coste después de las franjas y del pago de la pared, y $V'$ el número de doses libres de ese fondo, tenemos
$$
 F'\ge(10^6-2)Jn,\qquad 3V'\le F'+(J+3)n .
$$
En efecto la cadena elegida de coste al menos $10^6Jn$ no incluye especiales. Las subidas de las franjas usan a lo sumo tantos doses como los de las rectas libres de tamaño al menos cuatro no reservadas. Se conservan los doses pedidos para la primera columna a la izquierda. La capacidad $(F'-11001n)/2$ sigue alcanzando para $V'$.

El extremo de las longitudes que quedan para los recorridos sigue siendo $k=n-o(n)$. La prueba de LA, §4, y CL, §4, se aplica a esas longitudes. Se agregan las franjas y después la pared derecha, que completa los tres saltos faltantes. Esto da la ventana y ambas reinserciones.

## 6. Fondo pequeño con margen

Ya no hay subsucesión de (1). En particular $F=o(n^2)$. Obtenemos la cota de concentración de RT, §2, para los activos por la misma elección diagonal. Supongamos primero que hay margen en el sentido de (2) de RT.

A la derecha conservamos un especial según §2.3 y retiramos los demás junto con los de $(1,1)$. El estado entregado desde ese extremo tiene longitudes $1,2,D$. No necesitamos ninguna otra pared. Dejamos los binarios en el núcleo. Al otro lado aplicamos LA, §2.2, al fondo de las rectas libres y de los centros retirados después de descontar los unos de §2.3. Las multiplicidades siguen siendo no crecientes porque el gasto solo usó pares del segundo especial.

### Incorporar también los binarios en la izquierda

Las longitudes de LA, §2.2, son a lo sumo $n/3+o(n)$ por su construcción. Se pueden agregar los binarios de coste $B=o(n^2)$ con $o(n)$ saltos en total, todos posteriores a $n/5$ y solo una cantidad acotada de longitudes $o(n)$. Para $B=0$ no hay nada que hacer. En los otros casos usamos COLUMNAS_RAYOS, §3.

- Si $0<B<0.45n$ alargamos la mayor longitud en $B$, o tomamos la longitud $B$ si la lista estaba vacía. La diferencia de sumas de filas es uno en $B$ filas y cero en las demás. Es posible con cualquier lista de cargas de suma $B$.
- Si $0.45n\le B\le0.75n$ agregamos una sola longitud $B$.
- Si $0.75n<B<n$ elegimos una longitud entre $0.51n$ y $0.60n$ y otra por el resto, evitando las $o(n)$ prohibiciones directas y reflejadas. La primera supera cada carga y la segunda es positiva y menor que la primera.
- Si $B\ge n$ sirve la lista de RT, §3, con longitudes entre $n/2-o(n)$ y $3n/4+o(n)$.

En los tres últimos casos se añaden saltos disjuntos y hay mayoración. Se obtienen las cotas indicadas. Se pueden por tanto elegir los bordes y los bloques de RT, §4.2, evitando las listas de ambos lados. Las longitudes de orden $o(n)$ son una cantidad acotada incluso después de contar las tres de §2.3.

### Un instante excepcional

En [TRANSPORTE_INTERIOR, §2](TRANSPORTE_INTERIOR.md), abreviada TI, solo el instante $n-D$ puede caer en la región reservada $[\epsilon n/4,9\epsilon n/10]$. No hay coincidencias de ambos lados en esa región. Podemos admitir ese instante. En la prueba de TI tomamos $\gamma<\epsilon/20$ además de las demás condiciones. Elegimos el intervalo de transporte dentro de $[\epsilon n/4,\epsilon n/2]$ y el del ajuste de coste y cardinal dentro de $[2\epsilon n/3,9\epsilon n/10]$, evitando en ambos el instante excepcional. Cabrán porque las longitudes son a lo sumo $\kappa n$ y $\gamma n$, con $\kappa<\gamma/10$. La estimación (7) de TI solo usa las longitudes de los intervalos y que sus posiciones están entre uno y $n-1$. El resto de la prueba no cambia. En particular se escogen estas constantes antes del corte fijo $\eta$ de RT, §4.

Así se aplica la unión de TI. La pared de §2.3 y el balance terminan esta rama.

## 7. Fondo pequeño sin margen

Usamos RT, §§5 y 6, para los activos. Los costes se medirán con respecto al corte fijo $\eta$ allí elegido. Denotamos por $D_0=o(n^2)$ el coste de los pequeños. Los parámetros de las bandas ya están fijados cuando se piden cantidades constantes de centros grandes. Denotamos por $b,m$ el radio y el número de bordes.

### 7.1. Dos maneras de conseguir una reserva

Pasamos a una subsucesión según el coste total $C_s$ de los especiales.

- Si $C_s/n\to\infty$, retiramos todos los especiales a la derecha junto con los de $(1,1)$. Usamos la pared de §2.2 con longitudes $n-1,n-2,n-3$. No retiramos grandes y no hay exigencia de pared izquierda. Tomamos $K=E_*=0$ en la notación de RT.
- Si $C_s/n$ está acotado, conservamos todos los especiales con $s\ge n/10$. Son una cantidad acotada $l$. Retiramos los demás junto con los de $(1,1)$ a la derecha. Usamos para la pared las longitudes $n-3,n-4,n-5$. Alcanzan por $s<n/10$. Si solo hay que reinsertar perfiles $(1,1)$, reservamos una terna y fusionamos una pareja en la última fila. Si no hay cadena derecha dejamos unidades sueltas. A la izquierda retiramos los $K$ activos grandes de igual $t$ de RT, §5.2. Su coste $E_*$ cumple $E_*\ge Kn/5$. Elegiremos $K$ suficientemente grande al final. Esta cadena tendrá las reservas de los instantes uno y dos a la izquierda como en RT.

En ambas ramas conservamos todos los binarios. En la primera ponemos $l=0$. Si se retiran especiales reservamos una cuaterna de ellos para la pared.

### 7.2. Los especiales conservados

Desde la derecha, después de las tres longitudes de la pared, añadimos cada especial conservado por sus tres saltos de longitudes $1,2,s+2$. Tras cada uno movemos esos tres saltos a longitudes nuevas distintas entre $0.81n$ y $0.83n$. Todas aumentan pues $s+2\le n/2+1$. Se puede por COLUMNAS_RAYOS, §3, pagando con unos las diferencias de coste como en §4.3. Esto libera los tres lugares para el siguiente centro. No importa que distintas columnas hayan tenido los mismos tres saltos antes de moverlos.

Sea $C_e$ el coste consumido en la pared derecha y las columnas especiales, incluidos los movimientos posteriores. Se cumple
$$
 C_e\le (3+3l)n .
$$
En efecto quedan $3+3l$ saltos en el estado entregado. De ese coste solo se necesitan unos adicionales para las longitudes de pared y los movimientos. Las partes mayores de la pared estaban reservadas y las de los conservados se pagaron en sus columnas. Escribimos $C_l=3+3l$, usando una cota fija de $l$ si varía.

### 7.3. Evitar una tercera cadena

La construcción de RT, §6.1, podía pedir una cadena de pequeños a la derecha. Ya usamos esa pared. En su lugar damos unos al triángulo de esa sección. Precisamos la modificación.

Si $D_0/n\le C_2$ fijo, no hay tramo adicional. Si $D_0/n\to\infty$ y rige RT, §6.2, usamos su mismo tramo adicional sin cambios. En ambos casos ponemos $L_0=0$.

Si $D_0/n\to\infty$ y rige RT, §6.1, sean $H_0=\sqrt{D_0}$ y $T'\ge D_0/2$ el coste de los muy pequeños. Tomamos ahora el **menor** $k$ con
$$
 \binom{k+1}2\ge T'+10^7H_0,\qquad
 L_0=\binom{k+1}2-T' .
$$
Así $H_0/2\le k\le 2H_0$ desde cierto índice y $10^7H_0\le L_0<10^7H_0+k$. Usamos $L_0=o(n)$ unos del fondo exterior, sin doses. Por MH, §2, se puede hacer el triángulo con todos los muy pequeños, pues $L_0\ge10^6(k+1)$ y el tamaño máximo está acotado por $H_0/C_1$ con la constante de RT. El nuevo tramo adicional entrega las longitudes de uno a $k$. En particular $k\ge3D_0/n$ desde cierto índice.

En los casos con tramo adicional, sus instantes $J_*$ cumplen $|J_*|\ge3D_0/n$ y todas sus longitudes son menores que $n/20$ como en CL. El coste del transporte interior es el de los pequeños no usados en ese tramo. No se retiran pequeños.

### 7.4. Presupuesto

Colocamos las franjas de LA, §5, con longitudes en $[n/8,n/7]$. Sea $C$ su coste. Se excluyen de ellas las partes reservadas de la pared. El coste disponible para los usos ordinarios de RT, §7, además de los binarios, es
$$
 U=F+E_*-B-C_e-C-L_0 .
$$
Si $V$ cuenta los doses pendientes, entonces
$$
 3V\le U+(J+C_l+1)n,\qquad J=10(H+1)^2 .
$$
En efecto LA, §2.1, da un defecto de a lo sumo $Jn$ por las franjas. Fuera de ellas los únicos gastos que pueden aumentar el defecto son los unos adicionales de §7.2 y §7.3. Los binarios y los especiales conservados nunca se contaron en el fondo de partes sueltas. La pared usa su terna o cuaterna completa, si hay reserva.

Justificamos también la disponibilidad de unos y el tamaño de $U$. Antes de pagar franjas, movimientos y usos ordinarios, el fondo de unos y doses sin la terna o cuaterna reservada cuesta al menos $E_*$ en la segunda rama de §7.1. En la primera cuesta al menos $C_s/2-3$, pues cada especial retirado aporta $s$ unos y un dos a ese fondo antes de separar la cuaterna. El número de unos es al menos un tercio de ese coste. Las franjas usan en unos y doses a lo sumo $Jn$ de coste. Los otros gastos recién indicados cuestan a lo sumo $(C_l+1)n$. En la primera rama $U/n$ tiende a infinito. En la segunda tomamos $K$ tan grande que
$$
 K/5-J-C_l-1 >100(2bm+J+C_l+20)
$$
y también mayor que $2C_2+10$ si hay tal cota. Se cubren los unos pedidos y $U/n$ satisface ambas cotas inferiores. Las franjas no usan los doses de la cadena de $K$ grandes porque $P\le z_3$ en LA, §2.1, y esos grandes no aportan partes de tres.

### 7.5. Final

Aplicamos la elección de RT, §7, para este $U$. Cuando $K=0$ omitimos las dos reservas iniciales izquierdas. Así no coinciden con la pared derecha. Cuando $K>0$ los dos primeros instantes están libres de la pared derecha por §7.1. Los saltos de §7.2 quedan en longitudes mayores que las del bloque binario de coste $B+n$, y también mayores que las de $J_*$ y las franjas. Al elegir bordes evitamos todos estos saltos. Los instantes nuevos de §7.2 no pertenecen al intervalo reservado para TI, pues están entre $0.17n$ y $0.19n$ o en los cinco primeros pasos. No son coincidencias de ambos lados. Los adicionales de RT entre $n/5$ y $3n/10$ en longitud siguen disponibles. El coste $T_0$ de esos últimos satisface $T_0\ge9U/10$. Así $(T_0-n)/2\ge V$.

Desde la derecha ponemos la pared y los especiales de §§7.1 y 7.2, las unidades derechas de RT, las franjas y el tramo de $J_*$. En el caso triangular los saltos anteriores en ese orden tienen longitud al menos una constante positiva por $n$ y por tanto ya se dieron al comenzar el triángulo. En el otro caso vale la disjunción de los saltos. A la izquierda usamos el orden de RT, §7. Reservamos las fusiones obligatorias para la cadena de grandes en ese lado y completamos las demás en las unidades derechas. La justificación de RT, §3, solo usa que los prefijos a ambos lados de cada unidad tengan incrementos cero o uno, como ocurre aquí.

Por último el déficit de cardinal de TI es
$$
 n-1-2(W_1+W_2)=2(F+E_*+D_0)/n .
$$
Los estados exteriores tienen juntos al menos $2B/n+3U/n+2C/n+|J_*|$ instantes, sin contar los de coste $C_e$. Para las franjas se usa que todas sus longitudes son menores que $n/2$. La diferencia entre esta cota y el déficit es al menos
$$
 U/n+|J_*|-2(D_0+C_e+L_0)/n .
$$
Supera dos por la elección de $K$ o porque $U/n\to\infty$, usando $C_e/n\le C_l$, $L_0/n=o(1)$ y la disyuntiva sobre $D_0/n$. En la rama acotada se pide también $K/5-J-C_l-1>2C_2+2C_l+10$, lo que es posible por la misma elección.

Aplicamos TI con RT, §5.1, como en LA. Las paredes opuestas permiten las reinserciones. Todas las ramas conservan el multiconjunto global, la ventana y al menos dos centros del núcleo. Por el balance de COLUMNAS_RAYOS, §2, y el pegado, se descarta la sucesión de fallos. Queda probado el teorema. $\square$

## 8. Obstrucciones

Pedir un tres en la última fila por cada especial haría imposible la tabla si hay más de $(n-1)/3$ de ellos, como se detalla en CL, §6. Se necesita retirarlos en cadena o liberar los saltos entre columnas.

El primer intento con paredes opuestas pedía a ambos lados una unidad en la fila uno. Esa fila tiene suma uno. El traslado de los especiales de máximo completo en §4.2 y los movimientos de §7.2 evitan esa coincidencia.

El argumento sigue exigiendo un único rayo de cuatro y ningún rayo de tres en cada centro especial. No resuelve los perfiles arbitrarios de altura tres.

[Revisión independiente](REVISION_UNA_CUATERNA_POR_CENTRO.md).
