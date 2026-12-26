# Revisión de Umbral de peso igual al de la base con pocas adherencias por fila

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

## Ronda 1. Condiciones suficientes

Dictamen favorable para [Pocas adherencias](POCAS_ADHERENCIAS.md), incluidas la variante numérica y la aplicación de [Varios dobles](VARIOS_DOBLES.md). Revisión en papel sin consultar programas ni registros del autor.

Con $h\le1$ basta un sitio para todos los centros, dejando los demás disponibles para unidades ordinarias. En la construcción principal con $h\ge2$ se tiene $n\ge16h^2$. Al limitar los colores a $1,\ldots,n-2$ quedan siempre dos posiciones a la derecha de cada doble. El patrón $(u,u,u+1,u+1)$ impide que el siguiente sitio también sea doble. Si ese sitio está ocupado, el patrón $(u,u,u+1,u+2)$ impide toda ocupación en el posterior. Esto funciona igualmente si el sitio posterior ya queda fuera de la paleta o si para formar el segundo patrón se toma solo un miembro de otro doble. En particular se dispone del vacío requerido entre dobles y tras el último.

La prohibición de tres activos iguales limita cada sitio a dos por fila. La prohibición con dos activos de una fila y uno de la previa se refiere a centros distintos. Todo activo viejo que aún esté en el sitio de un doble nuevo coincide entonces con uno de sus miembros y su peso alcanza al menor peso activo nuevo, como exige Varios dobles.

Para $k$ activos y $q$ dobles hay $n-k+q$ vacíos. Se descuentan $q$ vacíos, uno por tramo posterior a un doble. Los $n-k$ restantes se reparten en $q+1$ tramos y la suma de las mitades redondeadas hacia abajo es al menos $\lceil(n-k-q-1)/2\rceil=\lfloor(n-k-q)/2\rfloor$. Con $q=0$ la disjunción de las parejas de la fila ya garantiza capacidad. Si $q>0$ la fila no es densa y $k+q\le3h/2$, por lo que $2p_i\le n-k-q$. La elección de colores basta para todos los inventarios.

## Ronda 2. Prohibiciones y centros apartados

Hay a lo sumo $\binom n2$ parejas ordinarias entre todas las filas por unicidad del par de $Q$. Cada centro interviene a lo sumo en $n$ conjuntos $F_i$ porque cada arista que lo usa necesita un punto distinto de $Q$. La cantidad de filas densas no supera $n(n-1)/(n-3h/2)$. Multiplicando por $\binom h2$ se acota el número de aristas del grafo de prohibiciones de dos letras por $D_2^2/2$.

Para los tríos conté por separado los casos en que el centro fijado está en una terna de la misma fila, en el par de la fila posterior o actuando solo desde la previa. Por aparición hay como máximo $\binom{h-1}{2}$, $(h-1)h$ y $\binom h2$ elecciones, respectivamente, que suman $(h-1)(2h-1)$. Los solapamientos solo reducen el número real. Para cada cuarteto se eligen los dos centros de color $u$ de seis maneras y, en el segundo patrón, el orden de los otros dos de dos maneras más. Resultan seis y doce asignaciones relativas. Cada una se cuenta como patrón separado, sin multiplicar por los valores de $u$. Así $D_4=18n\binom{h-1}{3}$ sirve también cuando $h=2,3$ y no hay cuartetos.

El retiro usa más que una cota de grado mínimo. En cada paso, las aristas que se borran del grafo actual son distintas de las borradas antes. Si se completaran $d=\lceil D_2\rceil$ pasos se borrarían más de $d(d+1)/2\ge D_2^2/2$ aristas. Por tanto el procedimiento se detiene tras $j<d$ retiros y queda grado máximo a lo sumo $d-j$. Los colores privados son los **menores** y no se repiten. Ningún par ni trío monocromático los puede usar. En todo cuarteto prohibido el color mínimo se repite, por lo que la presencia de al menos un privado impide el patrón, incluidos los casos con varios privados. La posición elegida para el intervalo de colores privados es esencial para esta deducción.

## Ronda 3. Conteo y constantes

En un patrón con sus asignaciones relativas ya fijadas, conocer el color de cualquiera de sus letras determina el valor de $u$, si existe, y el resto de los colores. Al contar extensiones defectuosas de una coloración de $S'$, para cada patrón se conserva una letra fija suya distinta de $x$. La restricción a $S''$ es válida y determina de manera única los $r-2$ colores borrados y el de $x$. Por ello el conteo defectuoso es a lo sumo $C(S'')$. La hipótesis inductiva para todos los subconjuntos menores permite borrar exactamente esas $r-2$ letras en cualquier orden. Para pares no se borra ninguna. El grado máximo del grafo restante vale uniformemente en sus subconjuntos. La resta de las cotas de pérdidas deja el factor $n-2-d-D_3/\lambda-D_4/\lambda^2$, independiente de $j$. Esto verifica la inducción desde $C(\varnothing)=1$.

Con $\lambda=h\sqrt{2n}$ se tiene
$$
 \lambda+D_3/\lambda=2\sqrt2 h\sqrt n-(3-1/h)\sqrt{n/2},
 \qquad D_4/\lambda^2\le3h/2.
$$
La hipótesis $n\ge16h^2$ da $3h/(2n)\le3/64$, luego $d\le1+1.03h\sqrt n$. El término restado alcanza $7h$, y $1.03+2\sqrt2<4$. La suma de las pérdidas y $\lambda$ es a lo sumo $1+n-7h+3h/2\le n-2$, incluso en $h=2,n=64$. Con las expresiones exactas no se necesita esta última estimación. La variante pide un denominador positivo y directamente la desigualdad que hace funcionar la inducción. No encontré objeciones.
