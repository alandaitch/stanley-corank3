# Tres centros independientes y muchas rectas restantes

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Enunciado

En un matroide simple de rango tres marcamos tres puntos independientes. Sus pesos enteros positivos son arbitrarios. Los otros $n$ puntos son ordinarios y tienen un peso entero positivo común $w$. Una recta es restante si evita a los tres centros. Sea $e$ su cantidad.

**Teorema asintótico.** En cualquier sucesión con $n\to\infty$ y $e=\Theta(n^2)$, vale Stanley para el dual de la expansión desde cierto índice. Se permiten ordinarios sobre las tres rectas que unen centros. El resultado es uniforme en los pesos. La prueba es a mano.

Usamos [CUBO](../h-salto/CUBO.md). Dos paredes fijan las partes extremas de los pisos ordinarios. La tercera pide cortes en el primer piso. Para cumplir las tres condiciones empezamos con una cadena por grupo de la tercera pared. Las otras dos paredes pueden esperar gracias a sus entradas de valor cero y uno.

## 2. El núcleo y las paredes

Trabajamos primero con peso ordinario uno. Los ordinarios forman el núcleo $Q$. Suponemos una sucesión de fallos. Pasamos a subsucesiones siempre que haga falta. Ninguna recta contiene $n-o(n)$ ordinarios. En efecto, todas las demás se identifican, si son restantes, por pares con al menos un ordinario exterior a esa recta. Habría $o(n^2)$ restantes. En particular $Q$ tiene rango tres.

Nombramos los centros $p,q,r$ en un orden que elegiremos después. Llamamos $d,u,v$ a las cantidades de ordinarios sobre $pq,pr,qr$, respectivamente. Cada centro reparte los ordinarios en grupos dados por sus rectas. Llamamos $R$ a los grupos de $r$ y $H$ a su tamaño máximo. Llamamos $P$ a los grupos de $p$ que no están sobre $pq$ ni $pr$. Análogamente $S$ son los de $q$ fuera de $pq,qr$. Las tres listas $P,S,R$, las restantes y el grupo de tamaño $d$ dan cada recta del núcleo una sola vez, al tomar solo tamaños de al menos dos.

### El núcleo

Ponemos $k=n-d$. Usamos pisos $s=1,\ldots,n-\max(d,2)$ de masa $n-s$. En el piso $s$ un corte propio $l$ de una composición de esa masa da el rectángulo
$$
 x<l,\qquad y<n-s-l,\qquad z=s-1
$$
en exponentes enteros no negativos. Pedimos al menos dos partes y la ventana habitual. Cada corte propio $l$ nuevo tiene un corte anterior en $[l,l+1]$.

Por el Lema 0 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md), para obtener un ideal puro $G$ con la serie del dual de $Q$ basta lo siguiente. Por cada grupo o restante de longitud $g$ en las listas anteriores, salvo el grupo de $pq$, se usan globalmente las partes de tamaños $g-1,g-2,\ldots,2$. Se completa con unidades. Si $d<2$ no se omite ninguna recta del núcleo. El término final del balance vale cero en todos los tamaños de al menos tres.

### Las paredes de $p,q$

Para $p$ usamos una torre de $k$ valores $j_s$. Su multiconjunto reúne $0,\ldots,g-1$ por cada grupo de $P$ y por el grupo de tamaño $u$ si existe. Se exige $j_{s+1}\ge j_s-1$ y $j_k=0$. En la pared $B_p$ del plano $y,z$ la columna $z=s-1$ tiene altura $n-s-j_s$. Es no negativa y no crece. La serie es la de la contracción por $p$ en $Q\cup\{p\}$ por el Lema 15 de RY, incluido $d=0$ como en [DOS_BORDES, §3](DOS_BORDES.md). Análogamente usamos $S$ y el grupo de tamaño $v$ para $B_q$ en $x,z$.

Pedimos lo siguiente en la primera parte de cada piso para $p$, y en la última para $q$.

- Si $j_s\ge2$, la parte correspondiente mide exactamente $j_s$.
- Si $j_s=1$, va seguido de un cero o la parte correspondiente mide uno.

Así la altura proyectada $n-s$ menos la parte extrema cabe en la pared. Cuando $j_s=1$ y sigue cero, la columna siguiente tiene la misma altura. En los demás casos con $j_s>0$ la altura coincide con la de la proyección. De esta forma se cubren todos los maximales de grado menor que $n-2$. Al faltar pisos por $d<2$, las columnas sobrantes no tienen máximos deficientes, pues $j_s\le k-s$ y si $s=n-1$ con $j_s=1$ la altura es cero.

