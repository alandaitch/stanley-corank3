# Árboles de bolsas con intersecciones en pares de masas distintas

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Teorema

Sea un árbol finito con una bolsa de al menos cuatro puntos en cada nodo. Las bolsas cubren un matroide simple de rango tres, los nodos que contienen un punto dado forman un subárbol y las dos bolsas de cada arista se cortan en un par de puntos. Cada recta de tres puntos o más está contenida en alguna bolsa. No pedimos que los pares incidentes en una bolsa sean disjuntos ni que tengan las mismas masas.

Los pesos son enteros positivos. Fijamos $m\le M$ y un peso $K$ tales que
$$
 2M-m\le K\le 2m. \tag{1}
$$
Cada bolsa tiene un punto distinguido de peso $K$ que no pertenece a ninguna otra bolsa. Todos los puntos no distinguidos pesan entre $m$ y $M$.

**Teorema.** Basta que en cada bolsa los pesos de los puntos no distinguidos tomen a lo sumo dos valores y que toda recta de cuatro o más puntos de la bolsa esté contenida en su clase de peso mínimo. Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

No hay cota sobre el grado del árbol ni sobre el tamaño de las bolsas. Los dos valores pueden cambiar de una bolsa a otra. Por ejemplo, tomemos $m=2d,M=3d,K=4d$ con $d$ arbitrariamente grande. Cada bolsa interior puede usar un par de una sola masa por punto para la intersección con su padre y otros pares de un peso distinto por punto para los enlaces con sus hijos. En una misma bolsa también se pueden usar pares mixtos y pares de letras de igual peso, respetando las intersecciones indicadas. La cantidad de pesos diferentes en el árbol no está acotada.

**Versión con pilas locales.** En lugar de la hipótesis de dos valores y rectas de la clase mínima basta tener en cada bolsa una pila real o virtual como las de [Bolsas sin cota, §2](BOLSAS_SIN_COTA.md), con letras en orden no decreciente de peso y el punto distinguido al final. Se admite el tramo inicial monocromo dilatado de esa referencia. No hay que empezar por un par dado.

El teorema se sigue de esta versión. En efecto, con dos valores distintos por debajo de $K$ usamos [Tres pesos](TRES_PESOS_TODAS_LAS_TERNAS.md). En esa nota el orden por clases es no decreciente y la clase de peso $K$ consta aquí de un punto. Con un solo valor entre los no distinguidos se usa la dilatación de [D′](../../continuacion-2026-11-27/informe.md) en ellos y la fila del punto distinguido como en [Extremos](EXTREMOS_TIPOS.md). Si todos los pesos son iguales se puede usar directamente D′ en la bolsa entera. En rango menor que tres se toma el ideal vacío.

El [lema V](PEGADOS_Y_DOMINANCIA.md) concatena pilas sobre un punto común y la regla de [Dos caras](DOS_CARAS_ARBOL.md) permite conservar las caras de los dos extremos de una cadena. Para un árbol se deben mantener disponibles las intersecciones con varias ramas pendientes. Aquí se consigue permitiendo una familia de palabras para cada par, con un desplazamiento numérico en el criterio de proyección.

## 2. Dos propiedades del certificado de una rama

Elegimos cualquier raíz. En un nodo construiremos el ideal de su bolsa junto con las ramas ya pegadas de sus hijos. Llamemos $D$ a la masa de esta unión. Para cada par $R$ de la bolsa del nodo que corresponda a una arista aún sin pegar, incluida la del padre si existe, sean $r$ su masa y $G$ el certificado de la unión construida hasta ese momento. Usamos las coordenadas $x,y,z$, con altura $y$ como en Dos caras. Mantendremos las siguientes propiedades.

1. Existe una palabra $V_R$ con los pesos individuales de la unión fuera de $R$, empezando con peso $K$, tal que en cada punto de $G$ hay un corte $q$ de esa palabra con
$$
 z<q\le D-y-1. \tag{2}
$$
2. Para cada $\tau$ entre $2m$ y $2M$ existe una palabra $W_{R,\tau}$ con los mismos pesos individuales fuera de $R$, tal que en cada punto de $G$ hay un corte $q$ de esa palabra con
$$
 x<q+r-\tau\le D-y-1. \tag{3}
