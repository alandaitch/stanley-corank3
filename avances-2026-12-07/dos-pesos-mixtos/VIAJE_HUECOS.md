# Dos huecos para las columnas de pares y ternas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres. Los puntos de una recta completa $T$ tienen pesos enteros positivos arbitrarios. Los $n$ exteriores de $Q=N\setminus T$ tienen un peso entero positivo común $w$. Cada recta distinta de $T$ contiene a lo sumo tres exteriores. Este límite incluye las rectas enteramente en $Q$.

Para $p\in T$, las rectas por $p$ distintas de $T$ reparten $Q$ en rayos. Sea $t_p$ la cantidad de ternas y $s_p$ la cantidad total de rayos de dos o tres puntos. Ponemos
$$
 L=\max_{p\in T}s_p.
$$

**Teorema.** Si $n\ge8L(L+2)+1$, el vector $h$ del dual de la expansión es una O-sucesión pura. La prueba es a mano. No se presupone que los perfiles se repartan en dos cadenas. No se acota la cantidad de centros con ternas.

Usaremos la tabla de [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md). Después de retirar las cadenas de §2, obtenemos la condición (P) en todos los prefijos. Para ello reagrupamos las entradas libres de base cero.

## 2. Reservar los centros de los bordes

Si los perfiles $(t_p,s_p)$ caben en dos cadenas, vale [RECTA_PERFILES](RECTA_PERFILES.md). De lo contrario hay tres perfiles incomparables dos a dos. En efecto, ordenamos por primera coordenada y en empate por segunda. Si no hay una subsucesión estrictamente decreciente de longitud tres en las segundas coordenadas, basta separar según la longitud de la mayor de esas subsucesiones que termina en cada lugar. En una terna incomparable la última segunda coordenada vale al menos dos y la primera al menos cuatro. Por tanto suponemos $L\ge4$.

Cada centro de perfil $(t,s)$ aporta $t$ doses y $s$ unos en su columna. Su coste $2t+s$ es la cantidad de pares exteriores sobre sus rayos. Repartimos el coste total $\binom n2$ entre $L+2$ clases. Una reúne todas las rectas enteramente en $Q$. Las otras reúnen los centros de un mismo valor de $t$. Elegimos una clase de mayor coste.

Quitamos temporalmente los centros siguientes.

- Si ganan las rectas enteramente en $Q$, quitamos todos los centros con $s\le1$ en una cadena.
- Si gana un valor $t\ge1$, quitamos todos los centros de ese valor y todos los de $s\le1$. Forman una cadena.
- Si gana $t=0$, quitamos todos los centros de $t=0$. Si el mayor $s$ entre ellos es a lo sumo uno, les agregamos en la misma cadena los de perfil $(1,1)$. En otro caso quitamos los de perfil $(1,1)$ en una segunda cadena.

En todos los casos quedan al menos dos centros. En el caso de dos cadenas quitadas, $(1,1)$ es comparable con todos los perfiles de primera coordenada positiva. Por tanto la terna incomparable pierde a lo sumo uno de sus miembros. En los demás casos basta que se haya quitado una sola cadena. Todos los centros que quedan tienen $s\ge2$.

Los rayos no unitarios de los centros retirados pasan a ser rectas enteramente en $Q$ dentro del núcleo. Se suman a las que ya había. Sean $U$ y $V$ las cantidades libres de unos y doses que aportan en total. Cada par da un uno. Cada terna da un uno y un dos. Por tanto
$$
 U\ge V,\qquad F=U+2V\ge \frac{\binom n2}{L+2}\ge4nL. \tag{1}
$$

## 3. Condiciones de reinserción

Las filas de la tabla del núcleo se numeran $i=1,\ldots,n$, desde el primer piso. La fila $i$ debe tener suma numérica $n-i$. Los centros conservados tienen su peso como base de columna. La longitud real de cada parte se obtiene sumando a la base su entrada multiplicada por $w$. Se omiten las partes nulas.

Por [PARED_LATERAL, §2](PARED_LATERAL.md), para reinsertar la primera cadena basta controlar la primera parte de cada piso. Ordenamos los perfiles de la cadena en sentido creciente. Para el mayor $(t,s)$ usamos la composición de $t$ treses, $s-t$ doses y los unos restantes. Para los anteriores refinamos hacia atrás como en RECTA_PERFILES. Al comienzo de cada bloque de longitud $u$ en la composición mayor, digamos después de $c$ posiciones, la primera parte del piso $i=c+1$ debe medir al menos $(u-1)w$.

Pediremos una primera columna de base cero según la regla siguiente.

- Para $t>0$, ponemos doses en las primeras $g=3t-2$ filas. Completamos con unos hasta la fila $l=3t+2(s-t)-1$. En particular $l=g+1$ si $s=t$.
- Para $t=0$ y $s>0$, basta poner unos en las primeras $l=2s-1$ filas.
- Sin restricción, sea por cadena vacía o por $s=0$, usamos un uno en la primera fila y $l=1$.

