# Una segunda recta larga sin cota para la cantidad de centros

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide simple de rango tres. Los puntos de una recta $L$ tienen pesos enteros positivos arbitrarios. Los puntos exteriores a $L$ tienen peso entero positivo común $w$. Sean $K$ la cantidad de exteriores en una recta $M\ne L$ y $t$ la cantidad de exteriores fuera de $M$.

**Teorema.** Si $K\ge t^2+5t+2$, el vector $h$ del dual de la expansión es una O-sucesión pura.

No se limita la cantidad de puntos de $L$ ni el tamaño de los grupos en las demás rectas. Si hay puntos de peso común sobre $L$, se los cuenta simplemente como centros de peso $w$. Por tanto $K,t$ cuentan solo puntos fuera de $L$.

Usamos [RECTA_TRANSVERSAL](RECTA_TRANSVERSAL.md), abreviada RT. Allí las unidades cruzaban un centro por vez. Acá pueden cruzar varios en un mismo paso. Se usa además [PARED_LATERAL](PARED_LATERAL.md) para retirar los centros con grupos binarios.

## 2. Núcleo

Si $L$ y $M$ se cortan, conservamos su punto $v_0$. Para cualquier otro centro $v\in L$, sean $g$ los tamaños de los grupos de su partición de los $K+t$ exteriores. Llamamos $h_v$ al máximo de $g-1$ y $m_v$ a la suma de $g-1$. Cada grupo contiene a lo sumo un punto de $M$. Por ello
$$
 h_v\le m_v\le t,\qquad
 \sum_{v\ne v_0}\binom{h_v}2\le\binom t2 .
$$
Si no existe $v_0$, la suma abarca todos los centros. Para la segunda cuenta tomamos por centro un grupo máximo y elegimos $h_v$ puntos fuera de $M$ en él. Sus pares no se repiten.

Conservamos los centros de $h_v\ge2$. Si hace falta, conservamos algunos otros hasta tener dos en total. Los restantes se retiran. Cada uno tiene solo pares y grupos unitarios. Sus pares se vuelven rectas ordinarias de tamaño dos. Los grupos de los centros conservados no cambian. La restricción conserva el rango tres porque quedan dos puntos de $L$ y puntos exteriores.

Sean $v_1,\ldots,v_p$ los centros conservados distintos de $v_0$, numerados de derecha a izquierda en el tramo de RT, §2. Hay al menos uno. Si alguno cumple $h_v\le1$, elegimos uno de ellos para $v_1$. Así entre los de índice al menos dos hay a lo sumo uno con $h_v\le1$. Para $h\ge2$ vale $h\le2\binom h2$. En consecuencia
$$
 \sum_{i=2}^p h_{v_i}\le t(t-1)+1 .
 \tag{1}
$$

## 3. Cruce simultáneo

En la pila de RT ponemos primero la parte de $M$. Durante $K-1$ pisos si no hay $v_0$, o $K$ si lo hay, el tramo a su derecha tiene masa constante. Contiene las masas propias de $v_1,\ldots,v_p$ y $t$ unidades. Inicialmente las unidades están a la derecha de todos. Usamos las tandas de RT, §3, para las rectas ordinarias distintas de $M,L$. Duran a lo sumo $5t$ pisos. Dejan todas las unidades sueltas.

Para cada $i$ formamos la lista $j_i(d)$ de los $m_{v_i}$ valores positivos que necesita la torre, en orden no creciente. Cada grupo de tamaño $g$ aporta los valores desde $g-1$ hasta uno. Para todo índice fuera de la lista ponemos cero. En los índices positivos las bajadas son de cero o uno. Además
$$
 0\le j_i(d)\le t-d+1 \quad(1\le d\le t)
$$
porque todo valor positivo tiene detrás al menos $j_i(d)-1$ valores positivos menores del mismo grupo.

Tomamos $\delta_1=0$ y $\delta_i=\delta_{i-1}+h_{v_i}$ para $i\ge2$. En el paso $s\ge1$ del cruce escribimos $d_i=s-\delta_i$ y ponemos
$$
 A_i=\min(t,\max(0,d_i-1)),\qquad B_i=A_i+j_i(d_i).
