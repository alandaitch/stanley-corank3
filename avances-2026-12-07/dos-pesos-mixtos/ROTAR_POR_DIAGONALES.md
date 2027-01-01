# Rotar por diagonales sin divisibilidad en el cambio de orden

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Consecuencia para una recta

Como en [Puentes de pesos divisibles](PUENTES_DE_PESOS_DIVISIBLES.md),
PPDV, usamos la simplificación de un matroide $N$ de rango tres
sin lazos. Los pesos de los puntos son las multiplicidades.
Los centros son los puntos de una recta $A$ y los $e\ge2$
exteriores son los demás. Un centro simple solo tiene rectas
de dos puntos fuera de $A$, es decir, entre las rectas que pasan
por él y son distintas de $A$. Sean $b_1,\ldots,b_e$ los
pesos exteriores, $K$ su suma y $b_*$ su máximo.

**Teorema candidato RPDG1.** Fijemos los pesos exteriores y
un conjunto finito no vacío $S$ de enteros positivos.
Sean $u=\min S$ y $g=\gcd S$. Supongamos
$$
                 u-g\le\min_i b_i,\qquad
                 g\mid b_i\quad (2\le i\le e).                       \tag{1}
$$
Si hay suficientes centros de cada peso de $S$, el vector $h$
de independientes de $N^*$ es una O-sucesión pura. El orden
de los exteriores en el enunciado es libre, de modo que
se permite una excepción a la divisibilidad. No hace falta
representar $K$ como suma de pesos de $S$.

**Corolario RPDG2.** Si $c$ divide todos los pesos exteriores
menos a lo sumo uno, basta que haya
$$
            P+1+P\lfloor b_*/c\rfloor+(P+1)K,\qquad
            P=\binom e2,                                            \tag{2}
$$
centros de peso $c$. El peso excepcional es arbitrario.
Ninguno de los dos resultados limita el número de caídas de $h$.

La novedad es un cambio de orden de rectángulos que admite
cualesquiera anchos y alturas. Se reemplaza el puente de PPDV
por ese cambio. La condición restante de divisibilidad se usa
en las listas de alturas, no en los cambios de orden.

## 2. Ley de la banda

En un tablero de celdas numeradas desde uno marcamos posiciones.
La edad mide la distancia a una marca avanzando arriba o a la
derecha. Asignamos a cada celda una marca alcanzable.
Sea $M$ la suma de las coordenadas de la marca asignada.
Pedimos que cada marca se asigne a sí misma y que $M$ no
disminuya al subir ni al avanzar hacia la derecha. Así cada
celda alcanza una marca más próxima en su destino asignado.
Su edad es $M$ menos la suma de sus coordenadas.

