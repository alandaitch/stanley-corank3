# Rectas de cualquier longitud por frecuencias de pesos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres con pesos enteros positivos. El **tipo** de una recta de al menos tres puntos es el multiconjunto de sus pesos, con repeticiones. Sea $f_\tau$ el número de rectas de tipo $\tau$ y sea $m_v$ la cantidad total de puntos de peso $v$. Usamos solo tipos presentes.

**Teorema.** Para cada tipo $\tau$ descompongamos $f_\tau$ en una suma de productos $pq$ de enteros positivos. Para cada producto ordenemos los pesos de ese tipo como $a_1,\ldots,a_s$, con $a_2\ge a_{s-1}$. Reservemos las siguientes letras.

- $p$ copias de cada posición desde 1 hasta $s-2$.
- $q$ copias de cada posición desde 2 hasta $s$.

Las posiciones en ambas listas se cuentan en ambas. Si en total se reservan a lo sumo $m_v$ letras de cada peso $v$, el vector $h$ del dual de la expansión es una O-sucesión pura.

La prueba es a mano. No se limita el número de pesos ni el tamaño de las rectas. No se controla cómo se cortan. La condición es de multiplicidades.

**Corolario.** Escribamos $s_\tau$ para la longitud del tipo y $m=\min_v m_v$. Basta
$$
 3\sum_\tau s_\tau\sqrt{f_\tau}\le m . \tag{1}
$$
En particular, si hay a lo sumo $J$ tipos, la longitud máxima es $k$ y el número $F$ de rectas de tres o más puntos cumple $9k^2 JF\le m^2$, vale la conclusión. Se puede usar $J=\sum_{s=3}^k\binom{r+s-1}{s}$ si hay $r$ pesos. Así, con $r,k$ acotados y cada peso presente en una proporción positiva fija, basta que $F=o(n^2)$ al crecer el número $n$ de puntos. También se admite una proporción cuadrática suficientemente pequeña según las cotas anteriores.

La cota (1) se verifica en §4. La que usa $J$ se obtiene de $(\sum_\tau\sqrt{f_\tau})^2\le JF$.

## 2. Pérdida por recta

Usamos [ALTURAS_POR_INTERVALOS, §4](ALTURAS_POR_INTERVALOS.md) y $[a]_x=(x^a-1)/(x-1)$. El lado derecho de su identidad (5) agrupa por rectas. La contribución de una recta con pesos en orden $a_1,\ldots,a_s$ es
$$
 \Phi(a_1,\ldots,a_s)=
 \sum_{1\le i<j\le s}[a_i]_x[a_j]_x
 \left[\sum_{i<h<j}a_h\right]_x . \tag{2}
$$
No importa en qué posiciones de la palabra estén los demás puntos. La expresión no depende siquiera del orden interno elegido. En efecto, al multiplicar por $(x-1)^3$ contamos los subconjuntos de copias de esa recta con soporte de al menos tres puntos, con peso $(x-1)$ elevado al tamaño del subconjunto. Se agrupa por el primero y el último punto y se exige algún punto interior. Podemos por tanto reordenar cada tipo en cada producto.

## 3. Un producto $pq$

Concatenamos los segmentos de los productos en cualquier orden, seguidos de las letras libres. Cada segmento empieza con las filas
$$
 a_1^p,\ a_2^p,\ \ldots,\ a_{s-2}^p ,
$$
donde la potencia indica repetición. Después vienen $q$ copias de la palabra de columnas
$$
 a_2,a_3,\ldots,a_s .
$$
Sea $u$ una posición de fila de índice $i$ y $v$ una de columna de índice $j$ **en el mismo segmento**. Para $j\ge i+2$ imponemos
$$
 D_{uv}=\sum_{i<h<j}a_h.
$$
Toda celda que no se haya indicado queda a cero, incluso entre segmentos diferentes. En la columna hay físicamente entre las dos posiciones al menos las letras de índices $i+1,\ldots,j-1$. No se excede la masa interior. Cada sumando de (2) con $j\ge i+2$ aparece $pq$ veces. Los otros son cero. Se cumple por tanto la identidad polinómica requerida tras sumar sobre los segmentos.

Queda el mínimo de la regla (6) de ALTURAS_POR_INTERVALOS. Sea $w$ la palabra total. En cada celda con pérdida positiva,
$$
 w_{v-1}+D_{u,v-1}=a_{j-1}+\sum_{i<h<j-1}a_h=D_{uv}.
$$
Es la razón para incluir siempre la columna de índice dos. Por el otro lado pedimos $w_{u+1}+D_{u+1,v}\ge D_{uv}$.

- Dentro de las $p$ repeticiones la pérdida siguiente es la misma.
- Al saltar a la fila de índice $i+1$ se pierde exactamente $a_{i+1}$ en la suma. Es el peso de esa fila.
- Al terminar las filas, $i=s-2$ y $j=s$. La pérdida es $a_{s-1}$. La primera columna pesa $a_2\ge a_{s-1}$.

Así vale el mínimo en todas las celdas. Las alturas producen el ideal puro. $\square$

## 4. Uso de las letras y límites

En cada producto se usan $(s-2)p+(s-1)q$ letras. Con $f=f_\tau$, tomamos $p=\lfloor\sqrt f\rfloor$, $q=\lfloor f/p\rfloor$ y $u=f-pq$. Si $u>0$ usamos el producto adicional $u$ por uno. Se tiene $p\le q\le p+2$.

- Si $q=p$ se gastan a lo sumo $s(2p+p)\le3s\sqrt f$ letras porque $u+1\le p$.
- Si $q=p+1$ se gastan a lo sumo $s(3p+1)\le3s\sqrt f$ letras porque $f\ge p^2+p\ge(p+1/3)^2$.
- Si $q=p+2$ se tiene $u=0$ porque $f<(p+1)^2$. Se gastan a lo sumo $s(2p+2)\le3s\sqrt f$ letras. Para $p\ge2$ basta $2p+2\le3p$ y para $p=1$ se usa $f=3$.

La suma de los gastos de todos los pesos acota en particular el gasto de cada uno. Esto prueba el corolario.

Al omitir la primera columna de un bloque, en la celda de $i=1$, $j=3$ se necesitaría recuperar $a_2$ con el peso de la última letra anterior al bloque y su pérdida. Por ejemplo, para $p=q=1$ y tipo ordenado $1,8,2$ quedarían solo dos letras, sin ninguna celda de pérdida positiva. Tampoco basta omitir la desigualdad de salida. Con tipo ordenado $1,1,7,1$ y $p=q=1$ la última fila pide 7 y la columna inicial aporta uno con pérdida cero. Se arregla permutando el tipo.

Con todas las multiplicidades uno la reserva de dos copias de una misma posición interior ya impide esta prueba para una recta de cuatro puntos. Las cotas son suficientes. No describen todas las palabras admisibles.

[Revisión independiente](REVISION_RECTAS_POR_FRECUENCIAS.md).
