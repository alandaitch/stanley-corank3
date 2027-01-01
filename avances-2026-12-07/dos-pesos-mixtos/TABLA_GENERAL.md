# Una cota lineal para columnas con saltos repetidos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Enunciado

Sea $T$ una recta completa de un matroide simple de rango tres. Sus puntos tienen pesos enteros positivos arbitrarios. Los $n$ puntos exteriores $Q$ tienen un peso común entero positivo $w$. Los tamaños de las rectas no están acotados.

Tomamos las columnas de [COLUMNAS_RAYOS, §1](COLUMNAS_RAYOS.md).

- Para cada $p\in T$ usamos la partición de $Q$ en rayos por $p$. La columna tiene base $a_p$, el peso de $p$.
- Cada recta enteramente en $Q$ da un grupo de su tamaño. Se pueden reunir varios de estos grupos en una misma columna de base cero si la suma de sus tamaños no supera $n$. Completamos con grupos unitarios. No usamos las incidencias dentro de la columna reagrupada.
- Un grupo de tamaño $s$ da las entradas $0,1,\ldots,s-1$. Así cada columna tiene $n$ entradas. Su altura $h$ es su máximo. Es binaria si $h\le1$. Sea $H$ la suma de las alturas de las columnas **no binarias**.

**Teorema.** Si $n\ge100H$, existe una tabla con las columnas indicadas que cumple (P) de COLUMNAS_RAYOS. Se puede elegir el orden relativo de todas las columnas no binarias. Si hay alguna, una de ellas va primero. Por tanto el vector $h$ del dual de la expansión ponderada es una O-sucesión pura.

No se exige que los saltos de columnas distintas estén en lugares distintos. La prueba es a mano.

**Ejemplo de alcance.** Si todos los rayos y las rectas enteramente exteriores tienen a lo sumo tres puntos de $Q$, sean $u$ los centros con alguna terna y $L_3$ la cantidad de rectas de tres puntos enteramente exteriores. Para $n\ge3$ basta
$$
 n\ge200\left(u+\left\lceil\frac{L_3}{\lfloor n/3\rfloor}\right\rceil\right).
$$
En efecto, podemos reunir hasta $\lfloor n/3\rfloor$ ternas puras en una columna. Dejamos los pares puros en columnas propias.

**Reinserción.** Podemos retirar primero centros con a lo sumo un rayo no unitario, dejando al menos dos centros. Volvemos a calcular $H$ en la restricción. Si allí vale el criterio, podemos reinsertarlos todos.

Sea $s$ el mayor tamaño de un rayo retirado. Basta que la primera parte efectiva del piso inicial mida al menos $(s-1)w$, por [PARED_LATERAL, §1](PARED_LATERAL.md). Si $s=1$, no hay condición. Si $s\ge2$, ese rayo queda como recta pura completa en $Q$. Elegimos primera una columna de máxima altura $h$. Entonces $h\ge s-1$ y la parte mide al menos $hw$ por (P). Si solo hay columnas binarias, el tramo binario permite cualquier orden.

## 2. Las longitudes y el paso binario

Numeramos las filas por $r=0,\ldots,n-1$. Se buscan sumas de fila $r$ y diferencias entre filas sucesivas de cero o uno en cada prefijo de columnas. Esta es (P). Basta por [COLUMNAS_RAYOS, §2](COLUMNAS_RAYOS.md). Reagrupar las rectas puras preserva el multiconjunto global de partes positivas, como en [PIVOTES_NUEVE, §1](PIVOTES_NUEVE.md). Cada columna de base positiva conserva sus entradas propias.

Escribimos el estado de un prefijo como un conjunto $S\subseteq\{1,\ldots,n-1\}$. La longitud $\ell$ está ocupada si el salto entre las filas $n-\ell-1$ y $n-\ell$ es uno. Así la suma de la fila $n-i$ hasta ese momento vale $\#\{\ell\in S:\ell\ge i\}$ para $1\le i\le n$. El peso del estado, suma de esas cantidades, es $\sum_{\ell\in S}\ell$. Se parte del vacío y se busca el conjunto completo.