Para una lista $B$ de anchos positivos de suma $K$, sea $E_B(x)$
el primer extremo de intervalo mayor o igual a $x$, con
$1\le x\le K$. Los extremos son las sumas parciales.
Una banda de ancho $K$ y altura $H$ usa ordenadas locales
$1,\ldots,H$. Para entrar en el orden $B$ y salir en el
orden $B'$ basta cumplir, además de la regla de $M$,
$$
           E_B(x)\le M(x,1),\qquad
           M(x,H)\le H+E_{B'}(x).                                   \tag{3}
$$
Se pueden apilar bandas haciendo coincidir la salida con
la entrada siguiente. La traslación suma $H$ a la función
de la siguiente. Las comparaciones verticales nuevas se
deducen de (3), y las marcas asignadas siguen siendo
alcanzables.

Una banda ordinaria usa un rectángulo por ancho de $B$ y
una marca en cada esquina superior derecha. Entra y sale en
el mismo orden. Su histograma es
$$
          [H]\sum_{b\in B}[b],\qquad [b]=1+z+\cdots+z^{b-1}.
$$
Las sumas sobre una lista cuentan sus repeticiones.

**Lema candidato RPDG3.** Sea $B'$ el orden que resulta
de pasar un elemento $Y$ de $B$ al final, sin cambiar el
orden de los demás. Tomemos enteros positivos $c_1,\ldots,c_m$
con
$$
        L_j=\sum_{i<j}c_i,\qquad L_m<Y\le H=\sum_{i=1}^m c_i .
$$
Hay una banda que satisface (3) y tiene histograma
$$
                       \sum_{j=1}^m [c_j]\sum_{b\in B}[b].           \tag{4}
$$

Escribimos $B$ como un prefijo, el elemento $Y$ y la lista
$X_1,\ldots,X_q$. Sean $s_0=0$ y $s_i=\sum_{l=1}^i X_l$,
con $X=s_q$. A la derecha del prefijo usamos abscisas locales
de uno a $Y+X$. Los bloques horizontales de alturas $c_j$
se leen ahora **de arriba abajo**. En el prefijo se usan los
rectángulos ordinarios de cada bloque.

En la parte derecha ponemos en la fila superior del bloque
$j$ las marcas
$$
                     (L_j+s_i,H-L_j),\qquad 0\le i\le q,            \tag{5}
$$
omitiendo la de abscisa cero. Además marcamos $(Y+X,H)$.
Todas las de (5) están antes del extremo derecho porque
$L_j<Y$. Para una celda del bloque $j$ de abscisa local $x$
usamos la primera marca de (5) de ese bloque con abscisa
al menos $x$, o la marca adicional cuando no la hay.

Las marcas se asignan a sí mismas. La suma local en el destino es
$$
           H+\min\big(\{s_i:x\le L_j+s_i\}\cup\{X+Y\}\big).         \tag{6}
$$
Al subir, $L_j$ no aumenta, por lo que el mínimo no disminuye.
Al avanzar hacia la derecha tampoco disminuye.
El paso desde el prefijo cumple la regla, pues la última
columna del prefijo usa una ordenada a lo sumo $H$ y la
suma local de (6) es al menos $H$.
Arriba $L_1=0$, de modo que la salida de (3) es exacta.
Abajo, si se eligió $s_i$, se tiene $x\le L_m+s_i\le Y+s_i$.
Este último es un extremo del orden de entrada y es a lo sumo
$H+s_i$. Si se eligió la marca adicional, también vale (3).

Para contar las edades fijemos una fila a distancia $d$ de
la parte superior del bloque $j$, con $0\le d<c_j$.
En (6) restamos $x+H-L_j-d$. Las primeras $L_j$ celdas
dan $z^d[L_j]$. Las siguientes $X$ celdas dan
$z^d\sum_i[X_i]$. Las últimas $Y-L_j$ celdas dan
$z^{d+L_j}[Y-L_j]$. Los tramos extremos, juntos, dan
$z^d[Y]$. Sumando sobre $d,j$ y agregando el prefijo
resulta (4). Esto prueba el lema. $\square$

Para cambiar a cualquier orden dado, distingamos los elementos
incluso si sus pesos coinciden. Dejemos el primero del orden
deseado y movamos al final sucesivamente el segundo, el tercero
y así hasta el último, cada uno desde su posición actual.
Se puede omitir un movimiento si ya está al final. El primer
elemento deseado queda antes de todos los movidos y éstos
quedan en el orden pedido. Cada movimiento pide alturas
positivas hasta alcanzar $Y$, así que toda la transición se
hace con a lo sumo $K$ alturas de valor arbitrario.

## 3. Aplicación al tablero

Usemos el orden de (1), con la posible excepción en primer
lugar. Repetimos los §§2–3 de PPDV. Elegimos como punto $p$
un centro simple adicional. Cada entrada $t_{\ell i}$ se
calcula con suma de pesos de índice mayor que $i$, dividida
por $g$. Ninguna de esas sumas incluye el índice uno.
Por lo mismo son enteros los $E_i$ de PPDV y se mantienen
las cuentas (5) y (7) de esa nota. En su cota
$H\le P b_*/g$ se puede usar $P\lfloor b_*/g\rfloor$
porque cada sumando individual dividido por $g$ es entero
y hay $P$ parejas.

En cada banda de lista el orden de anchos se elige según
$t_{\ell i}$ no decreciente. Los cortes verticales entre
anchos están fijos en esa banda y se mantienen todas las
pilas del §3 de PPDV. Asignamos a cada celda la esquina
superior derecha de su rectángulo. Se cumple la regla de $M$
del §2 por los argumentos del §4 de PPDV con una modificación.
Al salir por la derecha de un rectángulo de altura $u$,
la ordenada de la esquina asignada puede bajar a lo sumo
$u-1$ en la misma fila. Pero todas las ordenadas de esquinas
de la banda son congruentes módulo $g$. Las primeras alturas
son $d_\ell+g t_{\ell i}$ y los demás sumandos pertenecen
a $S$. En la parte final se usan solo alturas de $S$.
En consecuencia el descenso, si lo hay, es a lo sumo $u-g$.
Esto basta por (1).

El borde superior de cada banda de lista tiene el mismo
orden que el inferior. Cumple (3) pues las marcas se hallan
en los extremos derechos de los respectivos anchos.
La parte final con la escalera solo requiere la desigualdad
de entrada, donde la primera fila exista. Cada columna no
vacía tiene su primera esquina en el extremo derecho de su
intervalo. Antes de cada una de esas bandas, incluida la
parte final, aplicamos el cambio de orden del §2 desde el
orden anterior. Se usa un centro simple por altura $c_j$.
Por (4), su contribución es exactamente la requerida por el
centro, con independencia de los cambios de orden.
Los centros simples sobrantes se ponen al principio en el
mismo orden de anchos, mediante bandas ordinarias.
Se pueden determinar primero todos los movimientos necesarios,
fijando también el orden inicial, y después poner las bandas
de los sobrantes.

## 4. Cantidades

Tomemos $W$ y $m$ como en (6) de PPDV. Para evitar ambigüedad,
$m$ aquí es el entero de aquella identidad aritmética.
Sea $T=\sum_{i>1}b_i/g$ y sea $n_s(W)$ la cantidad de veces
que aparece $s$ en $W$. Para cada $s\in S$ basta disponer de
$$
 P+1+
       P\lfloor b_*/g\rfloor m\,{\bf1}_{s=u}
       +T n_s(W)+(P+1)K\,{\bf1}_{s=u}                               \tag{7}
$$
centros de peso $s$. Los primeros $P+1$ permiten descartar
los no simples y elegir $p$. Los dos sumandos siguientes
cubren (7) de PPDV. El último da para los $P+1$ cambios
de orden posibles, usando $u$ en todos ellos.
También se pueden consumir hasta $(P+1)K$ centros simples
sobrantes de pesos arbitrarios para los cambios en vez de
ese último sumando. Se concluye RPDG1 por el criterio del
tablero usado en PPDV. Con $S=\{c\}$ se tiene $u=g=c$,
$W$ vacía y $m=1$. Esto da RPDG2. $\square$

## 5. Control auxiliar

El [programa](control_rotar_por_diagonales.py) usa la función
de generación de líneas del [control de PPDV](control_puentes_de_pesos_divisibles.py).
En 4 800 movimientos aislados calcula las distancias por
comparación con todas las marcas alcanzables y comprueba (3)
y (4) en 455 850 celdas. Además ensambla 147 tableros con
5 129 movimientos, 108 737 marcas y 3 414 231 celdas.
En ellos obtiene las edades mediante la recurrencia de las
vecinas y compara el histograma con el numerador de las
transversales, incluidas las de los centros simples consumidos
en los cambios de orden.

El [registro](rotar_por_diagonales.log) se reproduce con
Python 3.12 y aserciones activas.

~~~sh
python3 -B control_rotar_por_diagonales.py | diff - rotar_por_diagonales.log
~~~