Las demás entradas son cero. En el caso de dos cadenas no vacías, la segunda solo tiene perfiles $(1,1)$. Hay al menos un dos libre. En este caso aumentamos $l$ a $\max(l,5)$ en la primera columna, que solo lleva unos. Pedimos además una última columna de base cero con doses en las primeras $h$ filas y un uno en la fila $h+1$, donde
$$
 h=\begin{cases}
 V&\text{si }V=2\text{ o }3,\\
 1&\text{en otro caso}.
 \end{cases}
$$
Esta última columna permite reinsertar la segunda cadena por la dirección opuesta.

Justificamos la aplicación simultánea. Sea $D$ la masa de los centros conservados. Llamemos $x$ al eje de reinserción de la primera cadena, $y$ al de la segunda y $z$ al de los pisos. Si la masa de la primera cadena es $D_1$, su reinserción traslada el núcleo por $D_1$ en $x$ y añade piezas con $0\le x<D_1$. Para bajar desde la cara $y=0$ a la contracción del primer centro que se repone de la segunda cadena, la altura admisible en $x$ crece en $D_1$ en cada bloque. En efecto, la clase final de la recta pasa de $D$ a $D+D_1$. La pared recibe tanto el núcleo trasladado como las piezas añadidas. Éstas se mantienen en $0\le z<nw$ porque sus contracciones terminan con la clase de la recta. Las demás reinserciones son las de PARED_LATERAL.

## 4. Estados

En una frontera de columnas guardamos un estado $S\subseteq[1,n-1]$ de longitudes. La suma numérica acumulada en la fila $i$ es
$$
 h_i(S)=\#\{a\in S:a\ge i\}.
$$
Así $h_i(S)-h_{i+1}(S)$ es cero o uno. La suma de todas las filas es $\sum_{a\in S}a$. El estado inicial es vacío. El final contiene todas las longitudes.

