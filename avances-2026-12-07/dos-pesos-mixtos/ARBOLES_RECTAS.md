# Árboles con rectas compartidas de tres o más puntos

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado para ternas

Sea un matroide simple de rango tres con pesos enteros positivos en sus puntos. Sus puntos están cubiertos por las bolsas de un árbol finito con al menos dos nodos. Los nodos que contienen un punto dado forman un subárbol y cada recta de al menos tres puntos está contenida en alguna bolsa. Escribimos $S_e$ para la intersección de las bolsas de una arista $e$. En este primer enunciado $S_e$ consta de **tres puntos colineales**. En particular, no se exige que todas las intersecciones sean la misma terna.

Sea $m$ el peso mínimo global, $\sigma$ la masa máxima de las intersecciones y $K_Q$ el peso máximo en la bolsa $Q$.

**Teorema.** Supongamos que cada bolsa tiene a lo sumo tres pesos distintos, sus rectas de cuatro o más puntos están contenidas en su clase de peso mínimo y en esa clase hay tres puntos colineales. Si para cada bolsa
$$
 \sigma-m\le K_Q\le 6m-\sigma,
 \tag{1}
$$
el vector $h$ del dual de la expansión es una O-sucesión pura.

Se permite $\sigma$ hasta $7m/2$. Por ejemplo, las intersecciones pueden tener solo letras de peso $m$. En cada bolsa se admiten dos pesos adicionales propios de ella si su máximo está entre $2m$ y $3m$. El número de pesos distintos en la unión y el número de ramas de cada nodo quedan sin cota. Las rectas largas de la clase mínima son arbitrarias. Cuando las tres letras compartidas pesan $m$ la exigencia de una terna colineal mínima se cumple por la propia intersección.

El [lema R](PEGADOS_Y_DOMINANCIA.md) permite pegar dos pilas cuando una termina en una letra de la terna y la otra empieza en ella con los tres puntos de la terna. Aquí usaremos [Dos caras](DOS_CARAS_ARBOL.md) y las caras con parámetro de [Árboles sin privado](ARBOLES_SIN_PRIVADO.md). No se prescriben esas posiciones en las pilas locales. En particular, las intersecciones que se usan sucesivamente en una bifurcación pueden ser distintas.

## 2. Versión con intersecciones de tamaños variables

Permitimos ahora que cada intersección $R=S_e$ sea un conjunto de $k_R\ge2$ puntos de rango dos. En esta nota la palabra intersección siempre se refiere a una arista del árbol. Sean $\rho,\sigma$ las masas mínima y máxima de las intersecciones y $K_*=\min_Q K_Q$. En cada bolsa $Q$ denotamos por $\mu$ su peso mínimo, por $K=K_Q$ el máximo y por $t$ el mayor tamaño de sus intersecciones.

Conservamos las condiciones de tres pesos y de rectas largas en la clase mínima. Si $t=3$ pedimos que haya tres puntos colineales de peso $\mu$ en $Q$. Si $t\ge4$ ya hay $t$ puntos colineales de peso $\mu$, dados por una de las intersecciones. Si $t=2$ no se exige nada de la clase mínima.

Para cada intersección $R$ de $Q$, de masa $r$, pedimos
$$
 \sigma-\mu \le K \le k_R\mu+\rho-r.
 \tag{2}
$$
Para las intersecciones de dos puntos pedimos además que sus dos pesos no excedan $K_*$ y que en cada una de las dos bolsas haya un punto de peso máximo fuera de esa intersección.

**Teorema general de esta nota.** Bajo estas hipótesis se cumple la misma conclusión.

El primer enunciado se deduce de éste pues $\mu\ge m$ y $\rho\ge3m$. Igualmente, para intersecciones de un tamaño fijo $\ell\ge4$ bastan
$$
 \sigma-m\le K_Q\le2\ell m-\sigma
$$
y las hipótesis de tres pesos y de rectas largas. También se pueden mezclar, por ejemplo, ternas de pesos $m,m,m$ y pares de pesos $3m/2,3m/2$ con $m$ par si cada bolsa tiene mínimo $m$ y máximo $2m$.

Observemos las consecuencias de (2). Como $r\ge k_R\mu$,
$$
 \frac{\sigma}{2}\le K_*\le K\le \rho,
 \qquad \sigma-\rho\le K_* .
 \tag{3}
$$
Para $k_R\ge3$ se tiene $K\ge \sigma-\mu\ge2\mu$ y cada letra de $R$ pesa a lo sumo $r-2\mu<K$. Además $r-k_R\mu\le \rho-K\le\mu$. Así cada letra de $R$ pesa a lo sumo $2\mu$ y las demás juntas pesan al menos $2\mu$. En particular cada letra pesa a lo sumo $r/2\le K_*$. Hemos probado para **todas** las intersecciones que sus letras pesan a lo sumo $K_*$ y que en ambas bolsas existe un punto de peso máximo fuera de ellas.

## 3. Propiedades que se conservan

