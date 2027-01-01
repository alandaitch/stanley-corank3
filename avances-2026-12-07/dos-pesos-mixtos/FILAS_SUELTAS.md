# Filas sueltas como conectores

19 de diciembre de 2026. Claude (Anthropic), IA, a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general de la conjetura.

## 1. Resultados

Sea $N$ un matroide simple de rango tres. Cada punto $p$ tiene un peso entero positivo $w(p)$. La expansión cambia cada punto $p$ por una clase paralela de $w(p)$ elementos. Sea $M$ el dual de la expansión. Decimos que **vale Stanley** para $(N,w)$ si el vector $h$ de $M$ es una O-sucesión pura. En todos los casos construimos un ideal de monomios en tres variables. Una *terna* es una recta de tres puntos. Las rectas de dos puntos no se mencionan.

**Teorema 1 (peso dominante).** Sea $A$ un conjunto de $a$ puntos de peso común $b$. Los otros $S$ puntos se llaman excepciones. Sus pesos son arbitrarios. Vale Stanley si se cumplen estas condiciones.

1. Toda recta con al menos dos puntos de $A$ tiene a lo sumo tres puntos.
2. En toda otra recta, la suma de los pesos sin contar los dos mayores es a lo sumo $b$.
3. $a\ge 6S+4$.

**Adenda para ternas.** Supongamos que toda recta tiene a lo sumo tres puntos. Entonces la condición 2 prohíbe las ternas con los tres pesos mayores que $b$. Las llamamos ternas *altas*. Se pueden admitir bajo una condición de orden. Ordenamos por peso no decreciente las excepciones de peso mayor que $b$. Los empates se rompen a elección. Pedimos que no haya dos seguidas que sean, ambas, último punto de una terna alta. Con 1, 3 y esta condición vale Stanley.

**Corolario 1.** Supongamos que toda recta tiene a lo sumo tres puntos y que $a\ge6S+4$. Vale Stanley si a lo sumo cuatro excepciones pesan más que $b$. En particular, vale si $b$ es el peso máximo.

Las excepciones livianas pueden tener pesos todos distintos. Su cantidad crece en proporción a $a$.

**Teorema 2 (puntos libres).** Un punto es *libre* si no pertenece a ninguna recta de tres puntos o más. Sea $N_0$ simple de rango tres con $S$ puntos y pesos cualesquiera.

1. Si las rectas de $N_0$ tienen a lo sumo tres puntos y $S\ge4$, basta agregar $\lfloor(S-4)/2\rfloor$ puntos libres para tener una pila anidada real en un eje. Sus pesos se pueden elegir entre los de $N_0$.
2. Si las rectas son cualesquiera, bastan $2(S-3)$ puntos libres de un peso común $c$. Se pide que $c$ no sea menor que ningún peso de $N_0$. Se pide además que, en cada recta, la suma de los pesos sin los dos mayores sea a lo sumo $c$.

El §2 define las pilas reales. El resultado es sobre la geometría ampliada. No decide Stanley para $N_0$.

**Teorema 3 (margen por punto).** Las rectas de $N$ tienen a lo sumo tres puntos. Sus puntos se reparten en clases $Q_1,\dots,Q_r$ de tamaños $m_i$. Todos los puntos de $Q_i$ pesan $g_i$, con $g_1\le\dots\le g_r$. Sea $T_i=Q_1\cup\dots\cup Q_i$. Para $x\in T_i$ sea $d_i(x)$ la cantidad de puntos de $Q_i\setminus\{x\}$ que comparten con $x$ una terna contenida en $T_i$. Vale Stanley si para todo $i$ y todo $x\in T_i$
$$
 d_i(x)=0\qquad\text{o bien}\qquad 3\,d_i(x)\le m_i-7 .
$$

No hay cota sobre la cantidad $r$ de clases. Tampoco hay un tamaño mínimo que dependa de $r$ ni una condición entre los pesos.

**Teorema 4 (filas pesadas aisladas).** Las rectas de $N$ tienen a lo sumo tres puntos. Sea $p_1,\dots,p_m$ un orden por peso no decreciente. La *fila* $k$ tiene una pareja $\{x,y\}$ por cada terna $\{x,y,p_k\}$ con $x,y$ anteriores a $p_k$. Una pareja de la fila $k$ es pesada si $w(x)+w(y)>w(p_{k-1})+1$. La fila $k$ es

