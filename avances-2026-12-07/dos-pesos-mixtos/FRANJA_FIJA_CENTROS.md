# Una franja de pesos independiente de los dos tamaños

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Teorema

Trabajamos en un matroide simple de rango tres con pesos enteros positivos. La base $Q$ tiene $n\ge1$ puntos de peso común $w$. Los demás puntos forman un conjunto no vacío de centros. Ninguna recta contiene tres centros. Toda recta mixta de al menos tres puntos es una terna, de uno o dos centros. Se permiten rectas arbitrarias dentro de $Q$.

Designamos libremente un último centro, de peso libre. Supongamos que hay al menos dos centros y llamemos $B$ al menor peso entre los restantes y $\Delta$ a la diferencia entre el mayor y el menor de esos pesos.

**Teorema.** Basta para Stanley que
$$
 11\Delta\le w,\qquad B\ge4w+11\Delta.
$$
En particular, todos los centros salvo el último pueden estar en $[5w,5w+w/11]$ con cualquier número de centros, de pesos distintos y de puntos de la base. No se exige ninguna condición de coloración o de grado además de la geometría indicada.

Seguimos [Dos órdenes de centros](DOS_ORDENES_CENTROS.md), abreviado DO. Allí la franja simple tiene ancho $w/n$. Sustituimos el control de todas las sumas de subconjuntos de igual tamaño por el de ciertos prefijos concretos. Usamos tanto el número de letras de centro como su masa. Para la idea de controlar recuentos de letras ordinarias véase también [Marcas por discrepancia](MARCAS_POR_DISCREPANCIA.md). La prueba es a mano.

## 2. Las posiciones

Usamos las unidades de $w$ de DO, con $b=B/w$, $\sigma=\Delta/w$. Se tiene $11\sigma\le1$ y $b-11\sigma\ge4$. Se insertan los centros por peso no decreciente salvo el último. En la fila con $m$ centros anteriores las $n$ unidades de $Q$ aparecen en $h$ parejas mixtas con centros, $p$ parejas ordinarias y $n-h-2p$ sueltas. Las parejas son siempre las reales. El centro que se agrega al pasar de una fila a la siguiente tiene peso $W$ al menos igual al de todas las letras presentes.

Para $m\ge n+1$ numeramos las posiciones de los centros desde cero hasta $m-1$, sin contar en esta numeración las unidades ordinarias. Un centro de posición $k$ tiene exactamente $k$ centros anteriores en la palabra. Distinguimos $n$ posiciones, llamadas sitios, numeradas por $0\le j\le n-1$ en orden de lectura.

- En las filas H, $m=n+1,n+3,\ldots$, el sitio $j$ tiene posición
$$
 f_j(m)=\left\lfloor\frac{j(m-1)}{n}\right\rfloor .
$$
- En las filas L, $m=n+2,n+4,\ldots$, el último sitio tiene posición $m-1$ y para $0\le j\le n-2$ el sitio $j$ tiene posición
$$
 g_j(m)=\max\{f_{j+1}(m-1)+1,\ f_{j+1}(m+1)\}.
$$

En ambas listas las posiciones son estrictamente crecientes porque las pendientes de las expresiones antes de redondear son al menos uno. En L el penúltimo sitio, cuando existe, tiene posición a lo sumo $m-2$. En efecto $f_{n-1}(m-1)\le m-3$ y $f_{n-1}(m+1)\le m-2$.

Sea $c_m(k)$ el número de sitios de posición menor que $k$ para $0\le k\le m$. En ambas listas
$$
 |c_m(k)-nk/m|\le2. \tag{1}
$$
En H la cantidad es $\min(n,\lceil nk/(m-1)\rceil)$, lo que da (1) para $k\le m-1$ y en $m$ hay igualdad con $n$. En L, para $1\le k<m$, se cuentan los enteros positivos $\ell=j+1$ con
$$
 \ell< nk/m,\qquad \ell<n(k-1)/(m-2).
$$
Ya son a lo sumo $n-1$. El segundo extremo es al menos $nk/m-1$, pues la diferencia $nk/m-n(k-1)/(m-2)$ es máxima para $k=1$ y allí vale $n/m$. Las desigualdades estrictas cuestan a lo sumo una unidad más al contar. Los dos bordes $k=0,m$ son inmediatos.

## 3. Reparto de las letras y sus masas

Elegimos para los $n$ sitios los $h$ centros de las parejas mixtas y otros $n-h$ de los presentes, arbitrarios. Los restantes $m-n$ centros irán fuera de los sitios. Entre los $n$ elegidos, formamos paquetes de una letra para los $h$ centros de las mixtas, de dos letras de relleno por cada pareja ordinaria y de una de relleno por cada unidad suelta. Un paquete de dos usa dos sitios consecutivos en la numeración $j$, aunque haya centros sin sitio entre ellos.

En cada una de las dos listas, centros para sitios y centros sin sitio, podemos mantener las sumas de cada prefijo a distancia a lo sumo $2\sigma$ y $\sigma$ respectivamente de la longitud del prefijo por la media de su lista, conservando juntos en la lista de sitios los paquetes de dos. En efecto restamos a cada peso la media de su lista. Los paquetes de la primera lista suman cero entre todos y cada uno tiene suma de valor absoluto a lo sumo $2\sigma$. Los elegimos de modo que la siguiente suma de paquete se oponga al signo del acumulado, con libertad ante cero. Esto mantiene el acumulado en $[-2\sigma,2\sigma]$ en cada frontera. Para un paquete de dos podemos elegir el orden interior. Si los sumandos tienen el mismo signo, la suma intermedia está entre las de los extremos. Si tienen signos distintos, ponemos primero el que se oponga al acumulado. El caso de la segunda lista es el mismo con letras individuales.