$$

Las palabras pueden depender de $R$ y del desplazamiento. Los cortes pueden depender además del punto del ideal. Se admiten los cortes inicial y final. En (3) con $\tau=r$ y en (2) se tienen exactamente las caras de Dos caras respecto de $x,z$ para el par $R$, pues la pieza final para ese par es vacía.

## 3. Prueba en una bolsa

Ponemos los espesores en $y$. Sean $w_1\le\cdots\le w_{n-1}$ los pesos no distinguidos y $w_n=K$. Como en Bolsas sin cota, escribimos $P_j=\sum_{i<j}w_i$ y $u=w_1$. Para (3) basta que en cada $j$ entre 3 y $n$ haya un corte con
$$
 0\le P_j-q-(r-\tau)\le u. \tag{4}
$$
En efecto, en la fila $j$ se tiene $x<P_j-u$ e $y<D-P_j$. La misma prueba vale para $z$ con $\tau=r$. En el tramo inicial monocromo dilatado, para cada maximal con $x=(a+1)u-1$ se usa $j=a+3$ como en Bolsas sin cota, §2. Se obtiene $x<P_j-u$ e $y<D-P_j$, también en ese caso. Para $z$ se intercambian los ejes.

Fijemos $R$ y pongamos $d=r-\tau$. Leeremos las $n-1$ letras no distinguidas en su orden. Cada letra emitida se añade al final de la palabra. Tras leer $j-1$ letras, el corte $q$ de la palabra emitida hasta entonces debe satisfacer (4). Se tiene $|d|\le2(M-m)\le m$, por (1).

**Caso $d\le0$.** Al leer las dos primeras letras las retenemos y emitimos en su lugar el punto de peso $K$. Después, cada vez que llega otra letra, entre ella y las dos retenidas conservamos los miembros de $R$ que ya llegaron y completamos hasta dos retenidas con las de menor peso. Se emite la que sobra. Nunca se pierde un miembro de $R$. La masa $b$ de las dos retenidas está entre $2m$ y $r$. Para la cota superior, los miembros de $R$ que faltan todavía no han llegado y pesan al menos lo que los reemplaza, por el orden de lectura. El déficit de (4) es
$$
 b-K-d\ge2m-K\ge0,\qquad
 b-K-d\le r-K-d=\tau-K\le 2M-K\le m .
$$
Al final quedan retenidos exactamente los dos miembros de $R$. Se emite una sola vez cada letra del complemento. Para $d=0$ este mismo orden, empezando por $K$, prueba también (2).

**Caso $d>0$.** Llamemos $v$ al peso del primer miembro de $R$ en el orden de lectura. Hasta llegar a él retenemos la primera letra de peso $u$ y emitimos las demás. Mientras solo se retiene esa letra el déficit es $u-d\in[0,u]$.

- Si $v\le u+d$, al recibir ese miembro de $R$ lo retenemos en vez de la primera letra, emitiendo la primera. Si es él mismo la primera letra, solo se lo retiene. Emitimos las siguientes hasta el segundo miembro de $R$. En el tramo con una letra retenida de peso $v$ el déficit es $v-d\in[0,u]$. Al llegar el segundo miembro se lo retiene y se emite el punto distinguido.
- Si $v>u+d$, la primera letra no pertenece a $R$. Al llegar el primer miembro de $R$ se retienen ambos y se emite el punto distinguido. Hasta la llegada del segundo miembro se emiten las letras siguientes. El déficit con las dos retenidas es $u+v-K-d$, positivo porque $v>u+d$ y $K\le2u$. No supera $r-K-d=\tau-K\le m$, pues $u+v\le r$. Al llegar el segundo miembro se emite la primera letra en su lugar y se retiene el par.

En ambos casos, después de recibir a los dos miembros de $R$ emitimos todo lo que sigue. El déficit es entonces $\tau-K\in[0,m]$ por (1). Así se cumple (4) y la lista final contiene exactamente las letras fuera de $R$. Con esto quedan probadas las dos propiedades sin pegar aún ninguna rama.

## 4. Prueba al añadir un hijo