- *liviana* si no tiene parejas pesadas,
- *simple* si tiene una sola pareja pesada y esa pareja contiene a $p_{k-1}$,
- *pesada* en los demás casos.

Supongamos que para cada fila pesada $k$ la fila $k-1$ es liviana o la fila $k-2$ no tiene parejas. Entonces hay una pila anidada real en un eje con ese orden de inserción.

**Corolario 2.** Las rectas de $N$ tienen a lo sumo tres puntos. Con el orden del Teorema 4, supongamos que entre tres puntos seguidos siempre hay uno que no es el último punto de ninguna terna. Entonces hay una pila anidada real en un eje.

## 2. Filas, serie y tres lemas

**Filas.** Insertamos los puntos uno por uno. La fila del centro $p$ tiene como letras los puntos ya insertados. Sus letras se ordenan en bloques. Un bloque de una letra es *suelto*. Una fila es *suelta* si todos sus bloques son sueltos. Los *cortes* son las sumas de los pesos de los prefijos de bloques. Incluyen el cero y el total. Sean $P$ y $V$ dos filas seguidas. Sea $g$ el peso del centro de $P$. En $V$ entra una letra nueva, de peso $g$. El paso es *lícito* si cada corte $c$ de $P$ tiene un corte de $V$ en $[c,c+g]$.

Una fila es *real* si sus bloques son las trazas no vacías, sobre los puntos ya insertados, de las rectas por su centro. Cuentan también las rectas de dos puntos. Una pila es *real* si todas sus filas lo son. Es *anidada* si todos sus pasos son lícitos.

**Ideal.** Si todos los pasos son lícitos, las filas dan un ideal de orden puro en tres variables. Su grado es $n-3$, donde $n$ es la masa total. Es la Proposición 1 de [Pares saturados por dobles, §2](PARES_SATURADOS_POR_DOBLES.md), con el Lema 1 de esa nota. Ese criterio no usa el tamaño de los bloques. Si las filas dan la serie de $N$, la cuenta del ideal por grados es $y^{n-3}\,T(1,1/y)$. Aquí $T$ es el polinomio de Tutte de la expansión de $N$. Esa cuenta es el vector $h$ del dual de la expansión. Por eso alcanza comparar $T(1,y)$.

**Serie.** Escribimos $[s]=1+y+\dots+y^{s-1}$. Para pesos $\beta_1,\dots,\beta_j$ de suma $\beta$ ponemos
$$
 U(\beta_1,\dots,\beta_j)=\frac{y^{\beta}-\sum_i y^{\beta_i}+j-1}{(y-1)^2},\qquad U(\beta_1,\beta_2)=[\beta_1][\beta_2].
$$
Por el [Lema 1 de RESULTADO](../../RESULTADO.md), $U$ es $T(1,y)$ del rango dos con esas clases. Abrir un bloque en la fila de un centro de peso $g$ suma $[g]\,U$ de las letras del bloque. Con todas las filas sueltas se obtiene la serie del uniforme ponderado. No depende del orden de inserción.

Sea $L$ una recta con puntos $q_1,\dots,q_j$ en el orden de inserción. En las filas reales, $L$ resta
$$
 \kappa(L)=\sum_{i=3}^{j}[w(q_i)]\,U\bigl(w(q_1),\dots,w(q_{i-1})\bigr).
$$
Por borrado y contracción, $\kappa(L)$ es $T(1,y)$ de la expansión del uniforme de rango tres sobre $L$. Por eso solo depende de los pesos de los puntos de $L$. No depende de su orden.

**Regla de pago.** Las filas dan la serie de $N$ si sus bloques de dos o más letras se reparten entre las rectas de esta manera. A cada recta $L$ le tocan los bloques que produce la inserción de puntos con los pesos de $L$ en **algún** orden. El bloque con los primeros $i-1$ pesos va en una fila cuyo centro tiene el peso número $i$. Para una terna de pesos $\alpha,\beta,\gamma$ alcanza una pareja de pesos $\beta,\gamma$ en la fila de un centro de peso $\alpha$. El centro puede ser cualquiera de los tres. Los nombres de los puntos no importan. Es la corrección por pareja de [pilas virtuales](../virtual-extension/APLICACION.md), extendida a rectas largas.