Para ir de $S$ a $U$ mediante columnas binarias, ponemos
$$
 d_i=\#\{\ell\in U:\ell\ge i\}-\#\{\ell\in S:\ell\ge i\}.
$$
Si las cargas binarias, es decir sus cantidades de unos, son $B_1\ge\cdots\ge B_l$, basta que $d_i\ge0$, que los totales coincidan y que
$$
 \sum_{j=1}^t B_j\le\sum_{i=1}^n\min(t,d_i)\quad(1\le t\le l). \tag{1}
$$
Es el [lema del tramo binario](COLUMNAS_RAYOS.md). Usaremos lotes de columnas binarias. Si (1) vale para sus cargas agregadas, el flujo da una matriz binaria con esas sumas. Dentro de cada columna agregada repartimos las posiciones con uno entre sus columnas originales en las cantidades pedidas. La matriz desagregada tiene los mismos márgenes de fila. El suavizado del lema da (P) para el tramo entero.

En una columna de altura $h\ge2$ sean
$$
 x_i=\sum_F(|F|-i)^+\qquad(0\le i\le h+1),
$$
donde $F$ recorre sus grupos. La sucesión decrece estrictamente desde $n$ hasta cero y es convexa. El conjunto $R=\{x_1,\ldots,x_h\}$ da las longitudes a insertar si ordenamos la columna de menor a mayor. Esto funciona desde cualquier estado disjunto de $R$. La carga de la columna es $\sum_{i=1}^h x_i\le nh/2$ por la cuerda entre los extremos. También cada carga binaria es a lo sumo $n/2$.

## 3. Plan de la construcción

Si $H=0$ basta el tramo binario al conjunto completo, como en §6. En otro caso $H\ge2$. La suma total de las cargas es $\binom n2$ porque cada par exterior se cuenta una vez. Por tanto hay carga binaria de al menos $n(n-1-H)/2$. Conservamos cada columna binaria de carga al menos $n/4$ como un lote. Con las menores armamos lotes hasta alcanzar $n/4$ y empezamos otro. Queda a lo sumo un resto de carga menor que $n/4$. Los lotes completos tienen carga en $[n/4,n/2]$. Hay al menos $n-2-H$ lotes completos, suficientes para usar hasta $3H$.

Insertamos la primera columna no binaria en orden creciente desde el vacío. Antes de cada otra de altura $h$ usamos $3h$ lotes completos para pasar del estado actual $S$ a un estado $U$ disjunto del conjunto $R$ de esa columna. La insertamos en orden creciente. El estado siguiente es $S^+=U\cup R$.

Queremos que $S\subseteq S^+$. Las posiciones que estaban en $S\cap R$ se desplazan durante el tramo binario y se reponen al insertar $R$. Siempre se cumplirá $|S^+|\le |S|+4h$. En particular se usan a lo sumo $4H$ longitudes a la vez, contando las reservadas para la siguiente inserción. Los detalles del paso son los siguientes.

## 4. Preparar la inserción

Sea $A=S\cap R$. Reservamos todo $S\cup R$. En adelante, una posición libre es una longitud de $1$ a $n-1$ que no está reservada. Cada nueva posición se reserva en el acto.

1. Para cada $a\in A$ tomamos la **mayor** posición libre $c_a\le\min(a-1,5H)$. Si no existe, registramos una pérdida para ese $a$. Sea $d$ la cantidad de pérdidas del paso.
2. Para cada $a\in A$ tomamos la menor posición libre $p_a>\max(a,5H)$. Esta es la nueva ubicación de $a$ durante el tramo binario.
3. Por cada $a\in R\setminus S$ agregamos una posición auxiliar, la menor libre mayor que $5H$.
4. Agregaremos además $2h$ posiciones largas, según §5.

En $U$ dejamos $S\setminus A$ y añadimos todas las posiciones nuevas. Así $S^+$ contiene a $S$ y su cardinalidad es $|S|+4h-d$. En ningún momento las reservas superan $4H$ porque, antes de la inserción de altura $h$, se usaron a lo sumo $4(H-h)$. Toda posición auxiliar mide a lo sumo $9H$.