Las dos paredes alcanzan longitud $n-d$ sobre $z$ si $d>0$, por su última columna. Exigimos $j_1\ge u-1$ para $p$ y $j_1\ge v-1$ para $q$. Esto da las cotas $n-u$ en $y$ y $n-v$ en $x$.

### La pared de $r$

En el plano $x,y$ usamos para $B_r$ la escalera pura de los grupos de $R$ con el de tamaño $u$ primero y el de tamaño $v$ último cuando existen. Las proyecciones alcanzan $n-u$ en $y$ si $u>0$ y $n-v$ en $x$ si $v>0$. La proyección de $G$ está en $B_r$ si para cada corte $l$ del primer piso hay un corte propio de esa escalera en $[l,l+1]$.

Con estas condiciones se aplica CUBO. Para peso común $w$ se dilatan las tres piezas planas y el núcleo en bloques de lado $w$ como en [PARED_H](PARED_H.md). La serie se transforma en la requerida en cada dimensión. Se preservan las inclusiones, los extremos de aristas y la cobertura de maximales deficientes. Los pesos de los tres centros quedan libres.

## 3. Cómo preparar el primer piso

En las orientaciones de la prueba $R$ tiene una cantidad de grupos que tiende a infinito. Si $H\le2$, todo corte del primer piso sirve para $B_r$, pues entre cortes consecutivos de esta pared hay a lo sumo dos unidades. Esto vale también junto a los extremos por $1\le l\le n-2$. No se necesita preparación. Ponemos $T=0$.

Para $H\ge3$ usamos de entrada una cadena por cada grupo de $R$ de tamaño $g\ge3$. Su parte mide $g-s$ mientras ese valor es de al menos dos. En la escalera de $R$ elegimos un grupo central, distinto de los dos extremos. En el primer piso hacemos los siguientes reemplazos. Omitimos los ceros.

- Antes del central, $g$ pasa a $g-1,1$.
- El central pasa a $g-1$.
- Después del central, $g$ pasa a $1,g-1$.

La masa es $n-1$. Hasta el central sirven como testigos los finales correspondientes en $R$. Después del central sirven los comienzos y finales correspondientes, pues la posición está una unidad atrás y el corte interior del bloque coincide con el comienzo anterior. Los testigos son propios para los cortes propios.

Para pasar de piso acortamos cada cadena que baja en uno. Se deja una unidad a su derecha salvo en la última que baja. Una parte que baja de dos deja dos unidades, o una si es la última que baja. Si no hay descensos se borra una unidad libre. La regla conserva la ventana, como en el Lema 4 de RY. La primera cadena permanece primera y la última permanece última mientras viven. Una cadena de extremo que termina deja al menos una unidad allí. En tanto hay cadenas de $R$, siempre hay un descenso y no se quitan unidades anteriores. Hay al menos dos partes porque esto vale al comienzo y cada parte que baja se reemplaza por al menos una.

En el piso $H-2$ terminan las últimas partes de tamaño dos. El piso $H-1$ admite la composición de unidades. En él se puede iniciar cualquier colección de partes que quepa, pues las fusiones solo eliminan cortes.

De ordinario fijamos $T=H-2$. Si hay menos de cuatro grupos de $R$ de tamaño menor que $H$, ponemos $T=H-1$ y conservamos un piso de unidades. En este último caso
$$
 H=o(n),\qquad |R|\le n/H+3\le n/3+3 ,
 \tag{1}
$$
pues $|R|\to\infty$. Con $T=H-2>0$ elegimos para cada extremo no prescrito un grupo menor que $H$. Si faltara un extremo corto en una de las posiciones prescritas, allí el tamaño es precisamente $H$. En consecuencia, al piso $T$ se llega con una unidad en cada extremo cuyo grupo prescrito no mide $H$, incluidos los extremos sin prescripción. Con $T=H-1$ esto vale por la composición de unidades.

### Cómo hacer esperar a una torre

Sea $b=(u-2)^+$. Usamos en la torre de $p$ los primeros $b$ valores $u-1,\ldots,2$ junto con la cadena del grupo de tamaño $u$. Después queremos esperar hasta el piso $T$ inclusive. Desde el piso $T+1$ irán todos los valores de al menos dos de $P$ en orden no creciente, en pisos consecutivos. Estos forman una cadena que ocupa el primer lugar mientras vive. Para $q$ es la misma construcción en el último lugar.