Sea $P_m(k)$ la masa de los primeros $k$ centros de la palabra así intercalada y sea $\mu_m$ la media de los $m$ pesos. Por (1)
$$
 |P_m(k)-k\mu_m|\le 2\sigma+\sigma+2\sigma=5\sigma.
$$
En efecto, si las medias separadas son $a_1,a_2$, el término restante es $(c_m(k)-nk/m)(a_1-a_2)$. En filas sucesivas la media cambia en valor absoluto a lo sumo en $\sigma/m$ al pasar de $m-1$ a $m$. Resulta
$$
 |P_m(k)-P_{m-1}(k)|\le11\sigma\le1\qquad(0\le k\le m-1). \tag{2}
$$
Al comparar prefijos con un centro de diferencia, la masa de centros del más largo supera a la del otro en al menos $b-11\sigma\ge4$.

## 4. Unidades y cortes

Una mixta se escribe en su sitio. En H una suelta va justo antes del centro de su sitio y una pareja ordinaria justo antes del centro del primero de sus dos sitios. En L van respectivamente justo después del centro de su sitio y justo después del centro del segundo sitio del paquete. No se rompe ninguna pareja. Si un corte tiene $k$ centros y $u$ unidades, entonces
$$
 \begin{array}{ll}
 c_m(k)\le u\le c_m(k)+2 &\text{en H},\\
 c_m(k)-2\le u\le c_m(k) &\text{en L}.
 \end{array} \tag{3}
$$
Solo el paquete en curso puede producir la diferencia. Al comienzo de la mixta del sitio $j$ se han usado exactamente $j$ unidades, pues todos los paquetes anteriores han terminado.

En la primera fila H tenemos $m=n+1$ y $f_j=j$. Asignamos a los primeros $n+1$ centros los sitios individuales de DO, §3, en el orden de los centros de esta primera H, incluido el último centro sin sitio de esta sección. Las filas de $m<n+1$ siguen DO, §3. Para entrar en H, la mixta del sitio $j$ tiene $j$ unidades antes y $j+1$ hasta su final. En la fila de $m=n$, en la misma frontera de entrada hay $j-1$ o $j$ unidades y hasta el final $j$ o $j+1$. Esto incluye el inicio con cero. Así en la lectura que deja al centro incorporado en el sitio mismo o más adelante, el corte viejo de entrada al sitio dista a lo sumo una unidad del nuevo y la diferencia es entera en esta escala. Sirve exactamente el argumento de DO, §3, aunque las mixtas estén intercaladas con otras posiciones. Si no hay filas H, usamos solo la parte inicial.

## 5. Las dos transiciones

Por DO, §2, solo controlamos el intervalo abierto $(s,s+1)$ al comienzo $s$ de cada nueva mixta. El orden de los pesos y la cota $W\ge4$ garantizan que los demás bloques no son pesados. Una mixta en un extremo de la palabra es segura.

**De H a L.** Sea $m$ el número nuevo de centros. Omitimos el sitio $n-1$, cuya mixta, de existir, es final. Para otra mixta de sitio $j$ ponemos $k=g_j(m)$, de modo que $s=P_m(k)+j$. Se tiene
$$
 f_{j+1}(m-1)+1\le k\le f_{j+1}(m-1)+2.
$$
La cota superior se debe a que $2(j+1)/n\le2$ antes de redondear. Así $c_{m-1}(k)\ge j+2$ y $c_{m-1}(k-1)\le j+2$ por el crecimiento estricto de los sitios. Los cortes antiguos con $k$ centros miden al menos $s+2-1=s+1$ por (2) y (3). Los de $k-1$ centros tienen como máximo $j+4$ unidades por (3), y la diferencia en masa de centros compensa las cuatro unidades. Miden a lo sumo $s$.

**De L a H.** Omitimos el sitio inicial, cuya mixta es primera. Para otra mixta de sitio $j$ sea $k=f_j(m)$, con $s=P_m(k)+j$. La posición $g_{j-1}(m-1)$ es al menos $k$, por lo que $c_{m-1}(k)\le j-1$. Si $j\ge2$, se cumple $g_{j-2}(m-1)\le k$. En efecto $f_{j-1}(m)\le k-1$ y $f_{j-1}(m-2)\le f_{j-1}(m)$. De aquí $c_{m-1}(k+1)\ge j-1$, trivial también para $j=1$. Los cortes antiguos con $k$ centros miden a lo sumo $s-1+1=s$. Los de $k+1$ centros tienen al menos $j-3$ unidades por (3), de modo que miden al menos $s+4-3=s+1$.

Ningún bloque contiene dos centros. Los cortes van pasando por todos los recuentos y los demás quedan excluidos por monotonía. Así todas las zonas quedan despejadas. Las palabras corresponden a las contracciones reales. Con la entrada y la cuenta de DO, §6, esto completa la prueba. $\square$

[Revisión independiente](REVISION_FRANJA_FIJA_CENTROS.md). En la ronda 3 se prueba la mejora a $6\Delta\le w$ y $B\ge4w+6\Delta$. En efecto, en (1) la discrepancia tiene signo fijo para cada tipo de fila. Centrar los intervalos de acumulados como allí compensa una de las dos unidades de esa discrepancia. La cota de (2) pasa de $11\sigma$ a $6\sigma$, manteniendo las dos comparaciones de §5. Se admite por tanto la franja $[5w,5w+w/6]$.
