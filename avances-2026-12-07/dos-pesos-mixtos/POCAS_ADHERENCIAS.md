# Umbral de peso igual al de la base con pocas adherencias por fila

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

Tomamos la geometría de [Varios dobles](VARIOS_DOBLES.md). El matroide simple de rango tres consta de $n\ge1$ puntos de peso común $w$ formando $Q$ y una lista no vacía de centros. Las rectas de al menos tres puntos que tocan ambos conjuntos son ternas, ninguna contiene tres centros y se permiten rectas arbitrarias en $Q$. Los pesos son enteros positivos. Los centros salvo el último se ordenan por peso no decreciente y pesan al menos $w$. El último tiene peso libre.

Sea $F_i$ el conjunto de centros anteriores en terna con el centro de la fila $i$ y un punto de $Q$. Escribimos $p_i$ para el número de ternas de ese centro con dos puntos de $Q$, y
$$
 h=\max_i |F_i|.
$$

**Teorema.** Si $h\le \sqrt n/4$, el vector $h$ del dual de la expansión es una O-sucesión pura. También sirve $h\le1$ sin condición en $n$.

Esto permite simultáneamente todas las $p_i$ compatibles con la geometría. No se exige coloración previa ni cota sobre el número de centros o su peso máximo. En [Marcas por discrepancia](MARCAS_POR_DISCREPANCIA.md) no se acota $h$ pero el umbral de pesos puede crecer. Aquí cada centro puede participar en hasta $n$ conjuntos $F_i$. Usaremos un conteo de coloraciones que solo necesita pocos conflictos obligatorios en algún vértice de cada subconjunto.

## 2. Restricciones suficientes

Para $h\le1$ basta un color en [Sitios unitarios](SITIOS_UNITARIOS.md). Supongamos $h\ge2$ y por tanto $n\ge16h^2\ge64$. Daremos a cada centro uno de los colores $1,\ldots,n-2$, como sitios entre $1,\ldots,n$. Llamamos densa a una fila con
$$
 2p_i>n-3h/2.
$$

Imponemos las siguientes prohibiciones. En cada una, las letras se refieren a centros distintos. Un patrón con parámetro $u$ prohíbe a la vez todos sus valores admisibles.

1. Para dos centros de un mismo $F_i$ denso se prohíbe el mismo color.
2. Para tres centros de un mismo $F_i$ se prohíben los tres del mismo color. También se prohíben tres del mismo color si dos están en $F_i$ y el otro en $F_{i-1}$.
3. Para cuatro centros de un mismo $F_i$ se prohíben los colores
$$
 (u,u,u+1,u+1),\qquad (u,u,u+1,u+2)
$$
en cualquier orden.

Veamos que esto basta. Cada sitio tiene a lo sumo dos activos en una fila y las densas no tienen dobles. La comparación de pesos de [Varios dobles, (2)](VARIOS_DOBLES.md) es automática. En efecto, si hay un doble en un sitio, cualquier activo de ese sitio en la fila anterior tiene que ser uno de sus dos centros. Su peso por tanto alcanza al menor de ellos.

Después de cada doble hay un vacío antes de otro doble o del final. Las dos posiciones siguientes existen. Si la primera es ocupada, tiene que ser simple y la segunda vacía por las prohibiciones de cuatro centros. Sean $k=|F_i|$ y $q$ la cantidad de dobles. Hay $n-k+q$ vacíos. Descontando un vacío por doble, quedan $n-k$ vacíos repartidos en $q+1$ partes. La suma de las partes divididas por dos y redondeadas hacia abajo, que es la capacidad de [Varios dobles, (1)](VARIOS_DOBLES.md), vale por lo menos
$$
 \left\lceil\frac{n-k-q-1}{2}\right\rceil
   =\left\lfloor\frac{n-k-q}{2}\right\rfloor .
$$
Para $q=0$ alcanza por $2p_i\le n-k$. Para $q>0$ la fila no es densa, de modo que $2p_i\le n-3h/2\le n-k-q$ por $q\le k/2$. Esto prueba la suficiencia.

## 3. Cantidad de prohibiciones

Cada centro pertenece a lo sumo a $n$ conjuntos $F_i$, porque sus ternas con otros centros no repiten marca de $Q$. Además $\sum_i p_i\le\binom n2$, porque no se repite un par de $Q$.

**Pares.** El grafo dado por las prohibiciones de dos letras tiene a lo sumo
$$
 \frac{n(n-1)}{n-3h/2}\binom h2
$$
aristas, por la cota sobre la cantidad de filas densas. En cada subconjunto no vacío de centros hay uno con grado inducido a lo sumo
$$
 D_2=h\sqrt{\frac{n(n-1)}{n-3h/2}}\le 1.03 h\sqrt n.                \tag{1}