Hay tantos ceros como grupos de $p$ fuera de $pq$, y a lo sumo otros tantos unos. Si $T>b$ y $H\ge3$, una recta de $R$ de tamaño $H$ distinta de $pr$ obliga a tener al menos $H-1$ de esos grupos, pues corta $pq$ a lo sumo una vez. Si la única recta de ese tamaño fuera $pr$ y $T=H-1$, basta el cero y el uno de ese grupo. Así hay al menos $T-b$ entradas bajas. Queda al menos una entrada baja para el final. En efecto, si la cota $H-1=T$ se alcanza sin unos, no hay partes altas y $k=T$, imposible desde cierto índice por (1) y $k=\Theta(n)$. Cuando $T=b$ no se gasta ninguna.

Cuando $P$ tiene una parte alta reservamos para después de su cadena un par $1,0$. Todavía quedan suficientes entradas bajas para la espera. Para $T=H-2$ y $T>b$ hay al menos $H-1$ ceros y un uno antes de reservar. Para $T=H-1$ basta el mismo argumento si $b>0$, o el par del propio grupo de tamaño $u$ si $u=H$. Con $T=H-1$ y $b=0$ el único problema sería tener exactamente $H-1$ ceros y un único uno. En tal caso, fuera de $pq$ y del único grupo no unitario habría solo $O(H)=o(n)$ puntos. Tanto $pq$ como ese grupo cortan a cada grupo de $R$ a lo sumo una vez. Esto contradice $2|R|+o(n)<n$ por (1). Si $u\ge2$ y $P$ tiene una parte alta, el grupo de tamaño $u$ da otro uno además del reservado.

Con las entradas disponibles usamos tantos pares $1,0$ como quepan en los $T-b$ lugares. Si aún quedan unos y hay una plaza libre, ponemos allí un uno sin pareja. Los demás lugares se llenan con ceros. Cuando se usa un uno sin pareja es en $s=T$, con $T>b$. La parte de extremo es una unidad por la elección anterior. Si $u\ge2$ y la espera es positiva empieza por uno. Así se respeta el descenso después de dos y también $j_1\ge u-1$. Tras la cadena de $P$ van los pares $1,0$ restantes y los ceros sueltos. Si se pasa directamente del dos del grupo de tamaño $u$ a las entradas bajas finales, todavía queda su par $1,0$. Sin espera y con $u=2$ se empieza por una parte alta o un par $1,0$. Se cumplen todas las condiciones de la torre.

La misma cuenta permite una espera mayor si hay suficientes entradas bajas, se puede reservar un par para terminar si hay cadena alta posterior y el último piso de la espera tiene una unidad en ese extremo. La usaremos en §6.

## 4. Las otras cadenas

Sea $A$ el tamaño máximo de $P$, $B$ el de $S$ y $L$ la longitud máxima de una restante. Usamos cero para máximos vacíos. Tomamos límites de todas estas longitudes divididas por $n$, para las seis orientaciones. Llamamos grande a una longitud de límite positivo en esa escala.

Elegimos la orientación así.

1. Si alguna recta de dos centros tiene tamaño ordinario grande, la elegimos como $pq$. Entonces $d$ es grande.
2. De lo contrario, si al menos dos centros tienen grupos grandes, elegimos esos dos como $p,q$. Entonces $A,B$ son grandes y $d=o(n)$.
3. Si solo un centro tiene un grupo grande, lo elegimos como $p$. Entonces $H,d,B=o(n)$. Si $A+L=n+o(n)$ usamos el tratamiento separado de §6.
4. Si ningún centro tiene grupos grandes, cualquier orientación sirve.

En todos los casos $|R|\to\infty$. Para $H=o(n)$ se deduce de la partición. En las otras situaciones hay una recta grande distinta de los rayos de $r$, por los dos primeros casos o por la elección de $r$ en §6.

Hasta §6 excluimos la situación especial del tercer caso. Ponemos
$$
 m=\lceil 5\sqrt n\rceil,\qquad K=k-T,\qquad F=8 .
$$
Tras la espera quedan $K$ posiciones de torre. Se usan como pisos las de masa al menos dos. Con el índice local $s$ la masa es $K+d-s$. Cuando $H\ge3$ se tiene $H\le k+1$ porque cada grupo de $R$ corta a $pq$ a lo sumo una vez. Por ello $K\ge1$ si $T=H-2$. Con $T=H-1$ se tiene $K=\Theta(n)$ por (1).