**Existencia de $p_a$.** La dificultad es el extremo alto. Las posiciones largas de §5 medirán a lo sumo $9n/10$. Llevamos el siguiente invariante. Cada posición reservada $p>9n/10$ se asocia a una ocurrencia distinta de un salto $x$ en las columnas no binarias ya tratadas, incluida la que estamos preparando, con
$$
 n-p\ge(n-x)/2 .
$$
Al reservar un salto nuevo lo asociamos consigo mismo. Si ya estaba ocupado, dejamos la asociación anterior y la ocurrencia nueva queda disponible para su $p_a$. La primera inserción inicia el invariante. No lo necesitan las posiciones de los pasos 1 y 3.

Si $a\le9n/10$, encontramos $p_a\le\max(a,5H)+4H$. En efecto hay menos de $4H$ reservas antes de elegirlo. Esa cota no alcanza $n$ y, si $p_a>9n/10$, da $n-p_a\ge(n-a)/2$.

Si $a>9n/10$, pongamos $v=n-a$. Por convexidad, $x_i\le n(1-i/(h+1))$ en la columna actual. Luego $v\ge n/(h+1)\ge 2n/(3H)>60$. Toda reserva mayor que $a$ viene de un salto $x\ge n-2v$. En una columna de altura $h_j$ hay a lo sumo $2v(h_j+1)/n$ de esos saltos, por la misma cuerda. Como $\sum_j(h_j+1)\le3H/2$ sobre las no binarias, hay a lo sumo $3Hv/n$ reservas mayores que $a$. Esta cantidad es menor que $\lfloor v/2\rfloor$. Hay un lugar libre entre $a+1$ y $a+\lfloor v/2\rfloor$. El menor sirve y conserva el invariante.

En cualquier caso $p_a-a\le9H$ por la elección de la menor libre y la cantidad de reservas.

## 5. Gastar exactamente los lotes

Sea $Q_0$ la suma de los $p_a-a$, de los $c_a$ existentes y de las posiciones auxiliares del paso 3. Se tiene $0\le Q_0\le14hH$. En efecto, cada $a\in A$ cuesta a lo sumo $9H+5H$ y los demás a lo sumo $9H$.

Sean $B_1\ge\cdots\ge B_{3h}$ las cargas de los lotes. Queremos $2h$ nuevas longitudes $\ell_j\ge B_j$ para $1\le j\le2h$, con suma $\sum_{j=1}^{3h}B_j-Q_0$. El excedente medio a distribuir es
$$
 \alpha=\frac{\sum_{j=2h+1}^{3h}B_j-Q_0}{2h},
 \qquad n/8-7H\le\alpha\le n/4.
$$
Tomamos $m_j=B_j+\lfloor\alpha\rfloor$ o $B_j+\lceil\alpha\rceil$, eligiendo los redondeos para obtener la suma exacta. Tratamos esos $2h$ objetivos de a dos. Para cada par $m,m'$ usamos $m+z,m'-z$, con $z$ entero en $[-4H,4H]$. Antes de cada par hay a lo sumo $4H-2$ reservas. Cada una prohíbe a lo sumo dos valores de $z$, y la igualdad entre los dos resultados prohíbe a lo sumo otro. Queda al menos un valor admisible. Las cotas sobre $\alpha$ y $n\ge100H$ garantizan para cada resultado
$$
 n/4\le B_j\le\ell_j\le 3n/4+1+4H\le9n/10 .
$$
Esto completa las reservas y da la suma pedida.

**Control de (1).** La diferencia de estados $d_i$ cuenta los siguientes intervalos que contienen a $i$.

- Para cada $a\in A$, el intervalo $(a,p_a]$ y, si lo hay, $[1,c_a]$. Son disjuntos para ese $a$.
- Por cada posición auxiliar $z$ del paso 3, el intervalo $[1,z]$.
- Los $2h$ intervalos $[1,\ell_j]$.

Así $0\le d_i\le3h$. Su suma es el total de los lotes. Para $t\le2h$ basta contar los primeros $t$ intervalos largos, pues $\ell_j\ge B_j$. Para $2h<t\le3h$ necesitamos controlar las posiciones con $d_i>t$. Están en los intervalos de los dos primeros grupos. Hasta $9H$ hay a lo sumo $9H$ posiciones. Toda posición mayor que $9H$ en alguno de esos intervalos quedó reservada, por la elección de la menor libre $p_a$. Son a lo sumo $4H$ posiciones más. Entonces
$$
 \sum_i(d_i-t)^+\le (3h-t)13H\le (3h-t)n/4
 \le \sum_{j=t+1}^{3h}B_j .