$$
En efecto, con grado mínimo $d$ habría al menos $d+1$ vértices y $d(d+1)/2$ aristas. La última desigualdad usa $3h/(2n)\le3/64$ y $\sqrt{64/61}<1.03$.

**Tríos.** Para cada centro, la cantidad de prohibiciones de tres letras que lo contienen es a lo sumo
$$
 D_3=n\left(\binom{h-1}2+(h-1)h+\binom h2\right)
     =n(h-1)(2h-1).                                                \tag{2}
$$
Los sumandos son para la terna íntegra en una fila, para un miembro del par de la segunda fila frente al centro de la primera y para el centro de la primera frente al par de la segunda. Contar dos veces un mismo patrón solo aumenta la cota.

**Cuartetos.** Para cada conjunto de cuatro letras hay a lo sumo seis patrones del primer tipo y doce del segundo. De ahí la cota por centro
$$
 D_4=18n\binom{h-1}3\le 3nh^3.                                    \tag{3}
$$

## 4. Conteo por inducción

Sea $C(S)$ el número de coloraciones de un subconjunto de centros $S$ que respetan las prohibiciones cuyas letras están todas en $S$. En cada patrón de dos a cuatro letras, fijar el color de una sola determina a lo sumo una asignación de colores a todas las demás que realice ese patrón.

La inducción usará una cota para retirar **cualquier** letra. Antes apartaremos algunas que pueden tener demasiados conflictos por pares. Sea $d=\lceil D_2\rceil$. Tras $j$ retiros, si queda un centro de grado actual mayor que $d-j$ en el grafo de pares, se retira uno de ellos. No se pueden completar $d$ retiros porque se habrían borrado más de
$$
 d+(d-1)+\cdots+1=d(d+1)/2
$$
aristas distintas, y el grafo original tiene a lo sumo $D_2^2/2$. Al terminar con $j<d$ retiros, los centros restantes tienen grado máximo a lo sumo $d-j$.

Damos a los retirados los sitios privados $1,\ldots,j$ y a los demás solo les permitimos los colores $j+1,\ldots,n-2$. Ninguna prohibición con un centro retirado puede realizarse. En las de cuatro letras, el color repetido $u$ debe pertenecer al segundo intervalo y cualquier otro color del patrón es mayor.

En adelante $S$ recorre los subconjuntos de los centros restantes y $C(S)$ usa esa paleta reducida. Pongamos $\lambda=h\sqrt{2n}$. Por (1) a (3),
$$
 d+\lambda+\frac{D_3}{\lambda}+\frac{D_4}{\lambda^2}
 \le 1+(1.03+2\sqrt2)h\sqrt n
      -(3-1/h)\sqrt{n/2}+\frac32 h
 \le n-2.                                                         \tag{4}
$$
En la última cota $1.03+2\sqrt2<4$, $4h\sqrt n\le n$ y $(3-1/h)\sqrt{n/2}\ge(5/2)\sqrt8\,h\ge 7h$.

Probaremos por inducción simultánea que
$$
 C(S)\ge\lambda C(S\setminus\{x\})\qquad(x\in S).
$$
Para $S$ vacío no hay que probar nada y $C(\varnothing)=1$. Sea $S'=S\setminus\{x\}$. Hay $(n-2-j)C(S')$ extensiones antes de mirar las prohibiciones de $x$. Para cada patrón de $r$ letras que incluye a $x$ y está contenido en $S$, conservamos una de las otras letras y borramos las $r-2$ restantes de $S'$, obteniendo $S''$. Las extensiones que realizan el patrón son a lo sumo $C(S'')$ porque el color conservado determina todos los borrados y el de $x$. Por inducción aplicada $r-2$ veces,
$$
 C(S'')\le C(S')/\lambda^{r-2}.
$$
Sumando las pérdidas, aun si se solapan, queda
$$
 C(S)\ge C(S')\left(n-2-j-(d-j)-D_3/\lambda-D_4/\lambda^2\right)
       \ge\lambda C(S')
$$
por (4). Así existe una coloración de todos los centros restantes. Añadiendo los retirados y aplicando §2 y [Varios dobles](VARIOS_DOBLES.md) concluimos. $\square$

**Variante numérica.** El mismo argumento sirve si $h\ge2$, $n>3h/2$ y, con los valores exactos de $D_2,D_3,D_4$ anteriores, existe $\lambda>0$ tal que
$$
 \lceil D_2\rceil+\lambda+D_3/\lambda+D_4/\lambda^2\le n-2 .
$$
La particularización $n\ge16h^2$ evita optimizar ese parámetro.

[Revisión independiente](REVISION_POCAS_ADHERENCIAS.md).
