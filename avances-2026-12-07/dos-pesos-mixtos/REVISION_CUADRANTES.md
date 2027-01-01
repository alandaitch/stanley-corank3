# Revisión independiente de la reserva de capas y dos rayos residuales

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable con la condición de margen.** El argumento funciona con el tercer rayo. Para $g_3\le2$ se usa directamente D′ ordinario. La demostración es a mano.

## 1. Convenciones y alcance

Sea $Q$ simple de rango tres con $n$ puntos del mismo peso. Consideramos primero pesos unitarios.
Los rayos por un punto exterior $p$ forman una partición de $Q$ de tamaños $g_1\ge g_2\ge\cdots$. Hay al menos dos. Si falta $g_3$, ponemos $g_3=1$.
Cada rayo de dos o más puntos es una recta de $Q$. Las demás rectas de $Q$ se llaman exteriores en esta nota.

Tomamos $\ell=\max(0,g_3-2)$ y $N=n-\ell$.
La lista residual contiene las rectas exteriores de tamaño al menos tres, con sus tamaños íntegros, y una entrada por cada $g_i-\ell\ge3$ de ese tamaño. Hay a lo sumo dos entradas procedentes de rayos.
Si hay al menos dos entradas en total, llamamos $K,J+2$ a las dos mayores con repeticiones. Si hay una sola tomamos su tamaño como $K$ y $J=0$. Si no hay ninguna, $K=2$ y $J=0$. Sea $k=N-K$.

Solo si $\ell>0$ y $J>0$ pedimos
$$
 M=\binom N2-1-\sum_{s\text{ de la lista}}\left(\binom s2-1\right)
 \ \ge\ \left\lfloor k/2\right\rfloor+\binom{J+1}2 .
$$
El signo $-1$ fuera de la suma importa. Se descuenta la recta mayor entera.

## 2. La escalera y la serie

Ordenamos los tamaños con $g_2$ primero y $g_1$ último. Llamamos $u_i$ a las partes en ese orden, $L_i$ a las sumas parciales y $L_0=0$. Usamos la escalera $E$ dada por los rectángulos $[0,L_i)\times[0,n-L_i)$ en $(x,y)$ para los cortes propios.
Su complemento es la unión de cuadrantes con vértices $(L_{i-1},n-L_i)$.
Cada vértice tiene grado $n-u_i$. Para $i<j$ el primer punto común tiene grado $L_{j-1}+n-L_i\ge n$. Luego los descuentos no se superponen en grado a lo sumo $n-3$.

Reservamos $E$ en $z=0,\ldots,\ell-1$ hasta grado total $n-3$ inclusive.
La parte no reservada de la serie deseada, tras sacar el factor $t^\ell$, debe ser en $0\le d\le N-3$
$$
 \binom{d+2}2-\sum_{s\text{ de la lista}}\binom{d+s-N+2}2 ,
$$
con binomios nulos cuando el argumento superior es menor que dos.
En efecto, la serie original hasta grado $n-3$ es la del simplex menos una copia trasladada en $n-s$ por cada recta de tamaño $s\ge3$.
Cada cuadrante en las capas reservadas descuenta exactamente la parte de ese traslado correspondiente a su rayo y a $z<\ell$.
Para $z\ge\ell$ el mismo umbral $n-g_i$ se escribe $N-(g_i-\ell)$ tras restar $\ell$ solo de la coordenada $z$.
En cambio, una recta exterior no se descontó en las primeras capas. Su traslado comienza en $n-s\ge\ell$ y al quitar el factor $t^\ell$ comienza en $N-s$.
Para $\ell>0$ la desigualdad se sigue de $s\le n-g_3+1=N-1$ porque esa recta toca al tercer rayo en a lo sumo un punto. Para $\ell=0$ basta el rango tres. Las entradas virtuales también miden a lo sumo $N-1$.

## 3. Verificación de D′

Si $\ell=0$ la lista es la original de $Q$. Sirve directamente el informe de D′, §§1 a 4, sin hipótesis de margen.
Si $J=0$, en $x=0,\ldots,k-1$ usamos pisos de todas unidades y masa $N-1-x$.
Es el simplex de grado $N-3$ recortado por $x<k$, con la serie pedida.