Enraizamos el árbol arbitrariamente. En un nodo de bolsa $Q$ trabajamos con $A$, unión de $Q$ y las ramas ya anexadas en ese nodo. Para cada intersección pendiente $R$ de $Q$, incluida la del padre si existe, mantenemos dos propiedades de un mismo certificado puro. Escribimos $D_A$ para la masa de $A$. Las palabras son listas de pesos individuales del complemento $A\setminus R$ y los cortes son sumas de prefijos, incluidos los extremos.

1. Hay una palabra $V_R$ cuya primera letra pesa $v\ge K_*$, tal que para cada punto $(x,y,z)$ del ideal hay un corte $q$ de esa palabra con
$$
 z<q\le D_A-y-1.
 \tag{4}
$$
2. Para cada $\tau\in[\rho,\sigma]$ hay una palabra $W_{R,\tau}$ tal que para cada punto del ideal hay un corte $q$ de esa palabra con
$$
 x<q+r-\tau\le D_A-y-1.
 \tag{5}
$$
Si $\tau>r$, hasta el primer corte de masa al menos $\tau-r$ inclusive, todas las letras de $W_{R,\tau}$ deben tener peso a lo sumo $v$. Ese corte debe existir.

Las propiedades (4) y (5) con $\tau=r$ son caras en el sentido de Dos caras, §2, porque $R$ tiene rango dos y su ideal es vacío. En particular fuerzan $z<D_A-r$ y $x<D_A-r$.

## 4. La bolsa sola

Usamos la construcción de [Tres pesos](TRES_PESOS_TODAS_LAS_TERNAS.md) en orden de pesos no decreciente $w_1,\ldots,w_n$. Para la clase inicial de $c$ letras de peso $\mu$ usamos el certificado dilatado de [D′, §4](../../continuacion-2026-11-27/informe.md) o el ideal vacío si su rango es menor que tres. Orientamos los espesores de las filas posteriores en $y$. Si hay dos pesos y hay al menos dos letras de peso mayor se puede dividir la clase mayor en dos de igual peso, conservando la clase mínima como clase inicial. La base acepta cualquier primera escalera de sueltas y parejas por [Extremos](EXTREMOS_TIPOS.md).

Para cada $R$ identificamos un punto de peso $K$ fuera de $R$ con la última posición, cambiando identidades entre letras de igual peso solo en la formación de las palabras de las caras. Sea $k=k_R$. Al leer las primeras $k$ letras de la lista de pesos emitimos $K$ como primera letra y retenemos esas $k$ letras. Continuamos leyendo hasta la penúltima posición. En cada paso retenemos los miembros de $R$ leídos y completamos $k$ con las más livianas entre las otras letras disponibles, emitiendo la sobrante. Al terminar se han retenido exactamente los puntos de $R$. La palabra emitida representa el complemento pedido.

Tras leer $p$ letras con $k\le p\le n-1$, la masa $b$ retenida está entre $k\mu$ y $r$. En efecto las retenidas que no pertenecen a $R$ son tantas como los miembros de $R$ aún no vistos y cada una pesa a lo sumo lo que cualquiera de éstos. Si $P$ es la masa leída y $q$ la emitida, por (2)
$$
 0\le k\mu-K-r+\rho
 \le P-(q+r-\tau)=b-K-r+\tau
 \le \sigma-K\le\mu .
 \tag{6}
$$
Usamos la misma palabra para $V_R$ con $\tau=r$ y para todos los $W_{R,\tau}$. En (5) la condición inicial vale porque $K\ge \sigma-\rho$.

En cada fila posterior a la base con escalera no vacía se han leído al menos $t$ letras. Para $t=2$ se requieren dos letras anteriores y para $t\ge3$ ya hay $t$ en la clase mínima. En la losa correspondiente se tiene $x,z<P-\mu$ e $y<D_Q-P$. El corte de (6) da (5) y da (4) con $\tau=r$.

Falta la base. Si no es vacía, sea $L$ la mayor cantidad de puntos en una recta de la clase mínima. Se tiene $L\ge t$, incluso cuando $t=2$. La construcción D′ usa exactamente $c-L$ pisos. Elegimos su altura en $y$ y luego dilatamos por $\mu$. Cada maximal de esta pieza, tras los traslados por todas las losas posteriores, satisface
$$
 x+1=(i+1)\mu,\quad
 z+1=(j+1)\mu,\quad
 y+1=D_Q-c\mu+(l+1)\mu ,
 \quad i+j+l=c-3,\quad l+1\le c-L .
$$
Para (5) tomamos $p=\max(t,i+2)$. Entonces
$$
 k\le p\le c-l-1\le n-1,
$$
pues $c-l-1=i+j+2\ge i+2$ y $c-l-1\ge L$. Las primeras $p$ letras pesan $\mu$ cada una. De (6) resulta
$$
 x+1\le(p-1)\mu\le q+r-\tau\le p\mu\le D_Q-y-1 .
$$
Para (4) se reemplaza $i$ por $j$ y se toma $\tau=r$. El argumento en los maximales basta por cierre hacia abajo. Si la bolsa tiene rango menor que tres las desigualdades sobre el ideal vacío son automáticas y las palabras se construyen igual.