**Lema 1 (bloques chicos).** Si todo bloque de $V$ pesa a lo sumo $g+1$, el paso es lícito para cualquier $P$. En particular, lo es si $V$ es suelta y ninguna letra pesa más que $g$.

*Prueba.* El intervalo $[c,c+g]$ tiene $g+1$ enteros. Está entre el cero y el total de $V$. Dos cortes seguidos de $V$ distan a lo sumo $g+1$. Alguno cae en el intervalo. $\square$

**Lema 2 (mismo orden).** Supongamos que $V$ conserva el orden de las letras de $P$ e inserta la letra nueva $g$ en cualquier lugar. Supongamos además estas tres condiciones.

- En cada bloque de $V$ a la izquierda de $g$, las letras posteriores a la primera suman a lo sumo $g$.
- En cada bloque de $V$ a la derecha de $g$, las letras anteriores a la última suman a lo sumo $g$.
- El bloque de $g$ tiene a lo sumo dos letras.

Entonces el paso es lícito, sean cuales sean los bloques de $P$. En particular, lo es si $V$ es suelta, sin condición sobre los pesos.

*Prueba.* Un corte $c$ de $P$ es un borde entre letras. Si está a la izquierda de $g$, el mismo borde tiene masa $c$ en $V$. Si no es un corte de $V$, está dentro de un bloque, después de la primera letra. El final de ese bloque está en $[c,c+g]$. Si el borde está a la derecha de $g$, tiene masa $c+g$ en $V$. Si no es un corte, está antes de la última letra de su bloque. El comienzo de ese bloque está en $[c,c+g]$. Si el borde es el lugar de $g$, en $V$ hay bordes de masas $c$ y $c+g$ a los lados de $g$. Al menos uno es un corte, porque el bloque de $g$ tiene a lo sumo otra letra. Los extremos de una pareja que contiene a $g$ son cortes. $\square$

**Lema 3 (dos emparejamientos).** Sea $\Lambda$ un conjunto de letras de peso a lo sumo $g$. Sean $\mathcal M$ y $\mathcal M'$ dos emparejamientos en $\Lambda$. Hay filas $P$ y $V$ con las letras $\Lambda$, con parejas $\mathcal M$ y $\mathcal M'$ respectivamente, tales que cada corte $c$ de $P$ tiene un corte de $V$ en $[c,c+g]$. Lo mismo vale si $\mathcal M'$ es un emparejamiento en $\Lambda\cup\{g\}$ y $V$ contiene también la letra nueva $g$. En ese caso el último bloque de $V$ contiene a $g$.

*Prueba.* Es el argumento de [Reducción de pesos, §3](REDUCCION_PESOS.md) y de [Inducción arcoíris, §4](ARCOIRIS_INDUCCION.md). La unión de los emparejamientos se parte en caminos y ciclos pares. Concatenamos las componentes en el mismo orden en ambas filas. Cada componente sin $g$ pesa lo mismo en las dos.

En un camino las dos filas listan las letras en el orden del camino. Un corte de $P$ que no es corte de $V$ queda dentro de una pareja de $\mathcal M'$. El final de esa pareja está una letra más adelante.

Una pareja común se copia. En un ciclo de longitud $2l\ge4$ empezamos por una letra $z_1$ de peso mínimo. Recorremos $z_1,z_2,\dots,z_{2l}$ empezando por una arista de $\mathcal M$. En $P$ van $(z_1z_2)(z_3z_4)\cdots$. En $V$ van $(z_2z_3)(z_4z_5)\cdots(z_{2l}z_1)$. Después de $j<l$ parejas, la masa de $V$ supera a la de $P$ en $w(z_{2j+1})-w(z_1)$. Esa diferencia está entre $0$ y $g$.

La letra $g$ no está en $\mathcal M$. Por eso es un extremo de su camino. Ponemos ese camino al final, con $g$ en el último lugar. En $P$ va el mismo camino sin $g$. Vale el argumento de los caminos. El total de $P$ alcanza el total de $V$. $\square$

## 3. Prueba del Teorema 1