$$
Antes del primer paso todos esos valores eran cero. El centro $v_i$ tiene masa propia más $wj_i(d_i)$. Las cantidades $A_i,B_i$ indican las unidades acumuladas desde la izquierda justo antes y justo después del centro, contando también las que se han unido a centros. El resto son unidades sueltas.

Se cumplen $0\le A_i\le B_i\le t$ por la cota anterior y
$$
 B_i\le A_{i-1}\quad(i\ge2).
$$
En efecto, para $d_i\le0$ se tiene $B_i=0$. Para $d_i\ge1$ se usa $A_{i-1}=\min(t,d_i-1+h_{v_i})$ y $j_i(d_i)\le h_{v_i}$. Así todas las separaciones son no negativas.

Cada $A_i$ sube en cero o uno. Cada $B_i$ es no decreciente. En su primer paso puede saltar en $h_{v_i}$, pero después de ese paso las bajadas de $j_i$ son a lo sumo uno y ocurren mientras $A_i$ sube.

**Ventana.** En cada hueco entre centros las posiciones de corte, en coordenadas locales, son una suma fija de pesos propios más $wu$ para todos los enteros de $B_i$ a $A_{i-1}$. Para los dos huecos extremos usamos $B_{p+1}=0$ y $A_0=t$. El origen local es un corte válido y el extremo final se omite. Para el corte nuevo de índice $u$ usamos el índice anterior
$$
 \min(u,A_{i-1}^{\rm anterior}).
$$
Está en el intervalo anterior porque $B_i$ no baja. Difiere de $u$ en cero o menos uno porque $A_{i-1}$ sube a lo sumo uno. Si el corte nuevo es propio, el testigo también. Dado que el origen del tramo bajó $w$, es exactamente la ventana de RT. Esto cubre incluso un hueco que desaparece y el salto inicial de una torre.

En $t+1+\delta_p$ pasos quedan todas las unidades sueltas a la izquierda. Hasta entonces cada centro recibió sus valores positivos exactamente una vez con sus multiplicidades. Los demás pisos aportan los ceros. Si $t\ge1$, la cuenta de RT, §3, da para las tandas el límite más preciso $t+4(t-1)=5t-4$. Por (1) las dos fases juntas usan a lo sumo
$$
 5t-4+t+1+t(t-1)+1=t^2+5t-2
$$
pisos. En particular caben en $K-1$. Para $t=0$ no hay tandas ni valores positivos. Basta un piso y $K\ge2$. Se conservan las unidades a la izquierda en los pisos sobrantes.

## 4. Salida y reinserción

Usamos la salida de RT, §5, con $d=0$. Si no hay $v_0$ se eliminan las unidades iniciales una por paso. Si hay $v_0$, en los $t$ pasos restantes se colocan los valores de sus otros grupos, incluidos los ceros, por orden no creciente. Así se completan la ventana y el balance del núcleo.

Cada centro retirado tenía $b\le t$ pares. Reinsertamos en orden no creciente de $b$, colocando los pares al principio de la composición de su contracción. La primera parte del núcleo durante los primeros $2b-1$ pisos mide al menos $w$ porque $K\ge2t$. Por PARED_LATERAL, §2, esto cubre todos los comienzos de bloque de tamaño dos. Los bloques unitarios no exigen cota. Para las siguientes reinserciones solo se descomponen pares en dos unos y aumenta la masa final de la recta. Se conservan los cortes anteriores y el pegado vale en cada paso. Esto prueba el teorema. $\square$

**Límite de la cuenta.** Si se hacen los cruces uno por vez, cada centro puede exigir $t$ pasos aunque tenga solo un par. La simultaneidad cambia ese coste por la suma de los máximos, salvo el primero, más $t+1$. La cuenta de pares acota esa suma para los máximos de al menos dos. Para los demás es necesaria otra idea en esta prueba, pues cada uno contribuye cero a la cuenta de pares. Se los retiró y se recuperaron por la pared lateral.

[Revisión independiente](REVISION_TRANSVERSAL_SIMULTANEA.md).
