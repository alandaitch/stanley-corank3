# Transportar columnas pequeñas entre dos tablas de bandas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Un intervalo de pasos

Numeramos las filas por $r=0,\ldots,n-1$. En esta nota un estado $X$ es un conjunto de **instantes**, es decir, un subconjunto de $[1,n-1]$. Su valor en la fila $r$ es $H_X(r)=\#\{j\in X:j\le r\}$. Su coste es $c(X)=\sum_{j\in X}(n-j)$. Se pide que las sumas de cada prefijo de columnas sean los valores de un estado. Es la condición (P) de [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md). La longitud de un instante $j$ es $n-j$.

**Lema.** Tenemos columnas de perfiles $(t,s)$ con $1\le t\le s$ y $s\ge2$. Cada una debe recibir $t$ doses, $s$ unos y el resto de ceros. Sean $D$ la suma de $2t+s$ y $L$ el máximo $s$. En cualquier intervalo de instantes de tamaño al menos
$$
 40(\lceil\sqrt D\rceil+L)
 \tag{1}
$$
podemos fijar el estado inicial y el final dentro del intervalo y elegir el orden y las entradas de las columnas para que se cumplan todos los prefijos desde el inicial hasta el final. Los dos estados tienen el mismo cardinal. Fuera del intervalo se puede usar el mismo conjunto arbitrario de instantes en ambos y en todos los pasos. Para una lista vacía usamos el intervalo vacío.

*Prueba.* Dos instantes ocupados $a<b$ de distancia $g=b-a<s$ se pueden sustituir por
$$
 c=b-s-t,\qquad d=a-t
$$
si están disponibles. Se tiene $c<d<a<b$. El incremento de fila es uno en $[c,d)$ y $[a,b)$, dos en $[d,a)$ y cero fuera. La nueva distancia es $s-g$. Es el movimiento de [VIAJE_HUECOS, §5](VIAJE_HUECOS.md) en la orientación de los instantes.

Ordenamos las columnas por $s$ creciente en sentido amplio. Hacemos parejas consecutivas y apartamos la última columna si queda sola. Sea $h=\lceil\sqrt D\rceil$. Agrupamos las parejas en bloques consecutivos. Cerramos cada bloque apenas alcanza coste $h$ o cuando no hay más parejas. La posible columna sola constituye otro bloque. Hay $J\le D/h+2\le h+2$ bloques y cada uno cuesta a lo sumo $h+6L$.

En cada bloque empezamos con dos instantes de distancia uno. Los pasos internos son posibles por el orden de $s$. Al cabo de dos columnas de tamaños $s_i,s_{i+1}$ la distancia cambia en $s_{i+1}-s_i$. Si $g_j$ es la distancia final del bloque $j$, tenemos por tanto
$$
 \sum_j g_j\le J+2L .
$$
Las diferencias de las parejas suman a lo sumo $L$ y la columna sola cuesta a lo sumo otro $L$ en esta cota.

Ahora reordenamos los bloques por coste $D_j$ no creciente. Elegimos para el bloque $j$ la pareja inicial $a_j,a_j+1$ con
$$
 a_{j+1}-a_j=g_j+g_{j+1}+2.
$$
El punto medio final del bloque $j$ es $a_j+1/2-D_j/2$, porque cada paso resta al doble del punto medio el coste de la columna. Las parejas finales son estrictamente crecientes de bloque a bloque incluso comparando el segundo instante de una con el primero de la siguiente. En efecto la separación de los puntos medios es al menos $g_j+g_{j+1}+2$. Todo el recorrido de cada pareja queda entre su primer instante final y su segundo instante inicial, ya que ambos instantes bajan en cada paso.

En el estado inicial del intervalo ponemos solo las parejas iniciales. Al mover una pareja, las ya procesadas están por debajo de todas sus posiciones y las que faltan por encima. No hay choques. El espacio entre la primera y la última pareja inicial es a lo sumo $2\sum g_j+2J+2$. Hacia abajo bastan $h+6L$ lugares adicionales por la cota de coste. Todo cabe en (1) por traslación. El estado final tiene el mismo cardinal y coste mayor en $D$. $\square$