Sea $E$ el conjunto de las excepciones de peso a lo sumo $b$, con $s$ puntos. Sea $H$ el de las restantes, con $u$ puntos. Así $S=s+u$. Ordenamos $E$ y después $H$ por peso no decreciente. Las letras de $A$ son iguales entre sí. En cada fila elegimos qué letra de $A$ va en cada bloque.

**Bloques de una excepción $x$.** Sea $L$ una recta por $x$ con a lo sumo un punto de $A$. Reunimos las excepciones de $L$ anteriores a $x$. Agregamos una letra de $A$ si $L$ toca $A$. Si resultan al menos dos letras, forman un bloque $B$ de la fila de $x$. Rectas distintas usan excepciones distintas y les damos letras distintas de $A$. Esto equivale a insertar primero el punto de $A$ de cada recta. Por la regla de pago, quedan pagas todas las rectas con a lo sumo un punto de $A$.

Las letras de $B$, sin la mayor, suman a lo sumo $b$. En efecto, miremos los puntos $B\cup\{x\}$. Si $x\in E$, los dos mayores pesos son el de $x$ y el mayor de $B$, porque una letra de $A$ pesa al menos $w(x)$ y las demás a lo sumo $w(x)$. Si $x\in H$, ninguna letra de $B$ pesa más que $x$. En los dos casos, la suma pedida es la de $B\cup\{x\}$ sin sus dos mayores pesos. No supera a la misma cantidad calculada en $L$. La condición 2 la acota por $b$.

**Primera fase.** Usamos tres clases de filas.

- *De apertura.* Su centro está en $A$. Es suelta y conserva el orden de la fila anterior, con la letra nueva al final. El paso hacia ella es lícito por el Lema 2.
- *Preparada.* Su centro está en $A$. Es suelta. En su orden, las letras de cada bloque de la excepción siguiente están juntas, con la mayor primero. El paso hacia ella es lícito por el Lema 1 si el centro anterior pesa al menos lo que toda letra presente.
- *De excepción.* Sigue a una fila preparada. Conserva su orden, funde los bloques y pone al final la letra nueva de $A$. El paso hacia ella es lícito por el Lema 2, con $g=b$.

Para cada excepción de $E$, en orden, ponemos una fila de apertura, una preparada y la de la excepción. El centro anterior a la preparada está en $A$ y todas las letras pesan a lo sumo $b$. Terminado $E$, ponemos una fila de apertura. Para cada excepción de $H$, en orden, ponemos una fila preparada y la de la excepción. El centro anterior a la primera preparada está en $A$ y no hay letras de $H$. El centro anterior a las otras es la última letra de $H$ insertada, que es la de mayor peso. Al final ponemos una fila suelta con centro en $A$ y con el **orden maestro**
$$
 x_1\,A\,x_2\,A\cdots x_S\,A\;\;A\,A\cdots A .
$$
Aquí $x_1,\dots,x_S$ son las excepciones. El paso hacia ella es lícito por el Lema 1.

Se usaron $2s+1+u+1=2s+u+2$ centros de $A$. La excepción número $i$ tiene a lo sumo $i-1$ bloques. La letra nueva no participa de ellos. Las otras letras de $A$ en su fila son $2i-1$ si la excepción está en $E$. Son $2s+j$ si es la número $j$ de $H$, y entonces $i=s+j$. En los dos casos son al menos $i-1$.

**Segunda fase.** Los demás centros son los que faltan de $A$. Su fila tiene $t$ letras de $A$, con $2s+u+2\le t\le a-1$. Todas conservan el orden maestro y ponen la letra nueva en el extremo derecho. En cada fila podemos fusionar cualquier elección de parejas $(x_i,A)$, con la letra de $A$ que sigue a $x_i$. Podemos fusionar además cualquier cantidad de parejas $(A,A)$ disjuntas y contiguas en la cola de $t-S$ letras. Los pasos son lícitos por el Lema 2.

Sea $P_i$ la cantidad de ternas con $x_i$ y dos puntos de $A$. Sus pares de puntos de $A$ son disjuntos. Entonces $P_i\le a/2$. Sea $F$ la cantidad de ternas contenidas en $A$. Entonces $F\le a(a-1)/6$. Por la condición 1 no hay otras rectas sin pagar. Hay que usar $P_i$ filas con la pareja $(x_i,A)$ y un total de $F$ parejas $(A,A)$.