Supongamos $\ell>0$ y $J>0$. Representamos las entradas virtuales por subconjuntos de sus rayos originales. Las residuales se cortan de a dos en a lo sumo un punto.
Sea $G$ el tercer rayo, de tamaño $\ell+2$. Es una recta original distinta de todas las residuales y las corta en a lo sumo un punto cada una.
Las dos mayores residuales y $G$ dan $K+J+2+\ell+2\le n+3$ al sumar sus tamaños. Así $k\ge J+1$.

Sea $A$ la mayor elegida. Para $1\le i\le J$ sean $B=\beta_i$ las secundarias activas en cantidad y $R_i$ la suma de $|S|-1-i$ sobre ellas.
El exterior $U=Q\setminus(G\cup A)$ tiene a lo sumo $k-1$ puntos.
Cada secundaria activa $S$ cumple $|S|\le|S\cap U|+2$.
Las repeticiones al sumar $|S\cap U|$ se acotan por $\binom B2$, pues dos secundarias se cortan en a lo sumo un punto. Resulta
$$
 R_i\le k-1+\binom B2+(1-i)B\le k+\binom{\beta_i}2.
$$

El tablero tiene área $Kk+\binom k2=\binom N2-\binom K2$.
Cada secundaria de tamaño $s$ aporta $\binom s2-1$ a la demanda $2R_1+R_2+\cdots+R_J$.
Así el área menos la demanda es exactamente $M$.
El argumento de CARA_RESERVADA, §2, se aplica con ese margen.
El Lema 2 del informe dispone de $J\le k-1$. El Lema 3 usa la última desigualdad sobre $R_i$ y $R_{i-1}-R_i=\beta_{i-1}$. La Proposición 4 produce las cadenas. La fórmula de escaleras da la serie de §2.
No se necesita que la lista residual se realice en un espacio de $N$ puntos.

## 4. Orden del primer ladrillo y pegado

Apilamos D′ en $x$, así que $x<N-K\le n-g_1$.
En los pisos usamos coordenadas $(z,y)$ con rectángulos $[0,L)\times[0,W-L)$.
El informe, §4, escribe estos mismos rectángulos en orden $(y,z)$.
Si $J>0$, las $J$ necesidades iniciales son positivas. La primera ronda paga todos los niveles, ya sea en el prefijo regular o como salidas positivas. Por eso su cadena tiene $J$ etiquetas positivas y en el piso inicial aporta un ladrillo de tamaño $J+1$.
La §4 permite ordenar las partes iniciales libremente. Ponemos ese ladrillo **primero** en la coordenada $z$.
Como $W=N-1$, la altura en $y$ es a lo sumo $N-J-2$ en cantidad de posiciones. Es decir, $y\le N-J-3$.
Para $J=0$ la primera unidad da esa misma cota.
El anidamiento la extiende a todos los pisos, sin necesidad de fijar la posición del ladrillo en las rondas siguientes.

Si $g_2-\ell\ge3$, la lista contiene dos tamaños de al menos $g_2-\ell$. En cualquier caso $J+2\ge g_2-\ell$, de modo que $y<n-g_2$.
Así evitamos los cuadrantes de los dos rayos extremos. Los demás empiezan en grado al menos $n-g_3\ge N-2$.
El ideal residual está proyectado en $E$. Se puede trasladar por $\ell e_z$.
Al bajar al último piso reservado, la proyección sigue en $E$ y respeta el grado.
Las capas reservadas están anidadas y cada una es pura hasta el grado indicado porque todas las esquinas maximales de $E$ tienen grado $n-2$.
Junto con la pureza del residual esto da grado $n-3$ para todos los maximales.
La dilatación por $w$ en tres coordenadas conserva la inclusión en la escalera dilatada en dos coordenadas.

## 5. Límite del criterio

El método con $\ell=\max(0,g_2-2)$ también funciona con el segundo rayo como $G$ y a lo sumo una entrada virtual larga. En esa versión basta la cota en $x$.
El margen no es automático. Por ejemplo, en el plano proyectivo de orden cinco, después de quitar $p$ hay $n=30$, seis rayos de cinco puntos y 25 rectas exteriores de seis puntos. Con $\ell=3$ resulta $N=27$, $K=6$, $J=4$ y $M=350-25\cdot14=0$, por debajo de $20$.
Esto limita el criterio y no demuestra ninguna imposibilidad para otros ideales.

## 6. Criterio residual por bloques

