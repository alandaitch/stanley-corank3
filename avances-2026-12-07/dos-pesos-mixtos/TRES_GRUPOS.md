# Tres grupos colineales y exteriores de peso común

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Teorema

Sea $N=Q\sqcup T_1\sqcup T_2\sqcup T_3$ simple de rango tres. Los cuatro conjuntos son no vacíos. Escribimos $T=T_1\cup T_2\cup T_3$.

- Cada grupo $T_i$ es un punto o una recta completa de $N$.
- Toda recta por dos puntos de $T$ evita $Q$. Por tanto una recta entre grupos tiene dos puntos o es una **terna arcoíris** con uno de cada grupo.
- Las rectas por $p\in T$ que tocan $Q$ lo parten en rayos de a lo sumo tres puntos. El perfil de $p$ es $(t_p,t_p+b_p)$, donde $t_p,b_p$ cuentan sus rayos de tres y de dos puntos.
- Los $n$ puntos de $Q$ pesan $w$. Cada $p\in T$ pesa $a_p$. Todos los pesos son enteros positivos.

Ponemos $m_i=|T_i|$ y $q_i=\max_{p\in T_i}t_p$.

**Órdenes.** Pedimos en cada grupo una de estas condiciones.

- Los perfiles son comparables dos a dos por coordenadas.
- Todos los puntos pesan al menos $w$.

**Caras.** Basta una de estas hipótesis.

- $Q$ tiene rango menor que tres o sus rectas tienen a lo sumo tres puntos.
- Tras renumerar los grupos, $q_3\le\min(1,q_1)$ y $q_2\le\max(0,\lfloor n/3\rfloor-1)$.

**Teorema.** Con esos órdenes y caras, el vector $h$ del dual de la expansión ponderada de $N$ es una O-sucesión pura en cualquiera de estos casos.

1. Sin ternas arcoíris. No se pide ninguna relación adicional entre los pesos.
2. Con ternas arcoíris arbitrarias. Todos los puntos de $T$ tienen un mismo peso $b\le w$ y $|T|\ge4$.
3. Con ternas arcoíris, tras una renumeración independiente de la de las caras. En $T_2,T_3$ los puntos pesan $b\le w$. En $T_1$ pesan al menos $b$, con pesos propios. Por cada $p\in T_1$ pasan a lo sumo $\lfloor m_2/2\rfloor+\lfloor m_3/2\rfloor$ ternas arcoíris. Esta cota es automática salvo si $m_2=m_3$ es impar.

En el caso 2 ya se sabía la conclusión por [TRES_MAS_UNO](TRES_MAS_UNO.md) aplicado a $Q,T$ como dos colores. En efecto, cada recta mixta de al menos tres puntos tiene un punto de $T$ y dos o tres de $Q$. El damero que sigue da otra construcción. Las restricciones de esta receta no son necesarias para ese resultado anterior.

La prueba combina [el cubo de tres pesos](CUBO_TRES_PESOS.md) con [los perfiles de una recta](RECTA_PERFILES.md). Cada grupo aporta un brazo. Las ternas arcoíris se descuentan en las regiones entre brazos. El costo es el peso del punto del tercer grupo.

## 2. Los brazos y las tres caras