Las filas disponibles son $a-2s-u-2\ge a-2S-2\ge a/2$, porque $a\ge4S+4$. Alcanzan para cada $P_i$ por separado. Las parejas $(A,A)$ disponibles son
$$
 \sum_{t=2s+u+2}^{a-1}\Bigl\lfloor\frac{t-S}2\Bigr\rfloor
 =\sum_{j=s+2}^{a-1-S}\Bigl\lfloor\frac j2\Bigr\rfloor
 \ge\Bigl\lfloor\frac{(a-1-S)^2}4\Bigr\rfloor-\Bigl\lfloor\frac{(S+1)^2}4\Bigr\rfloor .
$$
La diferencia de los cuadrados es $a(a-2S-2)$. Los dos números elevados al cuadrado suman $a$. Si $a$ es par, tienen la misma paridad y la cota vale $a(a-2S-2)/4$. Es al menos $a(a-1)/6$ si y solo si $a\ge6S+4$. Si $a$ es impar, se pierde a lo sumo $1/4$ y $a\ge6S+5$. Basta
$$
 \frac{a(a-2S-2)}4-\frac14-\frac{a(a-1)}6=\frac{a(a-6S-4)-3}{12}\ge\frac{a-3}{12}\ge0 .
$$
Quedan pagas todas las rectas. $\square$

**Prueba de la adenda.** Sean $h_1,\dots,h_u$ las excepciones de $H$ en orden. Decimos que $h_j$ es *terminal* si es el último punto de una terna alta. Si $h_{j+1}$ es terminal, entonces $j\ge2$ y $h_j$ no lo es. En ese caso insertamos seguidos $h_j$ y $h_{j+1}$. Antes ponemos dos filas con centro en $A$. Así no cambia la cantidad de centros de $A$ usados. En las filas de $h_j$ y $h_{j+1}$ hay $2s+j+2$ letras de $A$. Hacen falta a lo sumo $s+j$.

Las demás excepciones se tratan como antes. Ninguna es el último punto de una terna alta. Entonces cada terna que se paga en su fila cumple la condición 2, y la cota de los bloques vale.

Aplicamos el Lema 3 con las letras presentes en la fila de $h_j$ y $g=w(h_j)$. Ninguna letra pesa más que $g$. Los emparejamientos son los de las filas de $h_j$ y $h_{j+1}$. Resulta lícito el paso entre esas dos filas. Las dos filas de $A$ anteriores son sueltas. Toman el orden de la fila de $h_j$ y omiten las letras que todavía no entraron. El paso hacia la primera es lícito por el Lema 1. El paso hacia la segunda es lícito por el Lema 2. Falta el paso hacia la fila de $h_j$, con ventana $b$. Como $h_j$ no es terminal, cada pareja de su fila tiene una letra de peso a lo sumo $b$. La ponemos en segundo lugar si la pareja está a la izquierda de la letra nueva. La ponemos en primer lugar si está a la derecha. El orden dentro de una pareja no cambia los cortes. Se aplica el Lema 2. La fila que sigue a la de $h_{j+1}$ es suelta y el Lema 1 da ese paso. La segunda fase no cambia. $\square$

**Prueba del Corolario 1.** Solo $h_3$ y $h_4$ pueden ser terminales. Si lo fueran los dos, habría dos ternas en cuatro puntos. Compartirían dos puntos. Es imposible. $\square$

## 4. Pruebas de los Teoremas 4 y 2

**Teorema 4.** Las filas son las reales. El paso de la fila $k-1$ a la fila $k$ tiene $g=w(p_{k-1})$. Ninguna letra de la fila $k$ pesa más.

*Filas asignadas.* La única pareja posible de la fila 3 contiene a $p_2$. Por eso toda fila pesada tiene $k\ge4$. Sea $k$ una fila pesada tal que la fila $k+1$ no es pesada o no existe. Elegimos las filas $k-1$ y $k$ con el Lema 3. Usamos las letras de la fila $k-1$ y los emparejamientos de las dos filas. Si la fila $k-1$ no es liviana, la fila $k-2$ no tiene parejas. Le damos el orden de la fila $k-1$ sin la letra $p_{k-2}$. El paso de $k-2$ a $k-1$ es lícito por el Lema 2.