## 2. Dos bloques con un intervalo interior

Usamos [BANDAS_CON_MARGEN](BANDAS_CON_MARGEN.md), abreviada BM. Hay dos familias de columnas de BM, una a cada lado de las columnas de §1, con los mismos parámetros $\rho,\eta$. Escribimos $E_1,E_2$ para sus costes, $W_i=E_i/n$. Suponemos $n^2/8\le E_i\le n^2/2$. Ambas usan la misma variante de BM y los mismos $v_j,b$. En el caso con margen, cada una tiene el conjunto de columnas pedido en (1) de BM. En el otro, cada una tiene al menos $\rho n$ columnas con $s\ge\rho n$.

Los dos tramos exteriores se describen por conjuntos de instantes $P,Q$ de cardinal $o(n)$. Antes del primer bloque se llega a $H_P$. Al terminar el segundo bloque se debe llegar a $r-H_Q(r)$. Los tramos exteriores que cumplen esto se justifican por separado. Suponemos

- $P$ y $Q$ disjuntos y sin instantes en $[\epsilon n/4,9\epsilon n/10]$, con $\epsilon$ de BM. En la variante con margen admitimos coincidencias entre $P$ y $Q$ fuera de los intervalos de borde si son posteriores a $n/5$.
- En cada intervalo de $2b$ pasos alrededor del borde $h_j$, los dos conjuntos se reparten los pasos alternativamente.
- Los costes verifican
$$
 c(P)+c(Q)+E_1+E_2+D=\binom n2,\qquad |E_1-E_2|=o(n^2).
 \tag{2}
$$

**Lema de unión.** En la variante con margen existe $\kappa>0$ que depende solo de $\rho$ tal que basta
$$
 40(\lceil\sqrt D\rceil+L)\le\kappa n .
 \tag{3}
$$
En la variante sin margen pedimos
$$
 D=o(n^2),\qquad L=o(n),\qquad
 |P|+|Q|\ge n-1-2(W_1+W_2)+2 .
 \tag{4}
$$
Bajo estas hipótesis, en una sucesión con $n\to\infty$ se pueden unir los dos bloques y las columnas interiores desde cierto índice, conservando todos los prefijos.

*Prueba.* Situamos el intervalo de §1 con inicio en $\lfloor\epsilon n/3\rfloor$, de largo $h=40(\lceil\sqrt D\rceil+L)$ o cero si no hay columnas interiores. Lo llamamos $I$. Fijaremos $\kappa$ suficientemente pequeño para que termine antes de $\epsilon n/2$. Queremos un estado $X$ antes de ese transporte y otro $Y$ después. Fuera de $I$ serán iguales. Dentro usamos los estados de §1. Pediremos que $X$ contenga a $P$, evite a $Q$ y tenga
$$
 c(X)=c(P)+E_1 .
 \tag{5}
$$
Si se admiten coincidencias de $P,Q$, pedimos contener a $P$ y evitar solo $Q\setminus P$. Para los dos bloques las sumas anteriores y las propias serán respectivamente
$$
 (A_r,k_r)=
 (H_P(r),H_X(r)-H_P(r)),\qquad
 (H_Y(r),r-H_Q(r)-H_Y(r)).
 \tag{6}
$$
Con estas propiedades los $k$ son no negativos y no decrecientes si $P,Q$ son disjuntos. En la variante con coincidencias esa conclusión vale hasta la fila $n/5$. Después solo necesitamos la no negatividad y se verá por la aproximación uniforme a $r/2$. En los pasos de borde se cumplen los requisitos de BM porque el estado entre bloques coincide allí con $P$ en esos pasos. Los costes son correctos por (2), (5) y $c(Y)=c(X)+D$.

Para la variante con margen elegimos $|X|$ el entero más cercano a $(n-1)/2$. En la otra tomamos un entero en
$$
 n-1-|Q|-2W_2\ \le\ |X|\ \le\ |P|+2W_1.