$$
Esto da (1). El tramo binario existe. La columna de altura $h$ entra porque $U$ es disjunto de $R$.

## 6. Las pérdidas y el último tramo

Sea $S_*$ el estado después de la última columna no binaria. Sea $L$ el mayor entero con $[1,L]\subseteq S_*$, tomando $L=0$ si falta el uno. Vale $L\le4H$. Sea $D$ el total de pérdidas de §4.

**Cuenta exacta.** El número de ocurrencias de saltos $x_i\le L$ entre todas las columnas no binarias es $L+D$.

En efecto, los estados inmediatamente posteriores a las inserciones crecen por inclusión. Cada pérdida en $a$ implica $a\le L$. Si $a>5H$, habría una posición libre entre 1 y $5H$. Si $a\le5H$ y no había una menor libre, todo $[1,a]$ quedó reservado y permanece en $S_*$. Para un compensador existente, $c_a\le L$ si y solo si $a\le L$. En una dirección usamos $c_a<a$. En la otra, si $c_a\le L<a$, la elección de la mayor libre fuerza que todo el intervalo hasta $\min(a-1,5H)$ quede ocupado. Si $a=L+1$, también $a$ se reservó. En todos los casos $L+1$ estaría en $S_*$, contradicción.

Cada salto nuevo de longitud a lo sumo $L$ aumenta la ocupación de $[1,L]$ en una posición. Cada salto repetido en ese rango también la aumenta en una por su compensador, salvo las pérdidas. Ningún otro paso aumenta esta ocupación, pues las posiciones auxiliares, los $p_a$ y las posiciones largas exceden $L$. Esto prueba la cuenta.

**El presupuesto final.** Para una columna de altura $h$ con $q$ saltos de longitud a lo sumo $L$, escribimos $s=h-q$. Se tiene $x_{s+1}\le L$, incluyendo $x_{h+1}=0$ si $q=0$. La cuerda de la sucesión convexa desde $x_0=n$ hasta $x_{s+1}$ da
$$
 \sum_{i=1}^h x_i\le s(n+L)/2+qL\le (h-q)n/2+hL .
$$
Al sumar, la carga de todas las no binarias es a lo sumo
$$
 (H-L-D)n/2+HL\le (H-D)n/2 .
$$
Si se usaron $B$ lotes intermedios, la cardinalidad de $S_*$ es $H+B-D$. Cada lote cuesta a lo sumo $n/2$. El peso de $S_*$ es por tanto a lo sumo $n|S_*|/2$.

Faltan las columnas binarias restantes, incluidas las de carga cero. Para llegar al conjunto completo el máximo de las diferencias de fila es $M=n-1-|S_*|$ y la suma de esas diferencias es al menos $nM/2$. Si $M>0$, para $t\le M$ se cumple
$$
 \sum_i\min(t,d_i)\ge(t/M)\sum_i d_i\ge tn/2 .
$$
Para $t>M$ basta la igualdad de totales. Esto también cubre $M=0$. Se cumple (1), pues cada carga es a lo sumo $n/2$. El último tramo completa (P). $\square$

## 7. Límites de este argumento

Insertar solo columnas crecientes sin tramos intermedios no permite repetir un salto en una misma lista. Desplazar cada posición ocupada sin compensadores tampoco garantiza el presupuesto final. Si todas las cargas binarias valen $n/2$, el estado antes del último tramo tiene que cumplir la cota de peso de §6. Por eso se controla cuántas pérdidas se hicieron y a qué saltos corresponden.

La hipótesis lineal asegura posiciones libres, lotes suficientes y margen para separar las longitudes por pares. Si $H$ es comparable con $n$ y esas cotas no alcanzan, la demostración no decide la existencia de una tabla. Tampoco se infiere un contraejemplo a Stanley.

[Revisión independiente de la prueba](REVISION_TABLA_GENERAL.md).