Si $k-1$ y $k$ son pesadas, la fila $k-2$ no tiene parejas. Entonces no hay tres filas pesadas seguidas y cada fila pesada queda asignada. Ninguna fila recibe dos asignaciones. En efecto, sea $k'>k$ otra fila pesada cuya siguiente no es pesada o no existe. Entonces $k'\ge k+2$. Si $k'=k+2$, la fila $k$ tiene parejas. La hipótesis para $k'$ exige que la fila $k+1$ sea liviana. Solo se asignan por $k'$ las filas $k+1$ y $k+2$. Si $k'\ge k+3$, las filas asignadas por $k'$ son posteriores a $k$.

*Filas restantes.* Son livianas o simples. Ponemos sus bloques en cualquier orden, con el de la letra más nueva al final.

*Pasos.* Los pasos hacia filas livianas son lícitos por el Lema 1. Los pasos hacia filas asignadas que no son livianas ya están probados. Queda el paso hacia una fila simple $l$ no asignada. Su última pareja es $(x,p_{l-1})$ y los demás bloques pesan a lo sumo $g+1$, con $g=w(p_{l-1})$. El último bloque de la fila $l-1$ contiene a $p_{l-2}$. Esto vale por construcción si la fila $l-1$ no está asignada. Si está asignada, es la última de su asignación, porque la fila $l$ no está asignada. Entonces vale por el Lema 3. Sea $D$ la masa de la fila $l-1$. Como $w(x)\le w(p_{l-2})$, los cortes de la fila $l-1$ distintos de $D$ son a lo sumo $D-w(x)$. En la fila $l$, los bloques anteriores a la última pareja ocupan $[0,D-w(x)]$. Pesan a lo sumo $g+1$. Como en el Lema 1, cada corte $c\le D-w(x)$ tiene un corte en $[c,c+g]$. El corte $D$ usa el total. $\square$

**Corolario 2.** Sea $k$ una fila pesada. Las filas $k-2$, $k-1$ y $k$ no pueden tener todas alguna pareja. Entonces la fila $k-1$ no tiene parejas, y es liviana, o la fila $k-2$ no tiene parejas. $\square$

**Teorema 2, parte 1.** Ordenamos los puntos de $N_0$ por peso no decreciente. Insertamos un punto libre antes de $p_6,p_8,p_{10},\dots$. Su peso está entre los de sus vecinos en el orden. Son $\lfloor(S-4)/2\rfloor$ puntos. Los puntos libres, $p_1$ y $p_2$ no son último punto de ninguna terna. Los puntos $p_3$ y $p_4$ no pueden serlo los dos, porque dos ternas en cuatro puntos comparten dos puntos. Entre tres puntos seguidos del orden nuevo siempre hay un punto libre, o $p_2$, o los dos puntos $p_3$ y $p_4$. Se aplica el Corolario 2. $\square$

**Teorema 2, parte 2.** Insertamos los puntos de $N_0$ por peso no decreciente. Decimos que un punto *agrupa* si su fila real tiene un bloque de dos o más letras. Antes de cada punto que agrupa ponemos dos puntos libres de peso $c$. El primero tiene una fila de apertura. El segundo tiene una fila preparada para el punto que agrupa. El paso hacia ella es lícito por el Lema 1, porque el centro anterior pesa $c$. Sea $B$ un bloque del punto $x$ que agrupa, dentro de una recta $L$. Ninguna letra de $B$ pesa más que $x$. Los dos mayores pesos de $B\cup\{x\}$ son $w(x)$ y el mayor de $B$. Las demás letras de $B$ suman a lo sumo lo que suma $L$ sin sus dos mayores pesos. Esa suma es a lo sumo $c$. El Lema 2 da el paso hacia la fila de $x$. Los puntos que no agrupan tienen filas sueltas que conservan el orden. Todas las filas son reales.

Hay al menos tres puntos que no agrupan. Dos son $p_1$ y $p_2$. El tercero es el primer punto fuera de la recta $p_1p_2$. Todos los anteriores de $N_0$ están en esa recta, que no lo contiene. Quedan a lo sumo $S-3$ puntos que agrupan. $\square$

Después se pueden agregar al final más puntos libres de cualquier peso. Sus filas son sueltas, conservan el orden y el Lema 2 da los pasos. Es un caso del [Teorema E1](../../avances-2026-11-30/herramientas/RESULTADO_2.md).

