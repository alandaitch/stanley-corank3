# Ternas con cualquier número de pesos y cupos por tipo

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres con rectas de hasta tres puntos. Sean $v_1<\cdots<v_r$ los pesos enteros positivos y $m_a$ la cantidad de puntos de peso $v_a$. Llamamos $T_{abc}$ a la cantidad de ternas de pesos $v_a,v_b,v_c$ para $a\ge b\ge c$. Contamos también los tipos con índices repetidos.

**Teorema.** Elegimos enteros $t_{bc}\ge0$ para $r\ge b\ge c\ge1$. Pedimos
$$
 2t_{aa}+\sum_{c<a}t_{ac}+\sum_{b>a}t_{ba}\le m_a
 \qquad(1\le a\le r). \tag{1}
$$
Escribimos $M_a(c)=m_a-\sum_{\ell<c}t_{a\ell}$ para $a\ge c$. Basta que
$$
 \begin{aligned}
 T_{abc}&\le t_{bc}M_a(c) &&(a>b\ge c),\\
 T_{bbc}&\le t_{bc}M_b(c)-\tbinom{t_{bc}+1}{2} &&(b>c),\\
 T_{ccc}&\le t_{cc}M_c(c)-t_{cc}(t_{cc}+1). &&
 \end{aligned} \tag{2}
$$
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura. Se permiten todos los tipos al mismo tiempo. No hay hipótesis sobre las razones entre pesos.

**Corolario.** Sea $m=\min_a m_a$. Para cualquier entero $t\ge1$ con $(r+1)t\le m$ basta que cada tipo tenga a lo sumo
$$
 t(m-rt-1)
$$
ternas. En particular, si cada peso aparece al menos $2rt+1$ veces, basta admitir hasta $rt^2$ ternas de **cada** tipo.

En efecto se toma $t_{bc}=t$. Cada $M_a(c)$ es al menos $m-(r-1)t$ y la mayor de las dos restas de (2) es $t(t+1)$. Para $r$ fijo y $m$ grande se puede tomar $t=\lfloor(m-1)/(2r)\rfloor$. La cota por tipo dividida por $m^2$ tiende a $1/(4r)$.

La prueba es a mano. No hay que enumerar geometrías ni ordenar puntos según sus incidencias.

## 2. La palabra de pesos

Usamos [ALTURAS_POR_INTERVALOS, §4](ALTURAS_POR_INTERVALOS.md). Por cada terna el lado derecho de (5) de esa nota recibe exactamente
$$
 [v_a]_x[v_b]_x[v_c]_x .
$$
En efecto en la palabra de puntos solo contribuye el par de extremos de la terna. La recta tiene un único interior. En la construcción nueva podremos pagar el mismo producto con otro par, sin pedir las incidencias originales. Trabajamos con letras de índice $a$ y masa $v_a$.

Reservamos $t_{bc}$ bloques consecutivos de dos letras $(c,b)$ para cada $b\ge c$. Se usan letras distintas por bloque. Alcanza por (1). Las demás letras van al principio de la palabra por índices no decrecientes. Después vienen todos los bloques por $c$ **decreciente** y, para un mismo $c$, por $b$ **decreciente**.

En un bloque $(c,b)$, sea $j$ la posición de $b$. Podemos elegir como extremo $i$ cualquier posición **anterior al bloque** de índice $a\ge b$. En particular $i\le j-2$. La letra inmediatamente siguiente a $i$ tiene índice al menos $c$.

- Si sigue dentro del prefijo sin bloques, su índice es al menos $a$.
- Si está en un bloque anterior, ambas letras de ese bloque tienen índice al menos $c$.
- Si está en el bloque actual, tiene índice $c$.

Escribimos $w_i$ para el peso en la posición $i$. En cada celda $(i,j)$ elegida pedimos pérdida $D_{ij}=v_c$. Dejamos las demás a cero. En particular $D_{i,j-1}=0$ porque una primera posición de bloque nunca es una segunda posición. Luego
$$
 \min\{w_{i+1}+D_{i+1,j},\ w_{j-1}+D_{i,j-1}\}=v_c.
$$
Es la regla de alturas (6) de la nota citada. Se cumple para **cualquier subconjunto** de las celdas permitidas. Se puede volver a usar una misma posición $i$ en otros bloques. También puede ser una letra de un bloque anterior, incluso si ya fue extremo derecho de una celda elegida.

## 3. Cantidad de celdas

Cada celda permitida paga un único tipo. Su extremo izquierdo fija $a$ y su bloque fija $(c,b)$. Contamos las opciones.

Si $a>b$, todas las letras de índice $a$ aparecen antes de cada bloque $(c,b)$ salvo las destinadas a bloques $(\ell,a)$ con $\ell<c$. En efecto los bloques de primera letra $a$ ya pasaron, y los de forma $(c,a)$ también. Quedan $M_a(c)$ opciones por bloque.

Para $a=b>c$, numeremos los $t_{bc}$ bloques desde el final, empezando por uno. Ante el de número $k$ faltan, además de las letras destinadas a mínimos menores, las $k$ letras de índice $b$ de ese bloque y los posteriores de su tipo. Hay $M_b(c)-k$ opciones. Para $a=b=c$, los bloques $(c,b')$ con $b'>c$ ya pasaron. Ante el bloque $(c,c)$ de número $k$ quedan $M_c(c)-2k$ opciones.

Al sumar salen exactamente los tres cupos de (2). Elegimos $T_{abc}$ celdas de cada tipo. No hay superposiciones entre tipos. La igualdad polinómica (5) de ALTURAS_POR_INTERVALOS se cumple término por término tras reagrupar por tipos. El §4 de esa nota da el ideal puro. $\square$

## 4. Alcance y obstrucción

Con tres pesos y solo ternas de tres colores basta $t_{21}=\min(m_1,m_2)$ y los demás cero. En efecto $T_{321}\le m_3\min(m_1,m_2)$ por los pares de puntos. Esto da una prueba corta para este caso sin ternas internas. [ARCOIRIS_TRES](ARCOIRIS_TRES.md) permite además geometrías internas arbitrarias.

Con todos los pesos distintos, una terna con índices $a>b>c$ obliga a reservar las letras $b,c$. Por ejemplo, las dos ternas de índices $5,3,1$ y $4,3,2$ exigirían dos veces la única letra de índice tres. No repiten ningún par. No pueden cumplir (1) y (2). Esto limita el reparto prescrito. No excluye otra elección de extremos en la regla de alturas.

[Revisión independiente](REVISION_TERNAS_POR_FRECUENCIAS.md).