Para las restantes definimos
$$
 D_i=\sum_M(|M|-1-i)^+,\qquad J=L-2 .
$$
Haremos una cadena con etiquetas $c_i=\min(D_i,b_i)$ para $1\le i\le J$, sin etiquetas si $J<1$. Usamos
$$
 b_i=
 \begin{cases}
 K-i & d\text{ grande},\\
 K-F-i-2 & d=o(n),\quad L\text{ grande},\\
 K-F-C(i+1) & d=o(n),\quad L=o(n).
 \end{cases} \tag{2}
$$
En la última rama tomamos un entero fijo $C\ge2$. Si no son grandes ambos $A,B$, lo elegimos con $2/C<1-\lim(A+B)/n$. Es posible, pues en ese caso a lo sumo uno de los dos puede ser grande y ninguno llega a uno en el límite.

### Etiquetas y restos

En la primera rama $L\le K+1$. Para $T=0$ basta cortar a $pq$ a lo sumo una vez. Para $T=H-2>0$, fuera de $pq$ y de un grupo de tamaño $H$ hay a lo sumo $n-d-H+1$ puntos. Una restante añade a lo sumo dos. Si $T=H-1>0$, tanto $d$ como $L$ están acotados por $|R|$, y sirve (1).

Si $d=o(n)$, se tiene $K=\Theta(n)$. Más aún, para cierta constante $\epsilon>0$,
$$
 \max(A,B,L)\le K-\epsilon n .
 \tag{3}
$$
Para $H=o(n)$ esto sale de §2. Para $H$ grande, $A$ y $B$ son grandes. Cada una de las tres longitudes deja fuera el grupo de tamaño $H$ y al menos una de las otras dos rectas grandes de $p,q$, salvo un número acotado de puntos. Esto da (3).

Por tanto $b_i$ es positivo hasta $J$ y $b_{J+1}\ge0$ cuando hay etiquetas. En la tercera rama se usa $J=o(n)$. Las etiquetas positivas son estrictamente decrecientes. En su piso local $s$ la cadena mide uno más la cantidad de etiquetas de valor al menos $s$. Si no queda ninguna, la parte desaparece. Así baja a lo sumo de uno en uno hasta llegar a dos. Se admite aplazarla $F$ pisos solo en las ramas con $d=o(n)$.

Extendemos $c_i$ por cero y ponemos $R_i=D_i-c_i$. Son restos no negativos, convexos y no crecientes, pues hasta $J+1$ son $(D_i-b_i)^+$ y terminan en cero. Los números de partes de cada tamaño exacto $j\ge2$ que faltan son
$$
 N_j=R_{j-1}-R_j .
$$
Son no negativos y no crecientes.

Afirmamos que $R_i=0$ para $i\ge m$. Si hay $f$ restantes activas y $I$ incidencias en ellas, entonces $I\ge(i+2)f$ e $I^2\le n(I+f^2)$ por intersecciones y Cauchy. De aquí $I\le2n$ y $f\le i/10$. Descontando en cada recta hasta dos puntos por los cruces con $pq$ y el grupo elegido de tamaño $H$ se obtiene
$$
 D_i\le K+2+\binom f2-(i-1)f .
 \tag{4}
$$
En efecto, los puntos fuera de esas dos rectas son a lo sumo $K+2$ y las repeticiones cuestan a lo sumo $\binom f2$. Con $T=0$ se puede descontar solo el cruce con $pq$. En las primeras dos ramas de (2) la cota basta para $f\ge2$ y $n$ grande. Si $f=1$ usamos $L\le K+1$ o (3). En la última rama basta (4) cuando $f\ge 2C$. Si $f<2C$, entonces $D_i\le2CL=o(n)$ y para $i\le J$ se tiene $b_i=K-o(n)$. Así solo quedan tamaños $j\le m$.

## 5. Capacidad simultánea después de la espera

Designamos las dos cadenas de extremos por $P,S$ y la ordinaria por $0$. Ponemos $a_s(X)$ igual al tamaño de la parte correspondiente en el piso local $s$, o cero si está ausente. Sus tamaños iniciales antes de cualquier aplazamiento son $h_X$, con $h_P=A-1$ si $A\ge3$ y cero en otro caso. Usamos la regla análoga para $B,L$.

### El comienzo

Tenemos
$$
 h_P+h_S+h_0\le K+6 .
 \tag{5}