Sea $A$ la unión construida en el nodo y $B$ la rama completa del hijo. Su intersección es el par $S$ de la arista, de masa $s$. Esto se sigue de que las bolsas que contienen cada punto forman un subárbol. Ninguna recta de tres o más puntos usa letras de los dos lados exclusivos, pues todas están en alguna bolsa. Escribimos
$$
 a=d_A-s,\qquad b=d_B-s,\qquad D=a+b+s .
$$
Aquí $d_A,d_B$ son las masas respectivas. Son positivas las dos masas exclusivas, incluso cuando varios pares incidentes coinciden.

Usamos [Dos caras, §§2–3](DOS_CARAS_ARBOL.md) con la palabra $U=W^A_{S,s}$ para $x$ y $V=V^B_S$ para $z$. Estas palabras son válidas por las dos propiedades para $S$. Se obtiene el certificado puro de la unión con la serie requerida. El rectángulo central tiene $x<a,z<b$ y altura
$$
 D-E_U(x)-E_V(z),
$$
donde $E$ designa el primer corte estrictamente mayor que el argumento. Las dos piezas exteriores son $G_A+b e_z$ y $G_B+a e_x$.

Sea $R$ un par del nodo que se debe conservar. Puede cruzarse con $S$ o coincidir con él. Para (2) basta $V\,V^A_R$ por la transmisión de caras del §4 de Dos caras. La primera letra de $V$ pesa $K$ como se requería.

Para (3) con cualquier $\tau\in[2m,2M]$ tomamos
$$
 W=W^A_{R,\tau}\,W^B_{S,\tau}.
$$
Los puntos de la primera parte son los de $A$ fuera de $R$, y los de la segunda los de $B$ fuera de $S$. Son exactamente los de la unión fuera de $R$. La prueba de (3) se hace en las tres zonas.

- En $G_A+b e_z$ bastan los cortes de la primera parte y la propiedad de $A$, ya que $x,y$ no se modifican.
- En $G_B+a e_x$ ponemos $x'=x-a$. Un corte $q'$ de $W^B_{S,\tau}$ da el corte $q=a+s-r+q'$ de $W$. Por tanto
$$
 q+r-\tau=a+q'+s-\tau.
$$
La propiedad (3) de $B$ para $S$ y el **mismo** $\tau$ da las dos desigualdades, pues $D=a+d_B$.
- En la zona central buscamos el primer corte de $W$ que supere $x+\tau-r$. Existe porque el último es $D-r$ y $x<a\le D-\tau$, usando $d_B\ge\tau$. Si $x+\tau-r<0$ tomamos el corte cero. En los dos casos se cumple
$$
 x<q+r-\tau\le x+K.
$$
En efecto todos los saltos de $W$ miden a lo sumo $K$ y $r-\tau\le m\le K$. Como $E_U(x)>x$ y $E_V(z)\ge K$, la cota de la altura central da $x+K\le D-y-1$. Así también aquí se cumple (3).

El argumento funciona en cualquier orden de los hijos. Inducción desde las hojas hasta la raíz demuestra el teorema. $\square$

## 5. Variante con los pesos interiores en cualquier orden

También basta la versión con pilas del §1 sin ordenar las letras anteriores a cada punto distinguido, si se pide
$$
 4M-3m\le K\le 4m-2M.
$$
En (4) se usa siempre $m$ en lugar de $u$. Para cada signo de $d$ aplicamos la primera regla del §3 con dos letras retenidas desde el principio y la letra $K$ emitida en primer lugar. Se tiene $2m\le b\le 2M$, aunque ahora $b$ podría superar $r$. Como $|d|\le2(M-m)$, el déficit $b-K-d$ queda entre cero y $m$. La prueba de la zona central no cambia.

Ninguna de estas condiciones de pesos es necesaria para una unión particular. En particular, no se deduce de ellas el caso de un árbol arbitrario con pesos sin restricciones.

[Revisión independiente](REVISION_ARBOLES.md) de la [primera versión](ARBOLES_PARES.md), la [extensión sin punto privado](ARBOLES_SIN_PRIVADO.md) y el [corolario con giro](ARBOLES_GIRO.md).