## 5. Prueba del Teorema 3

Insertamos las clases en orden. Fijamos la clase $i$. Escribimos $m=m_i$, $g=g_i$ y $T=T_{i-1}$, con $T_0=\varnothing$. Las letras de $T$ pesan a lo sumo $g$. La última fila de la clase anterior tiene un centro de peso al menos el de toda letra de $T$. La primera fila de la clase es suelta. El paso hacia ella es lícito por el Lema 1.

Si ninguna terna contenida en $T_i$ toca $Q_i$, todas las filas de la clase son sueltas. En otro caso sea $d$ el máximo de $d_i$. Se cumple $1\le d\le(m-7)/3$ y $m\ge10$.

**Cuentas.** Sea $F$ la cantidad de ternas contenidas en $Q_i$. Para $x\in T$ sea $P_x$ la cantidad de ternas con $x$ y dos puntos de $Q_i$. Sea $G$ el grafo simple sobre $T$ que une $x$ con $y$ si alguna terna contiene a $x$, a $y$ y a un punto de $Q_i$. Entonces $d_i(x)=\deg_G(x)+2P_x$ para $x\in T$. Al sumar $d_i$ sobre $Q_i$ se obtiene
$$
 6F+2\sum_xP_x\le md .
$$
Hay que poner en las filas de la clase una pareja por arista de $G$, $P_x$ parejas de $x$ con una letra de $Q_i$ y $F$ parejas de dos letras de $Q_i$.

**Primera mitad.** Sea $R=\lceil m/2\rceil$. En las primeras $R$ filas las letras de $T$ van a la izquierda, sueltas y en un orden fijo. Las letras de $Q_i$ van a la derecha. La nueva entra al final. Se fusionan parejas contiguas de letras de $Q_i$. Los pasos son lícitos por el Lema 2. Caben $\lfloor(R-1)^2/4\rfloor\ge m(m-4)/16$ parejas. Alcanzan, porque $F\le md/6\le m(m-7)/18$.

**Segunda mitad.** Quedan $f=\lfloor m/2\rfloor$ filas, numeradas $0,\dots,f-1$. Las $R$ letras de $Q_i$ ya insertadas se llaman *reservadas*. En el *tramo* izquierdo van las letras de $T$ y las reservadas. A la derecha van las demás letras de $Q_i$, sueltas. La nueva entra al final. Las filas de número múltiplo de tres son sueltas. Las otras se llaman *ocupadas*. Son $K=\lfloor2f/3\rfloor$. Como $f\ge(m-1)/2$,
$$
 K\ge\frac{2f-2}3\ge\frac{m-3}3\ge d+1 .
$$

