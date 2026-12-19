# Sitios compartidos por muchos centros y una cota logarítmica con holgura

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Criterio de capacidades

Tomamos los datos de [Marcas por discrepancia](MARCAS_POR_DISCREPANCIA.md), en adelante MD. La base $Q$ tiene $n$ puntos de peso $w$. Cada fila de centro $a$ tiene un conjunto $F_a$ de centros anteriores a los que se adhiere una unidad por arista. Se mantienen el orden por peso de centros con último libre y todas las hipótesis geométricas. Sea $h=\max_a|F_a|\ge1$ y sea $d$ la frecuencia máxima de un centro en estos conjuntos.

Repartamos los centros entre $m$ sitios de capacidades positivas enteras $b_1,\ldots,b_m$, con suma $n$. Cada centro tiene un solo sitio para toda la construcción. Llamamos válido al reparto si
$$
 |F_a\cap T_j|\le b_j\qquad\text{para toda fila }a\text{ y sitio }j,
$$
donde $T_j$ reúne los centros de ese sitio. No hay cota sobre $|T_j|$.

**Teorema.** Si hay reparto válido y los centros salvo el último pesan al menos
$$
 w(1+\max_j b_j), \tag{1}
$$
el vector $h$ del dual de la expansión es una O-sucesión pura.

**Corolario.** Basta $2w$ para todos esos centros cuando el grafo que une a los elementos de cada $F_a$ dos a dos admite una coloración con $n$ colores. En particular basta $n\ge 1+d(h-1)$. Si $0<\epsilon\le1$ y $h\le(1-\epsilon)n$, hay un umbral de pesos de orden
$$
 O\!\left(w\epsilon^{-2}\log(n+1)\right)
$$
independiente del número total de centros, con constante absoluta y sin hipótesis de coloración. Se da la fórmula en §3.

[Sitios superiores](SITIOS_SUPERIORES.md) asigna a cada superior que se debe usar más adelante un lugar propio con letras disponibles de la base. Aquí la base tiene un solo peso y se comparten los lugares. Incluso cuando las aristas dejan casi todas las unidades restantes en parejas se puede usar el criterio.

## 2. Prueba del teorema

Usamos como orden auxiliar los sitios en sucesión y dentro de cada uno un orden fijo arbitrario. Para preparar la fila de $a$, asignamos a cada sitio $b_j$ unidades de base. Las adherencias de $F_a$ en el sitio usan una unidad cada una. Las demás unidades del sitio forman una lista de posiciones libres. Concatenamos estas listas en orden de sitios. Si se deben representar $p$ parejas ordinarias, usamos las primeras $2p$ posiciones libres reunidas de dos en dos y las restantes de a una. Alcanzan por disjunción de las parejas en la fila real.

Cuando una pareja usa dos sitios se escribe completa en el segundo. Por tanto, en cualquier frontera se ha escrito exactamente la cantidad de unidades asignada a los sitios iniciales, salvo a lo sumo **una** posición ya contada que se escribe después. En cada sitio se ponen los centros presentes en su orden, con sus unidades adheridas, y las partes exclusivamente ordinarias del sitio en cualquier posición sin romper bloques. El inventario de cada fila es el de la geometría real.

Fijemos el sitio $j$ y sea $C=\sum_{k<j}b_k$. En toda fila cada corte dentro del sitio o en sus extremos ha contado entre $C-1$ y $C+b_j$ unidades. Si se invierten las palabras y el orden de los sitios, redefiniendo $C$ con los sitios ahora anteriores, los límites son $C$ y $C+b_j+1$. En ambos casos hay un mismo intervalo de longitud $b_j+1$ para todas las filas en esa orientación.

En una transición, consideremos el bloque de un centro $p$ con unidad adherida en ese sitio. Usemos las letras $P,P',c,c',g$ de MD, §2, invirtiendo si $g$ precede a $p$. Los números $c,c+1$ están en el intervalo indicado. Si $P'<P$ el corte antiguo omite un centro anterior a $p$ y por tanto está en el mismo sitio o antes. Luego $c'$ no supera el extremo superior del intervalo. Si $P'>P$ el corte antiguo ha pasado la posición de $p$, incluso si $p=g$ y cuenta para ello un centro posterior. Por tanto $c'$ alcanza al menos el extremo inferior. Las desigualdades de MD, §2, se satisfacen con $L=1+\max_j b_j$. La igualdad $P'=P$ usa solo la integralidad de los recuentos. Esto prueba las ventanas. La entrada y el pegado son los de MD. $\square$

## 3. Dos repartos explícitos o de existencia

Con una coloración por $n$ colores se toman $n$ sitios de capacidad uno. Cada fila usa a lo sumo una adherencia por sitio y resulta (1) con $2w$. El grafo de conflictos tiene grado máximo a lo sumo $d(h-1)$, luego sirve la cota del corolario por coloración voraz.

Para la cota con holgura, sea $D=h(d-1)$ y definamos
$$
 b=\left\lceil\frac{2}{\epsilon^2}\log\!\big(4n(D+1)\big)\right\rceil .
$$
Basta peso **$2bw$** salvo en el último centro. Si $n<b$ tomamos un sitio de capacidad $n$. El reparto ya es válido y $1+n\le 2b$. Supongamos $n\ge b$ en lo que sigue. Entonces, usamos $\lfloor n/b\rfloor$ sitios de capacidad $b$, agregando el resto al último. Entonces
$$
 b\le b_j\le 2b-1.
$$

Elegimos independientemente para cada centro el sitio $j$ con probabilidad $b_j/n$. En una fila la cantidad $X$ de adherencias en un sitio concreto es binomial de media $\mu\le (1-\epsilon)b_j$. Para $\mu>0$, mediante Markov con $\lambda=\log(b_j/\mu)$ y
$$
 \mathbb E\exp(\lambda X)\le\exp\!\big(\mu(e^\lambda-1)\big)
$$
se obtiene
$$
 \Pr(X\ge b_j)
 \le\exp\!\big(b_j-\mu-b_j\log(b_j/\mu)\big)
 \le\exp(-\epsilon^2 b_j/2).
$$
En efecto, poniendo $u=1-\mu/b_j$, se usa $u+\log(1-u)\le-u^2/2$ por integración o derivación. Para $\mu=0$ la probabilidad es cero.

El suceso de exceder alguna capacidad en una fila tiene por tanto probabilidad a lo sumo $n\exp(-\epsilon^2 b/2)\le1/(4(D+1))$. El mismo lema local de MD, §4, se aplica porque solo intervienen los centros de $F_a$. Existe un reparto válido. La cota de pesos se sigue de (1) y el orden asintótico del corolario usa $h,d\le n$. $\square$

[Revisión independiente](REVISION_SITIOS_COMPARTIDOS.md).