$$
En efecto, las tres rectas elegidas pierden a lo sumo tres puntos en cruces mutuos. Si descontamos $pq$, solo la restante puede cortarla en un ordinario. Cada elegida corta al grupo máximo de $R$ en a lo sumo un punto. Las dos rectas descontadas pueden además compartir un punto. En total se obtiene $n-d-H+8$ antes de restar los unos al formar los $h_X$. Si hay alguna cadena se resta al menos uno y $T\le H-1$ da (5). Si $T=0$ podemos omitir el grupo máximo en la cuenta.

Cuando $d$ es grande sobra espacio inicial. Para $d=o(n)$, solo hay que tratar el caso
$$
 h_P+h_S+h_0=K+o(n). \tag{6}
$$
En él $A,B$ son grandes por la orientación, (3) y la excepción de §6. Las rectas grandes elegidas, contando la de tamaño $H$ si es grande, cubren $n-o(n)$ puntos. Así toda otra recta tiene $o(n)$ puntos. En cada una de las dos cadenas extremas hay un descenso en cada uno de los primeros $F$ pasos, y también en cualquier prefijo de longitud $o(n)$ desde cierto índice.

Basta por ahora iniciar solo las dos cadenas de extremos. Se cumple
$$
 h_P+h_S\le n-T-1 .
 \tag{7}
$$
Si $T=0$, sumamos los tamaños de dos rectas y restamos dos. Para $T=H-2>0$ usamos $A+B+H\le n+3$. Si $T=H-1>0$, vale (1) y $A,B\le n/3+3$, suficiente.

Aplazamos la cadena ordinaria $F$ pisos. En el paso entre dos pisos con ambas cadenas extremas en descenso, se gana una unidad en el tramo intermedio. Tras los $F$ pasos hay espacio suficiente para formar la cadena ordinaria por (5). La fusión de unidades solo quita cortes. Fuera de (6) se empieza con las tres cadenas a la vez. También se pueden empezar las tres si $d$ es grande.

### Los demás pisos

Comprobamos
$$
 \sum_X a_s(X)\le K+d-s .
 \tag{8}
$$
Además, una parte activa nunca ocupa por sí sola toda la masa de un piso usado.

Si $s=o(n)$, las cotas iniciales bastan salvo en (6). En ese caso ya tratamos los primeros $F+1$ pisos y los extremos bajaron $s-1$ cada uno. Así vale (8) por (5). En esos pisos los dos extremos están presentes. Fuera de (6) hay margen de orden $n$ si $d=o(n)$, y también si $d$ es grande, usando (5).

Si $K-s=o(n)$ y $d$ es grande, cada cadena extrema mide a lo sumo $K-s$ por el final de la torre. La ordinaria mide a lo sumo $K-s+1$. Así sobra espacio.

Ahora supongamos $K-s=o(n)$ y $d=o(n)$. La cadena ordinaria mide a lo sumo $K-s-1$ mientras está activa, incluso si se aplazó. En la tercera rama de (2) mide a lo sumo $(K-s)/C$.

Si $A,B$ son grandes, las dos cadenas de extremos ya desaparecieron. Para verlo, el número de sus pisos activos, por ejemplo en $P$, es
$$
 z_2(P)=\sum_{g\in P}(g-2)^+ .
$$
Cada grupo de $P$ corta en a lo sumo un punto a cada una de las rectas elegidas de tamaños $B,H$, y es disjunto de $pq$. Por tanto $z_2(P)\le n-d-H-B+3=K-B+O(1)$. Para $S$ se intercambian $A,B$.

Con menos de dos extremos grandes se tiene $H=o(n)$ y $K\sim n$. Para una altura activa $a=a_s(P)\ge2$ se cumple
$$
 s\le z_a(P)\le K(1-(a-1)/A).
 \tag{9}