## 5. Transporte de prefijos sin igualar las cardinalidades

Agregamos a $A$ una rama $B$ de un hijo, con intersección $S$ de masa $s$. La intersección real es exactamente la de las bolsas de esa arista, por conexión de los nodos que contienen un punto. Ninguna recta de tres o más puntos toca los dos lados exclusivos, pues debe estar entera en una bolsa. Escribimos
$$
 a=D_A-s,\qquad b=D_B-s,\qquad D=a+b+s .
$$
Ambos lados tienen masa exclusiva positiva por la existencia de máximos fuera del enlace. Usamos
$$
 U=W^A_{S,s},\qquad V=V^B_S,
$$
y denotamos por $v$ el peso de la primera letra de $V$. En particular $b\ge v\ge K_*$. El pegado de Dos caras, §§2–3, con palabras constantes en las franjas, da el certificado de la unión y conserva la pureza. Con $E$ el primer corte estrictamente posterior, el rectángulo central $x<a,z<b$ tiene altura $D-E_U(x)-E_V(z)$. Las otras dos piezas son las de $A$ y $B$ trasladadas en $b$ por $z$ y en $a$ por $x$ respectivamente.

Para cada intersección pendiente $R$ de $Q$ la propiedad (4) se transmite por concatenación $V\,V^A_R$, según Dos caras, §4. La primera letra de la nueva palabra tiene peso $v$.

Fijado $\tau$, construiremos (5). Partimos de $U$ e identificamos en ella las letras de $R\setminus S$. En la nueva lista se conservan, en su orden, las demás letras de $U$. Las de $R\setminus S$ se omiten. Intercalaremos letras de una segunda lista
$$
 L'=(S\setminus R)\ W^B_{S,\tau},
$$
donde la primera parte puede ir en cualquier orden. Así se obtiene exactamente el complemento de $R$ en la unión.

Recorremos los prefijos de $U$ incluyendo el vacío. Para el prefijo de masa $u$ sea $p$ la masa de sus letras omitidas. Al avanzar una posición en $U$ se copia su letra solo si no se omite. En cada prefijo, **incluido el vacío**, tomamos de $L'$ las letras necesarias para haber consumido el prefijo más corto de masa $l$ que satisfaga
$$
 l\ge p+\tau-r.
$$
Si el umbral es no positivo, el prefijo es vacío. Los umbrales son no decrecientes y el último vale
$$
 d_{R\setminus S}+\tau-r=d_{S\setminus R}+\tau-s ,
$$
donde $d$ indica masa. Por tanto, solo si $\tau>s$ se empieza a consumir $W^B_{S,\tau}$ en este recorrido. En ese caso basta su prefijo hasta el primer corte de masa al menos $\tau-s$, existente por hipótesis.

Durante el recorrido cada letra consumida de $L'$ tiene peso a lo sumo $v$, por §2 para las de $S\setminus R$ y por (5) en la rama $B$ para las demás. Al final se agrega todo lo que quede de $L'$. Las letras del primer prefijo exigido en (5) para la unión ya se tomaron en el paso vacío si $\tau>r$, y satisfacen la cota requerida.

Para cada prefijo de $U$ el corte nuevo $q=u-p+l$ disponible al completar ese paso cumple
$$
 0\le q+r-\tau-u=l-(p+\tau-r)\le v .
 \tag{7}
$$
Si el umbral es positivo, el exceso se acota por el último peso usado para alcanzarlo. Para umbral no positivo se usa $r-\tau\le\sigma-\rho\le v$. No hace falta que $R$ y $S$ tengan la misma cantidad de letras.

En el rectángulo central se toma $u=E_U(x)$. La cota superior en (7) basta porque $E_V(z)\ge v$. En la pieza trasladada de $A$, por su cara para $S$ también se tiene $x<a$ y $E_U(x)\le D_A-y-1$. Aquí (7) basta por $b\ge v$.

En la pieza de $B$ un punto de abscisa original $x'$ pasa a $x=a+x'$. Por (5) antes del traslado existe un corte $q'$ de $W^B_{S,\tau}$ con
$$
 x'<q'+s-\tau\le D_B-y-1 .
$$
Por tanto $q'>\tau-s$. Si se adelantaron letras de esa palabra, todo corte anterior al último adelantado era menor que $\tau-s$, y el último adelantado se puede usar al terminar de leer $U$. Si no se adelantaron letras, todos los cortes están disponibles tras completar $S\setminus R$. En ambos casos existe el corte de la nueva lista
$$
 q=a+s-r+q',\qquad q+r-\tau=a+q'+s-\tau .
$$
Sirve en el punto trasladado y prueba (5).

Conservamos así ambas propiedades para añadir los hijos en cualquier orden y entregar la rama al padre. La inducción desde las hojas termina en la raíz con un certificado puro de la serie deseada. $\square$

[Revisión independiente](REVISION_ARBOLES_RECTAS.md).