Ordenamos cada grupo. En el caso de perfiles comparables lo ordenamos por perfil y elegimos las composiciones de tamaños de rayos por refinamiento desde el último. En el otro caso ordenamos por número de ternas y ponemos las ternas al principio. Como en RECTA_PERFILES, §2, podemos empezar los treses del último punto en el índice $\sigma_i=0$, o bien en $\sigma_i=2$ si $n-3q_i\ge2$. Para correrlos dos posiciones se antepone un dos o dos unos. En el caso de pesos al menos $w$, se reserva este mismo tramo de suma dos en todas las composiciones del grupo. En cada orden, si $P,P'$ son composiciones consecutivas y $p'$ es el centro de la segunda, se cumple
$$
 w(e_P(j)-e_{P'}(j))\le a_{p'},\qquad 0\le j<n.
$$
Aquí $e_P(j)$ es el primer extremo de parte de $P$ estrictamente mayor que $j$, incluido el extremo $n$.

En cada brazo $i$ elegimos un orden $(j,k)$ de los otros dos índices. Para pegar la pieza de $Q$ necesitamos omitir, en un ideal unitario de grado $d=n-3$, los puntos
$$
 x_i=0,\quad x_j=\sigma_i+3l,\quad x_k=d-x_j,\qquad 0\le l<q_i.
 \tag{1}
$$

Si $Q$ tiene rango menor que tres, su pieza es vacía y usamos $\sigma_i=0$. En rango tres las ternas de los últimos centros son rectas distintas de la restricción a $Q$. Por tanto $\sum_i q_i\le L_3(Q)$, la cantidad de rectas de tamaño tres en $Q$. Si no pedimos omisiones, usamos [D′](../../continuacion-2026-11-27/informe.md) y $\sigma_i=0$.

**Dos caras.** Si $q_3\le\min(1,q_1)$ y $q_2\le\max(0,\lfloor n/3\rfloor-1)$, tomamos en ambos brazos $j=3$. El Lema 3 de [TRES_MAS_UNO](TRES_MAS_UNO.md) da (1) con $\sigma_1=0$ y $\sigma_2\in\{0,2\}$. Solo puede pedir dos si $q_2>0$. Entonces $n-3q_2\ge3$. En el tercer brazo $\sigma_3=0$. Si $q_3=1$, entonces $q_1\ge1$. Ponemos $j=1,k=2$ en el brazo 3. Su única omisión es $(0,n-3,0)$. Ya la pidió el primer tres del brazo 1. Por tanto se aplica el mismo lema sin agregar otra omisión.

**Tres caras con rectas de hasta tres puntos en $Q$.** Tomamos $\sigma_i=0$ y elegimos $k\in\{2,3\}$ en cada brazo. Los índices se eligen independientemente. Todos los puntos pedidos en (1) tienen color $x_2-x_3$ igual a $d$ o $-d$ módulo tres. Reservamos un color distinto en el grado $d$.

Recordemos la cuenta del Lema 3 de TRES_MAS_UNO. En el grado $d$ cada color tiene a lo sumo $\lceil\binom{d+2}2/3\rceil$ puntos. En efecto, la permutación cíclica de coordenadas cambia el color en $d$ o $-d$ módulo tres según su sentido. Si $3\nmid d$, esto reparte los puntos por igual. Si $3\mid d$, los tres vértices tienen color cero. De forma directa, los puntos de la frontera se agrupan por lados, tomando cada lado sin su último vértice. Son $d$ puntos por lado, con colores sucesivos. Los interiores se reducen a grado $d-3$ restando uno en cada coordenada. Se termina en el origen.

Partimos del símplice de grado hasta $d$. Borramos $L_3(Q)$ puntos de grado $d$ fuera del color reservado, incluidos todos los pedidos. Caben porque, con alguna omisión, $n\ge4$ y
$$
 L_3(Q)\le\lfloor n(n-1)/6\rfloor
 \le \lfloor (n-1)(n-2)/3\rfloor.
$$
Cada punto de grado $d-1$ conserva un sucesor del color reservado. La serie es la correcta por [BANDAS, §1](BANDAS.md). Esto prueba (1) para las tres caras.

Dilatamos el ideal por $w$ y lo llamamos $G_Q$.

## 3. Construcción en ocho regiones

Ponemos $W=nw$, $A_i=\sum_{p\in T_i}a_p$ y $M=W+A_1+A_2+A_3$. Cada punto de $T_i$ ocupa un tramo consecutivo de largo $a_p$ en $[0,A_i)$, en el orden fijado. Denotamos por $s_p$ su extremo derecho. Para $x_i$ en ese tramo ponemos $g_i(x_i)=A_i-s_p$. Sea
$$
 f_p(x)=w(n-e_{P_p}(\lfloor x/w\rfloor)),\qquad 0\le x<W.
$$
Decimos que una coordenada es pequeña si $0\le x_i<A_i$. En otro caso escribimos $X_i=x_i-A_i\ge0$.

- **Tres pequeñas.** Usamos toda la caja.
- **Dos pequeñas $i,j$.** En los tramos de $p\in T_i$ y $r\in T_j$ usamos
  $$
  0\le X_k<W+g_i(x_i)+g_j(x_j)-D_{pr}.
  $$
  La celda $(p,r)$ es el producto de los dos tramos. $D_{pr}$ es su rebaja.
- **Una pequeña $i$.** Es el brazo $i$. Con el orden $(j,k)$ de §2 y $x_i$ en el tramo de $p$, usamos
  $$
  0\le X_j<W,\qquad 0\le X_k<f_p(X_j)+g_i(x_i).
  $$
- **Ninguna pequeña.** Usamos $(X_1,X_2,X_3)\in G_Q$.

Sin ternas arcoíris las rebajas son cero. Con ellas ponemos $D_{pr}=b$ en celdas elegidas y cero en las otras. Todos los pesos de $T$ son entonces al menos $b$, y $W\ge w\ge b$.

## 4. Elección de las celdas

Queremos que cada celda rebajada tenga una vecina inmediata posterior en una de sus dos listas, sin rebaja y con el nuevo punto de peso $b$. Esto excluye rebajar la última esquina. Además, cada terna arcoíris de pesos $a,c,b$ debe pagar una sola celda con pesos $a,c$. La identidad de los puntos no importa, por la serie de §6.

**Caso 2.** En cada una de las tres tablas $m_i\times m_j$ marcamos el damero opuesto al color de la última esquina. Toda celda marcada tiene al menos una vecina posterior, de color opuesto. Hay $\lfloor m_i m_j/2\rfloor$ marcas. Sean $s\le t\le u$ los tamaños de los grupos. Hay a lo sumo $st$ ternas porque un par se usa una sola vez. La capacidad de las tres tablas es al menos
$$
 \lfloor st/2\rfloor+\lfloor su/2\rfloor+\lfloor tu/2\rfloor\ge st.
$$
Si $st\ge2$, basta $3\lfloor st/2\rfloor\ge st$. Si $st=1$, vale $u\ge2$. Tomamos tantas marcas como ternas.

**Caso 3.** Sea $p\in T_1$. En las tablas $12,13$ usamos las celdas de $p$ con posiciones $1,3,5,\ldots$ del otro grupo, numerando desde uno y dejando siempre lugar a una posición siguiente. Alcanzan por hipótesis. Rebajamos tantas como ternas pasan por $p$. La siguiente posición en el mismo renglón está libre y pesa $b$. La cota es automática en los casos indicados porque las ternas por $p$ no repiten puntos en los otros grupos y
$$
 \lfloor m_2/2\rfloor+\lfloor m_3/2\rfloor\ge\min(m_2,m_3)
$$
salvo con dos tamaños impares iguales.

## 5. Ideal de orden y pureza

La altura de cada tabla de dos coordenadas pequeñas es no negativa. No crece entre tramos de cualquiera de sus listas. En efecto, $g_i$ baja en el peso siguiente. Esto absorbe cualquier pérdida de rebaja. La monotonía de cada brazo usa la desigualdad de §2.

Los descensos de las tablas entran en la caja. Los de $G_Q$ hacia un brazo caben por (1). En detalle, con $x_i=0$ en coordenadas unitarias, un punto de la cara de coordenadas restantes $(l,h)$ cumple $h+1\le n-2-l$. Se pide $h+1\le n-e_{P_p}(l)$ para el último $p$ del grupo. Solo puede fallar si $e_{P_p}(l)=l+3$ y $h=n-3-l$, justo lo omitido.

Para el descenso desde un brazo $i$ consideramos sus dos bordes.

- Si $X_j=0$, la coordenada $X_k$ es estrictamente menor que $W-w+g_i(x_i)$, pues $f_p(0)\le W-w$. En la tabla $ij$, $g_j(A_j-1)=0$. La altura $W+g_i(x_i)-D_{pr}$ alcanza.
- Si $X_k=0$, la tabla $ik$ ofrece altura $W+g_i(x_i)-D_{pr}$ en $X_j$. Con $g_i(x_i)\ge D_{pr}$ basta $X_j<W$. De lo contrario la celda está rebajada y $g_i(x_i)=0$, pues toda suma no vacía de pesos posteriores es al menos $b$. Entonces $f_p(X_j)>0$, luego $X_j<W-w$ porque la última parte mide al menos $w$.

La caja no aporta maximales. Su esquina tiene sucesor en una tabla porque la celda final no lleva rebaja y $W>0$. Un maximal de una tabla debe estar en los extremos de los dos tramos y en el techo. Si su celda está rebajada tiene sucesor hacia la vecina de §4, que conserva la altura. Si no, sumar las coordenadas da $M-3$. En cada brazo, un maximal debe estar al final del tramo de $p$, al final de la parte en $X_j$ y en el techo. Allí $X_j+f_p(X_j)=W-1$, incluso cuando $f_p(X_j)=0$. Al sumar las tres coordenadas se obtiene $M-3$. También es el grado de los maximales trasladados de $G_Q$.

## 6. Serie

Usamos $[s]=1+u+\cdots+u^{s-1}$ y $[0]=0$. Denotamos por $H_i$ la serie de la escalera de altura $g_i$, y por $E_p$ la de altura $f_p$. Estas series son cero para escaleras vacías. Primero ponemos las rebajas en cero.

**Caja.** Aporta $[A_1][A_2][A_3]$. En la [fórmula por soportes](../h-salto/REVISION_SUBSISTEMA.md) cuenta las selecciones de copias que tocan los tres grupos, provisionalmente sin ternas arcoíris.

**Tabla $ij$.** Para cada par de coordenadas pequeñas usamos
$$
 [W+g_i+g_j]=[W]+u^W([g_i]+[g_j]-(1-u)[g_i][g_j]).
$$
Al sumar se obtiene
$$
 u^{A_k}\left([W][A_i][A_j]+u^W\big(H_i[A_j]+[A_i]H_j-(1-u)H_iH_j\big)\right).
$$
El primer término cuenta las selecciones que tocan $T_i,T_j,Q$ pero no $T_k$. Todas generan, porque las secantes de $T$ evitan $Q$. El segundo cuenta las que tocan solo los dos grupos y generan. Deben tocar al menos dos puntos distintos de alguno de ellos. En un grupo de masa $A_i$, la suma de $(u^{-1}-1)^{|S|}$ sobre las elecciones no vacías es $(1-u)u^{-A_i}[A_i]$. Sobre las que tocan dos o más puntos es $(1-u)^2 u^{-A_i}H_i$. La inclusión y exclusión entre ambos grupos da el término con signo menos.

**Brazo $i$.** Por la suma de intervalos de RECTA_PERFILES, trasladar el brazo da
$$
 u^{A_j+A_k}[W]H_i+\sum_{p\in T_i}u^{M-W-a_p}[a_p]E_p.
$$
Cuenta las selecciones con $T_i$ como único grupo tocado. Si se tocan dos puntos de $T_i$ hace falta y basta tocar $Q$. Si solo se toca $p$, se necesitan dos rayos distintos. Al no tocar ningún grupo se obtiene la pieza restante, con serie $u^{M-W}H_{G_Q}$.

**Descuento.** Una terna arcoíris de pesos $a,c,b$ impide generar exactamente a las selecciones de soporte igual a la terna. Su aporte a descontar es
$$
 u^{M-a-c-b}[a][c][b].
$$
Una celda de pesos $a,c$ rebajada en $b$ pierde justamente ese término. En efecto, el grado inicial del bloque eliminado es
$$
 (s_p-a)+(s_r-c)+A_k+W+(A_i-s_p)+(A_j-s_r)-b=M-a-c-b.
$$
Los soportes descontados son disjuntos. Así las tablas de §4 dan la serie exacta. $\square$

## 7. Control y límites

**Comprobado.** [El programa](segmentos/tres_grupos.py) arma 27 ideales completos con 76.208 monomios en total. Comprueba cada divisor inmediato, el grado de los maximales y el histograma. Calcula $h$ aparte por los complementos que generan, con el conteo de incidencias de [CONTROL_CUADRICULAS_M13](CONTROL_CUADRICULAS_M13.md). [Registro](segmentos/tres_grupos.log). Desde esta carpeta ejecutá `python3 segmentos/tres_grupos.py`.

Se usan un exterior y seis exteriores. Con seis, cada grupo tiene un centro de un par y otro de una terna. En el caso 2 se incluyen nueve ternas arcoíris dadas por el cuadrado latino de orden tres. El caso 3 usa tamaños $3,2,2$ y cuatro ternas arcoíris. Otro ejemplo del caso 2 usa tamaños $1,1,2$ y una única terna arcoíris. La prueba no depende de estos cálculos.

**Obstáculos de esta construcción.**

- Quitar el descuento arcoíris de la caja misma deja sin apoyo las tablas. Ya con una celda final de altura positiva, quitar la esquina rompe el cierre. Por eso se descuenta de los techos de las tablas.
- Con los tres grupos de un punto, ninguna tabla tiene vecina posterior. Si hay terna arcoíris, $T$ entero es una recta. La cuenta de §4 no cubre ese caso.
- Con pesos arbitrarios en los tres grupos, una rebaja aislada de valor $b>0$ con altura restante positiva y sin sucesor hacia un brazo necesita que alguna vecina posterior libre tenga peso de llegada $b$. De lo contrario queda una caída estricta o falla la monotonía. Los pesos no garantizan tal igualdad.
- Para rectas largas en $Q$ fuera de la segunda hipótesis de caras faltaría una variante de tres caras del Lema 3 de TRES_MAS_UNO. La coloración de §2 usa que todas las pérdidas en $Q$ se dan en su último grado.