$$
En efecto, a cada grupo de $P$ le quitamos su posible punto en el grupo de tamaño $H$. Los tamaños reducidos $g'$ suman a lo sumo $K$ por el recuento exterior a $pq$ y a ese grupo, y $g'\le A$. Cada contribución está acotada por $(g'-(a-1))^+\le g'(1-(a-1)/A)$. Si $H=1$ o $2$ y $T=0$, basta no quitar nada. Esto prueba (9).

Si $L$ es grande, ambos extremos desaparecieron por el mismo argumento que con $B,H$, usando $L,H$ en su lugar. Si $L=o(n)$ y $K-s\to\infty$, sumamos la cota $1+A(K-s)/K$ de (9), la análoga para $B$ y $(K-s)/C$. La elección de $C$ deja margen. Si $K-s$ queda acotado, (9) excluye todo extremo pequeño. Para un extremo grande usamos la cota estricta
$$
 a_s(P)\le K-s-1
$$
mientras vive. Para demostrarla, si $T=0$, el grupo mayor aporta un descuento $a$ al pasar de $k$ a $z_a(P)$ y hay al menos otro punto fuera de ese grupo por §2 y $d=o(n)$. Si el grupo máximo de $R$ es $pr$, ya se descuentan $H+a$ puntos. En los demás casos y con $T=H-2>0$, los cruces con el máximo de $R$ obligan a tener al menos $T+1$ grupos en $P$, pues ese máximo es disjunto de $pr$. El descuento es $u+\sum_{g\in P}\min(g,a)$. Para que no alcance $T+1+a$ debería ser $u=0$, con exactamente $T+1$ grupos y todos unitarios salvo el mayor. Es imposible por $H=o(n)$ y §2. Con $T=H-1>0$ se tiene $H=O(1)$ porque $A\le |R|\le n/H+3$. Hay una cantidad de orden $n$ de grupos de $R$ de tamaño $H$ y alguno evita todos los ordinarios de $pq$, ya que $d=o(n)$. Así $P$ tiene al menos $H=T+1$ grupos y sirve el mismo argumento. Resulta $s\le z_a(P)\le K-a-1$.

Esto basta si la cadena ordinaria está ausente. Si está presente, $K-s\ge2C$. Por $2/C<1-\lim(A+B)/n$, (9) y la cota de la cadena ordinaria dan una suma menor que $K-s$ desde cierto índice, pues solo puede quedar un extremo.

Por último, supongamos que tanto $s$ como $K-s$ son de orden $n$. Tomamos límites de cada tamaño activo dividido por $n$. Si todos son cero, sirve (8). Cada límite positivo de altura $a=a_s(X)$ da una lista de rectas de tamaño de orden $n$, en cantidad acotada por los pares. Para $P$ o $S$ se toman los grupos con $g>a$, pues $z_a\ge s$. Para la cadena ordinaria se toman las restantes de tamaño mayor que $a$, pues $D_{a-1}\ge s-F$. Si la lista tiene $f$ rectas, suman al menos $s-F+fa$ incidencias. Las listas son disjuntas como listas y sus rectas están fuera de las de tamaños $d,H$ que hemos descontado. Las intersecciones cuestan $O(1)$ puntos. Así, con dos o más límites positivos la suma de esas alturas es a lo sumo $K-2s+O(1)$. Con un solo límite positivo y $f\ge2$ su altura es a lo sumo $(K-s)/2+O(1)$. Con una sola recta su altura es a lo sumo $K-s+O(1)$, suficiente si $d$ es grande. Para $d=o(n)$ se mejora a $K-s-\epsilon n+O(1)$ por (3). En todos esos casos queda margen de orden $n$. Esto termina (8) y verifica que ningún piso usado tiene una única parte.

Iniciamos las cadenas en el orden $P,0,S$, dejando los extremos indicados en su lugar y las demás posiciones en unidades. Cuando falta una cadena extrema se deja libre esa posición. Las unidades pueden ir entre las partes activas si están los dos extremos. Si hay un único extremo se ponen del otro lado. La regla de §3 mantiene los extremos mientras viven. Una vez terminadas las cadenas de $P,S$, los pares $1,0$ de las torres no restringen las partes.

## 6. El caso en que dominan dos rectas

Falta la excepción del tercer caso de §4. Cambiamos ahora los nombres para que el único centro con un grupo grande sea $r$. Su mayor grupo tiene tamaño $H$. Sea $M$ una restante de tamaño máximo $L$. Ambas longitudes son grandes por §2 y
$$
 t=n-H-L=o(n),\qquad t\ge-1.
$$
Fuera de su unión hay a lo sumo $t+1$ puntos. Toda otra recta tiene a lo sumo $t+3$ puntos. En particular $d\le t+3$.

### Si $t=-1$

En este caso ambas rectas cubren los ordinarios y se cortan en un ordinario. Intercambiamos los nombres $p,r$ solo para este párrafo, de modo que el centro del grupo grande sea $p$. Entonces los grupos del nuevo $r$ tienen tamaño a lo sumo dos. También el nuevo $q$ tiene solo grupos de tamaño a lo sumo dos. La recta $pq$ corta al grupo grande solo en el centro, luego $d\le1$. El grupo de $p$ de tamaño $H$ en la notación previa y la restante $M$ dan las únicas dos cadenas. Empiezan con $H-1,L-1$, cuya suma es $n-1$. Se acortan en cada paso hasta desaparecer al bajar de dos. Usamos la primera en el extremo de $p$, con la torre mixta de los valores altos seguida de pares $1,0$ y ceros sueltos. La otra torre solo tiene pares $1,0$ y ceros. El grupo de $pr$ tiene a lo sumo un ordinario, y el de $qr$ a lo sumo dos. Si este último mide dos la torre de $q$ empieza por uno. Se satisfacen las condiciones de §2, pues cualquier corte sirve para la pared de grupos de tamaño a lo sumo dos. Las demás partes son unidades. Esto termina ese caso.

### Si $t\ge0$

Volvemos a $r$ como centro del grupo grande. Elegimos los nombres $p,q$ de modo que $u\le v$. Los grupos de tamaños $u,v$ son disjuntos del grupo de tamaño $H$, disjuntos entre sí y cada uno corta $M$ a lo sumo una vez. Así $u+v\le t+3$ y $u\le t+1$.

Elegimos
$$
 C_0=10(t+3)+\lceil\sqrt n\rceil,\quad
 s_0=H-1-C_0,\quad
 T'=s_0+L-2,\quad
 K'=k-T'=t+3+C_0-d\ge C_0 .
$$
Empezamos como en §3. En $R$ colocamos el grupo de tamaño $H$ inmediatamente después del de tamaño $u$, o primero si $u=0$. Elegimos el central después del de tamaño $H$ y antes del último, posible porque $|R|\ge L$. Por tanto en el primer piso hay $u$ unidades de masa a la izquierda de la parte de tamaño $H-1$. En todos los descensos anteriores al piso $s_0$, las partes a la izquierda de esa cadena conservan su masa total, pues cuando bajan la última afectada está más a la derecha.

En $s_0$ la única cadena de $R$ todavía activa es la del grupo de tamaño $H$. Su parte mide $H-s_0$. Quedan a su derecha
$$
 n-H-u=L+t-u\ge L-1
$$
unidades consecutivas. Allí formamos la parte inicial de $M$ de tamaño $L-1$. Hacemos descender las dos cadenas en cada paso como en §3. Antes de este inicio solo usamos las cadenas de $R$. Al piso $T'$ se llega con todas las unidades sueltas, pues $M$ acaba de terminar y el grupo de tamaño $H$ terminó antes. Siempre hubo al menos dos partes.

Hacemos esperar a las dos torres hasta $T'$ inclusive. El número de valores de al menos dos de $P$ es
$$
 z_2(P)\le t+1,
$$
pues cada grupo de $P$ tiene a lo sumo dos puntos en la unión del grupo de tamaño $H$ y de $M$. Vale la misma cota para $S$. De este modo tras los primeros $b$ términos del grupo de tamaño $u$ quedan $k-b-z_2(P)\ge T'-b+2$ entradas bajas. La regla de §3 permite la espera, con una unidad en cada extremo al final. Se aplica igual para $q$.

Desde $T'+1$ construimos las cadenas de $P,S$ y la ordinaria como en §4. En las demandas $D_i$ se omite $M$ y se usa $b_i=K'-i-3$. Las demás restantes miden a lo sumo $t+3$. Para $i\ge m$ la cuenta de (4) da
$$
 D_i\le t+1+\binom f2-(i-1)f\le b_i
$$
mientras haya activas, usando $f\le i/10$ y $K'\ge C_0$. Por tanto vuelven a quedar solo tamaños de a lo sumo $m$ con cantidades no crecientes. Las tres cadenas empiezan con alturas de a lo sumo $t+2$. En los primeros $t+1$ pisos locales la masa supera $3(t+2)$ por la elección de $C_0$. Después solo queda la cadena ordinaria, con parte activa de a lo sumo $K'-s-2$ en el piso local $s$. Hay espacio y quedan al menos dos partes en todo piso utilizado.

## 7. Las partes pequeñas

Hasta aquí se completó cada piso con unidades. Nos falta colocar los números $N_j$ de partes de tamaño exacto $j$ para $2\le j\le m$, no crecientes en $j$. El total de unidades libres es al menos
$$
 e-1+\sum_{j=2}^m jN_j .
 \tag{10}
$$
En efecto, la masa de los pisos es $\binom n2-\binom{\max(d,2)}2$. Por cada recta del núcleo, salvo la de tamaño $d$ si existe, se han descontado o se van a descontar $\binom g2-1$ unidades por sus partes de tamaño al menos dos. Se recupera así una unidad por recta, al menos las de las $e$ restantes, con una pérdida de uno si $d<2$.

Aplicamos la construcción de [MT_COMPARABLE, §§5 y 6](MT_COMPARABLE.md). Verificamos el coste porque ahora puede haber muchas cadenas de $R$ al principio. Descartamos para este relleno los primeros $\lceil n^{5/6}\rceil$ pisos y usamos franjas de $\lfloor n^{2/3}\rfloor$ pisos consecutivos. No usamos las franjas que contienen un inicio de cadenas, el último piso de una espera ni los primeros $F+1$ pisos tras la espera. Descartamos también un fragmento final si hace falta. Son $O(1)$ franjas completas descartadas, porque las cadenas de $R$ empiezan todas juntas. Estos descartes cuestan $o(n^2)$ unidades.

Al comienzo de cada franja utilizada quedan $O(n^{1/6})$ cadenas de $R$ como máximo, puesto que cada una en pie corresponde a un grupo disjunto de tamaño mayor que $n^{5/6}$. Las otras cadenas son $O(1)$. Conservamos un separador formal por cada cadena que desaparece dentro de la franja. Los tramos de unidades entre cadenas se mueven en cada paso cero o una unidad a la izquierda. Solo entran o salen unidades por los extremos de los tramos. Cuando no hay descensos, borramos una unidad de un extremo del tramo elegido. Cuando muere una cadena se dejan las unidades liberadas juntas a un lado del separador. Así cada paso cambia $O(n^{1/6})$ unidades a lo sumo, sin contar traslaciones.

En cada tramo usamos solo el intervalo de unidades que persiste toda la franja. La pérdida total es $O(n\cdot n^{2/3}n^{1/6})=o(n^2)$. Un intervalo de ancho $j$ en una franja de altura $U=\lfloor n^{2/3}\rfloor$ permite colocar una parte de tamaño $j$ durante los primeros $a$ pisos, $1\le a\le U-j+1$, y luego una de cada tamaño $j-1,\ldots,2$ en pisos sucesivos. Termina en unidades. Para acortar se libera una unidad por la derecha si el intervalo se queda quieto y por la izquierda si se mueve una unidad a la izquierda. Se conserva la ventana por el argumento de MT_COMPARABLE, que también permite intervenciones adyacentes. Se preservan los extremos ocupados por las cadenas y los lugares donde un uno sin pareja pide coincidencia, pues se descartaron esos pisos.

Tratamos los tamaños en orden decreciente. Como $N_j$ no aumenta, nunca se colocan más partes de un tamaño menor que las pedidas. Para cada tamaño usamos $a=U-j+1$ salvo quizá en el último intervalo. Los intervalos completos cuestan a lo sumo
$$
 \frac U{U-m}\sum_j jN_j=\sum_j jN_j+o(n^2).
$$
Los parciales cuestan $O(Um^2)=o(n^2)$. Si el intervalo siguiente no entra, pasamos al tramo siguiente. Se pierden menos de $m$ de ancho por tramo, cuyo coste total es $O(nm n^{1/6})=o(n^2)$. Por (10) queda margen de orden $n^2$. No se crea un piso de una única parte porque los pisos intervenidos terminan su franja con todas las fusiones deshechas y la ventana conserva algún corte hacia atrás desde ese último piso.

Queda satisfecha la lista de §2 con sus tres paredes. CUBO contradice la sucesión de fallos. $\square$

## 8. Alcance y obstrucciones

Forzar al comienzo todas las torres y todos los grupos de $R$ puede exceder la masa. Incluso con las dos torres aplazadas, si dominan un grupo marcado y una restante, empezar la segunda solo al terminar la primera puede no dejar espacio para las otras cadenas. La superposición en §6 reserva un tramo final para ellas.

En la espera no alcanza con intercalar todos los pares $1,0$ que entren. Por ejemplo, con un único grupo no unitario de tamaño al menos tres en $P$, $u=0$ y una espera de dos se gastaría el último uno. La cadena posterior de $P$ bajaría de dos a cero. Por eso §3 reserva un par completo antes de organizar la espera.

El argumento de §7 gasta $o(n^2)$, sin control suficiente cuando $e=o(n^2)$. Esta prueba tampoco trata más de tres centros. Con centros no colineales y una recta que contiene dos de ellos y un ordinario, una pila de torres individuales como la de MT no da directamente la parte correspondiente a esos dos pesos juntos.

[Revisión independiente](REVISION_TRIANGULO_COMPARABLE.md).