$$
El intervalo tiene longitud al menos dos por (4). Sus extremos son $n/2+o(n)$ por (2), los cardinales de $P,Q$ y $D=o(n^2)$. Esta condición y $|Y|=|X|$ dan $k_r\le2W_i$ en todo el bloque correspondiente, usando la monotonía de $k$.

### Dos igualdades enteras

Fijamos primero las posiciones obligatorias en $I$ y en $P,Q$. En un intervalo $J$ de tamaño $l$, que empezará en $\lfloor2\epsilon n/3\rfloor$, dejaremos libres todas las opciones. En los otros instantes usamos el patrón alternado de los instantes pares, salvo en las posiciones obligatorias. Cuando $l\le\epsilon n/6$, los intervalos $I,J$ son disjuntos y $J$ no contiene ninguna posición obligatoria.

Respecto del patrón de pares fuera de $J$, los cambios en cantidad y en coste son a lo sumo
$$
 h+|P|+|Q|,\qquad n(h+|P|+|Q|).
$$
En todo el tablero, los pares tienen cardinal $n/2+O(1)$ y coste $n^2/4+O(n)$. Por (2), (5) y la elección de $|X|$, las diferencias entre los objetivos y esos totales son $o(n)$ en cardinal y a lo sumo $D/2+o(n^2)$ en coste absoluto.

Sea $a$ el número de instantes a elegir en $J$ y $T$ su coste pedido. Sea $\bar u$ la media de las longitudes en $J$. Las posiciones pares en $J$ suman la mitad de sus longitudes salvo $O(n)$ y son $l/2+O(1)$ en cantidad. Resulta
$$
 |a-l/2|\le h+o(n),\qquad
 |T-a\bar u|\le 2nh+D/2+o(n^2).
 \tag{7}
$$
Al escoger $a$ de $l$ longitudes consecutivas se pueden lograr todos los enteros entre $a\bar u-a(l-a)/2$ y $a\bar u+a(l-a)/2$. Basta empezar en las menores y subir de uno en uno algún término que no choque con el siguiente hasta llegar a las mayores.

Con margen elegimos $l=\lfloor\gamma n\rfloor$, donde $0<\gamma<\min(\epsilon/6,z/10)$. Tomamos $\kappa<\min(\epsilon/12,\gamma/10,\gamma^2/100)$, donde $z$ es de BM. Por (3) y (7), $l/3\le a\le2l/3$ y $|T-a\bar u|<l^2/10$ desde cierto índice. Podemos cumplir ambos objetivos enteros. Sin margen elegimos $l=o(n)$ tendiendo a infinito con suficiente lentitud en $l/n$ para que $h+o(n)$ en la primera cota de (7) sea $o(l)$ y el lado derecho de la segunda sea $o(l^2)$. Los términos de error se pueden tomar independientes de $l$ como se ve en las dos cuentas anteriores a (7). Así también se cumplen ambos objetivos.

### Aplicación de las bandas

Para $X,Y$ tenemos
$$
 |H_X(r)-r/2|,\quad |H_Y(r)-r/2|
 \le h+l+|P|+|Q|+1
$$
en todas las filas. En (6) cada $k_r$ difiere de $r/2$ en a lo sumo $h+l+o(n)$. También $|2W_i r/n-r/2|\le D/n+o(n)$ por (2). En la variante con margen la suma de las dos cotas es menor que $zn$ desde cierto índice por (3) y la elección de $\gamma,\kappa$. En la otra es $o(n)$. En particular con coincidencias, $h+l+o(n)<n/10$ por $\gamma<\epsilon/6$ y $\epsilon<1/20$. Así se tiene la no negatividad pendiente. Se cumplen todas las hipótesis de BM, que da las dos tablas. Entre ellas se realiza el transporte de §1. $\square$

**Límite.** Si las parejas se toman sin reordenar los bloques, un coste más grande en el bloque siguiente puede dejar su pareja final más atrás que una ya fijada. El argumento de separación no funciona en ese orden. En la variante sin margen el transporte conserva el cardinal del estado. Por eso esta nota todavía requiere en (4) suficientes saltos externos para el último piso.

[Revisión independiente](REVISION_TRANSPORTE_INTERIOR.md).