En un paso de $S$ a $S'$ la columna recibe $h_i(S')-h_i(S)$ en la fila $i$. En un paso admisible esas entradas son no negativas. Las diferencias entre las filas $i$ e $i+1$ en todo prefijo son cero o uno. Se cumple así (P). La [cuenta de la serie por el multiconjunto global](COLUMNAS_RAYOS.md#2-por-qué-sirve-una-tabla) no usa el reparto entre columnas de base cero. Basta respetar $U,V$ y las columnas de base positiva. Las ventanas dan el ideal puro del núcleo.

## 5. Hacer viajar dos huecos

Sea $N_0=n-1$. Si reservamos la última columna de §3, tomamos $E=\{h,h+1\}$. En otro caso $E=\varnothing$. Una franja pasa de $[1,k]\setminus E$ a $[1,k+2]\setminus E$ con $k+2\le N_0$. Su coste es $2k+3$.

Mientras recorremos la franja faltan dos longitudes $a<b$ en el estado de llegada. Las llamamos huecos. Al inicio son $a=k+1,b=k+2$. Sea $(t,s)$ el perfil del próximo centro. Ponemos
$$
 d=a-t,\qquad c=d-\big(s-(b-a)\big).
$$
Si $s>b-a$ y $c\ge5$, sustituimos los huecos $a,b$ por $c,d$. Se cumple $5\le c<d\le a<b$. Si $d=a$ ese hueco simplemente permanece. En las filas $i$ de la columna del centro se obtienen

- un uno en $c<i\le d$ y en $a<i\le b$,
- un dos en $d<i\le a$,
- cero en las restantes.

Son exactamente sus $s$ unos y sus $t$ doses. En particular también se admiten los centros sin ternas. El coste restante de la franja pasa de $a+b$ a $c+d=a+b-(2t+s)$.

Ordenemos los centros conservados por $s$ no decreciente. Al inicio la distancia entre huecos es uno y $s\ge2$. Después de cada paso queda una distancia positiva $s-(b-a)\le s-1$. Por tanto la condición $s>b-a$ siempre se cumple para el centro siguiente.

En cada franja aceptamos el centro siguiente mientras deje coste restante al menos $L+9$. Como la nueva distancia es a lo sumo $L-1$, se tiene $2c\ge L+9-(L-1)=10$. Esto garantiza también la otra condición. En caso de rechazo dejamos ese centro para la siguiente franja.

Al terminar una franja quedan huecos $a<b$ de distancia a lo sumo $L-1$, aun si no se aceptó ningún centro. Con $5\le a<b$ podemos pagar cualquier cantidad $q$ de doses con $0\le q\le a$ y $q\notin E$. Gastamos además $a+b-2q$ unos. Usamos dos columnas libres.

- La primera tiene unos en $q<i\le a$. Mueve el hueco $a$ a $q$. Para $q=0$ borra el hueco. Para $q=a$ se omite la columna.
- La segunda tiene doses en $i\le q$ y unos en $q<i\le b$. Llena todos los huecos de la franja.

Cada columna da las diferencias de los estados indicados. Por tanto se cumple (P) incluso en el corte entre las dos.

## 6. Ajustar los totales

Elegimos $K$ entre $3L-1$ y $3L$ con la paridad de $N_0$. Tomamos
$$
 D_0=\binom{K+1}2\le5L^2 .
$$
La primera columna prescrita en §3 deja el estado $\{g,l\}$ si empieza con doses, o $\{l\}$ si solo tiene unos. Todas esas longitudes son a lo sumo $K$. No pertenecen a $E$, pues en el caso de dos cadenas $l\ge5$, los dos elementos de $E$ son a lo sumo cuatro y la primera columna solo tiene unos. Completamos a $[1,K]\setminus E$ con unos de base cero. Para cada longitud faltante $j$ hacemos una columna de unos en las primeras $j$ filas. El coste de todo este comienzo más la última columna reservada es $D_0$.

Hay bastantes unos para esas piezas. Por (1) se cumple $U\ge F/3\ge D_0$. Si se reservan $h$ doses para la última columna, tenemos $h\le V$ por construcción. Si la primera columna pide un solo dos por un centro retirado de perfil $(1,1)$, su terna lo aporta. Cuando la primera columna requiere $g=3t-2$ doses por una clase ganadora de $t\ge1$, esa clase tiene al menos tres centros. En efecto, su coste es al menos $4nL$ y cada centro aporta a lo sumo $3L$. Así hay al menos $3t$ doses libres. No se pide a la vez una última columna con doses en este caso.

Ahora aplicamos §5 en las $(N_0-K)/2$ franjas, comenzando en $k=K$.

**Entran todos los centros.** De lo contrario, al final de cada franja quedó pendiente un centro de coste a lo sumo $3L$. Luego el coste reservado al relleno de cada franja es menor que $4L+9$. La suma de los costes de relleno y $D_0$ sería menor que
$$
 5L^2+(4L+9)n/2<4nL,
$$
pues $L\ge4$ y $n>8L^2$. Pero habrían sobrado todos los $F$ de coste libre y además el coste de los centros pendientes. Esto contradice (1).

**Entran todos los doses.** Sumamos sobre los dos huecos $a<b$ al final de cada franja antes de llenarla. Tenemos $\sum(a+b)=F-D_0$. La capacidad para doses cumple
$$
 \sum a=\frac{F-D_0-\sum(b-a)}2
 \ \ge\ \frac{F-5L^2-(L-1)n/2}2
 \ \ge\ F/3.
$$
La última desigualdad se sigue de $5L^2\le 5nL/8$ y $F\ge4nL$. Si $E$ es vacío, cada franja admite todos los enteros desde cero hasta su capacidad. Alcanza porque $V\le F/3$.

Si reservamos la última columna y $V\le3$, todos los doses van allí. Si reservamos esa columna y $V\ge4$, tenemos $E=\{1,2\}$. Cada franja admite cero y todos los enteros entre tres y $a$. Como $a\ge5$, al sumar esos conjuntos obtenemos cero y todos los enteros entre tres y $\sum a$. En efecto, al combinar dos intervalos con extremos superiores $a_1,a_2\ge5$, el intervalo que empieza en seis por la suma sigue sin huecos al que va de tres a $\max(a_1,a_2)$. Basta iterar. Podemos cubrir $V-1\ge3$. En todos los casos, los unos restantes coinciden por la suma de costes.

Al final agregamos la última columna si estaba reservada. Cubre precisamente las longitudes de $E$. Se alcanza el estado completo. Por §§3 y 4 tenemos el ideal del núcleo y las reinserciones. $\square$

## 7. Límites

El argumento usa $s\ge2$ de manera esencial. Con $s=1$ el primer paso de una franja ya daría distancia cero entre los huecos. Por eso se quitaron los perfiles pequeños.

El primer intento reemplazaba cada tramo libre por columnas binarias. Para dos huecos $a<b$ esto gasta exactamente $a+b$ unos y no coloca ningún dos. Si las rectas libres son ternas, solo un tercio del coste libre está disponible como unos. El paso por el hueco intermedio $q$ resuelve esa restricción. En presencia de una última columna reservada no podemos usar $q\in E$ porque no habría ficha en esa posición. Este problema motiva la elección de $h$ en §3.

Si $L$ es grande en relación con $n$, la cota inferior de (1) puede no pagar los rellenos. Y si una recta libre tiene cuatro exteriores, se necesita al menos una entrada de valor tres. Solo dos huecos móviles no permiten obtenerla por el paso de §5. El argumento no resuelve esos dos casos en general.

[Revisión independiente](REVISION_VIAJE_HUECOS.md).