Agregamos a $G$ un total de $P_x$ aristas *colgantes* en cada $x$, cada una hacia un vértice nuevo. El grafo resultante es simple y tiene grado máximo a lo sumo $d$. Por el teorema de Vizing tiene un coloreo propio de aristas con $K$ colores. Entre esos coloreos elegimos uno que minimice la suma de los cuadrados de las cantidades $n_c$ de colgantes de cada color $c$. Entonces dos cantidades $n_c$ difieren en a lo sumo dos. En efecto, supongamos $n_c\ge n_{c'}+3$. Las componentes formadas por los colores $c$ y $c'$ son caminos y ciclos. Una colgante es siempre la arista final de un camino. Cada componente tiene entonces a lo sumo dos colgantes. Alguna tiene más colgantes de color $c$ que de $c'$. La diferencia es uno o dos. Al intercambiar los colores en esa componente baja la suma de los cuadrados. Es una contradicción.

Por lo tanto
$$
 n_c\le\frac{\sum_xP_x}K+2\le\frac{m\,(m-7)}{6}\cdot\frac3{m-3}+2=\frac m2-\frac{2m}{m-3}+2<\frac m2\le R .
$$
Asignamos a cada fila ocupada un color. Las aristas de $G$ de ese color son parejas de letras de $T$. Cada colgante en $x$ se vuelve una pareja de $x$ con una letra reservada. Dentro de un color usamos letras reservadas distintas. Alcanzan por la cota anterior. Cada color da un emparejamiento del tramo.

Las filas ocupadas vienen en grupos de dos seguidas. El último grupo puede tener una sola. El Lema 3 da los tramos de las dos filas de un grupo. A la derecha del tramo los cortes se conservan. La fila suelta anterior al grupo usa el orden del tramo de la primera fila del grupo. El paso hacia el grupo es lícito por el Lema 2. El paso hacia cada fila suelta es lícito por el Lema 1.

Quedan pagas todas las ternas de $T_i$ que tocan $Q_i$. Al terminar las clases quedan pagas todas. $\square$

## 6. Antecedentes y alcance

- [Reducción de pesos](REDUCCION_PESOS.md) usa una columna sin fusiones después de cada dos emparejamientos de una misma clase. Sus ternas mixtas tienen un solo punto en la clase mayor. El Teorema 3 admite también ternas con dos puntos en esa clase. Cambia la hipótesis sobre emparejamientos por una cota de grado.
- [Reservas por tramos](RESERVAS_POR_TRAMOS.md) admite todos los tipos con un margen promedio. Pide una cantidad fija de clases y tamaños grandes. [Todos los tipos](TODOS_LOS_TIPOS.md) quita el margen con las mismas restricciones. [Las dos primeras clases](DOS_PRIMERAS.md) pueden ser chicas. El Teorema 3 pide más margen, pero no limita la cantidad de clases.
- [Cuatro excepciones](CUATRO_SECANTES_LIVIANAS.md) cubre, con rectas de hasta tres puntos, cuatro excepciones de pesos libres en todo tamaño. El Teorema 1 admite muchas más excepciones. A cambio pide $a\ge6S+4$ y limita las ternas altas.
- [Centros separadores](CENTROS_SEPARADORES.md) intercala letras de peso común en cada fila. Admite ternas con un centro y dos puntos de los demás. El Teorema 1 intercala **centros** de peso común en el orden de inserción.
- [Dos palabras sin parejas](DOS_SUELTAS.md) prueba que dos palabras sin parejas unen dos disposiciones cualesquiera. Muestra también, en el modelo de un lado, que una sola no siempre alcanza. Con pesos fijos alcanza una.
- [Ampliación real](AMPLIACION_REAL.md) agrega una cantidad cuadrática de puntos en el caso de ternas. Su geometría no depende de los pesos. El Teorema 2 agrega puntos libres en cantidad lineal. Sus pesos dependen de los de $N_0$.
- [Inducción arcoíris](ARCOIRIS_INDUCCION.md), en su corolario, es el caso del Teorema 4 sin filas pesadas.

No afirmamos que el umbral $6S+4$ sea óptimo. Si algún $P_i$ es cero, no hace falta reservar una letra de $A$ para $x_i$ en la segunda fase. La [revisión](REVISION_FILAS_SUELTAS.md) da así ejemplos con $S=1$ y $a=9$, con $S=2$ y $a=15$, y con $S=3$ y $a=21$. La exclusión de ternas altas tiene otro carácter. La fila siguiente a la de un punto de $A$ tiene ventana $b$. Los Lemas 1 y 2 no permiten fundir ahí dos letras más pesadas que $b$.

Con pesos todos distintos, el Teorema 3 solo cubre geometrías sin ternas y el Teorema 1 no se aplica. Queda abierto el caso de muchas filas pesadas seguidas. El caso general sigue abierto.

## 7. Control

[control_filas_sueltas.py](control_filas_sueltas.py) construye las pilas de los cuatro teoremas según estas pruebas. Comprueba cada ventana por la definición. Compara la serie de las filas con $T(1,y)$ calculada por rectas. En los casos chicos arma el ideal completo y revisa cierre, pureza y grados. El Teorema 1 se prueba también en el umbral exacto. El [registro](control_filas_sueltas.log) da las cantidades. Es un control finito. Las pruebas están en las secciones 2 a 5.

Una [revisión independiente](REVISION_FILAS_SUELTAS.md), también de una IA, rehízo las pruebas a mano y escribió [otro programa](rev_filas_sueltas.py) sin leer el nuestro. No encontró errores. Sus observaciones de redacción y sus dos mejoras del Teorema 2 están incorporadas. Una segunda lectura revisó esos cambios. Después corregimos las cuatro frases que señala su §7. El control usa las cuentas nuevas del Teorema 2.

```bash
python3 -B control_filas_sueltas.py
```