Tomemos ahora $\ell=0$ o $\ell=g_j-2\ge1$ para cualquier rayo $j$.
Conservamos todas las entradas virtuales $g_i-\ell\ge3$, aunque sean más de dos.
Las §§2 y 3 se aplican sin otro cambio que usar $G_j$ en vez de $G_3$ cuando $\ell>0$. El testigo no está representado en la lista, pues su tamaño residual es dos.
Se conserva la condición de margen cuando $\ell>0$ y $J>0$.
Si $\ell=0$ sirve el D′ ordinario.

Para cada rayo de tamaño $s$ precedido por partes que suman $c$, pedimos
$$
 s>\ell+2,\quad c<k
 \quad\Longrightarrow\quad R_{s-\ell-2}\ge c+1 .
$$
Extendemos $R_i=0$ para $i>J$.
Esta condición alcanza en cualquier orden fijo de la escalera de rayos.

En efecto, el argumento de la primera cadena de D′ del Lema 16 de RAYOS y de W-U, §2, usa solo datos disponibles en la variante formal.
La primera ronda tiene $J$ niveles y $K\ge J+2$ filas de tamaño $k$.
Cada oferta es $k$. Las necesidades $R_i$ decrecen, de modo que la primera cadena tiene etiquetas $\lambda_i=\min(k,R_i)$, ya sea por pago regular o por salida.
Colocamos su ladrillo primero en $z$ como en §4.
Cuando pierde una unidad, la regla de transición lo reemplaza por $(b-1,1)$ o por $b-1$.
Sigue primero mientras su tamaño sea al menos dos.
En el piso $c+1$ su tamaño es al menos $1+i$ si $R_i\ge c+1$ y $c<k$, pues las primeras $i$ etiquetas alcanzan $c+1$.

Si $s\le\ell+2$, el cuadrante comienza fuera del grado $N-3$.
Si $c\ge k$, también queda fuera por la cota en $x$.
En otro caso ponemos $i=s-\ell-2$.
En el piso $x=c$ queda
$$
 y<N-(c+1)-(1+i)=n-c-s.
$$
Los pisos posteriores están contenidos en este.
Así se evita todo el cuadrante $x\ge c$, $y\ge n-c-s$.
La condición de §4 se recupera al colocar el rayo mayor al final y el segundo al principio cuando $\ell=\max(0,g_3-2)$.

## 7. Variante con un número intermedio de capas

El criterio de §6 sigue siendo suficiente para **cualquier entero** $1\le\ell\le g_1-2$.
Solo cambian las cotas de incidencia de §3.
Usamos $G=G_1$ entero y $h=g_1-\ell\ge2$.
Si $h\ge3$, llamamos $H$ al subconjunto virtual de $G$ de tamaño $h$.
Una recta exterior tiene tamaño a lo sumo $n-g_1+1\le N-1$.
Por tanto la parte de serie de §2 sigue intacta.

Supongamos que hay al menos dos entradas residuales.
Si $H$ está entre las dos mayores, su compañera tiene tamaño a lo sumo $n-g_1+1$ y la suma es a lo sumo $N+1$.
Si ninguna es $H$, al añadir $G$ la suma de los tres tamaños es a lo sumo $n+3$.
Así la suma de las dos mayores es a lo sumo $N+3-h\le N+1$.
En ambos casos $k\ge J+1$.

Si la mayor elegida $A$ es $H$, el conjunto fuera de $G$ mide $n-g_1=k$.
Toda secundaria lo ocupa salvo a lo sumo un punto. Por eso
$$
 R_i\le k+\binom B2-iB.
$$
Si $A\ne H$, o si $H$ no existe, usamos $U=Q\setminus(G\cup A)$ de tamaño a lo sumo $k+1-h$.
Sea $\delta=1$ cuando $H$ es una secundaria activa y cero en otro caso.
Cada una de las $B-\delta$ otras activas pierde a lo sumo dos puntos al restringirse a $U$.
Cuando $\delta=1$, la contribución separada de $H$ es $h-1-i$.
Así
$$
 R_i\le k+1-h+\binom{B-\delta}2+(1-i)(B-\delta)+\delta(h-1-i)
 \le k-1+\binom B2+(1-i)B .
$$
En cualquiera de los casos se conserva la cota necesaria. No se cambia el margen ni la condición por bloques.
