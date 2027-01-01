# Puentes de pesos divisibles entre órdenes de las columnas

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos, simplificado y con
pesos enteros positivos dados por las multiplicidades. Fijemos
una recta $A$. Sus puntos son los centros. Los $e\ge2$ exteriores
tienen pesos $b_1,\ldots,b_e$ de suma $K$, mínimo $b_0$ y máximo
$b_*$. Llamamos simple a un centro cuando cada una de sus rectas
distintas de $A$ tiene dos puntos.

**Teorema candidato PPDV1.** Fijemos los pesos exteriores y un
conjunto finito no vacío $S$ de enteros positivos.
Escribamos
$$
                u=\min S,\qquad v=\max S,\qquad g=\gcd S .
$$
Supongamos
$$
          u\le b_0+1,\qquad g\mid b_i\quad(1\le i\le e) .         \tag{1}
$$
Pidamos además que se cumpla al menos una condición de las dos
siguientes.

* $v\ge b_*-1$.
* $K$ es suma de elementos de $S$, con repeticiones permitidas.

Si hay suficientes centros de cada peso de $S$, el vector $h$
de independientes de $N^*$ es una O-sucesión pura.
El §5 da una cota. No se restringen los demás pesos de centros,
las incidencias ni la cantidad de caídas.

**Corolario PPDV2.** Si $c$ divide todos los pesos exteriores,
basta que haya
$$
   1+P+P b_*/c+(P+1)(K/c+1),\qquad P=\binom e2 ,                \tag{2}
$$
centros de peso $c$. En efecto se toma $S=\{c\}$ y se usa
la segunda condición con $K/c$ sumandos iguales a $c$.

Extendemos el argumento de
[Sincronizar columnas](SINCRONIZAR_COLUMNAS_EXTERIORES.md), SCE.
Con pesos exteriores distintos ya no basta ordenar las alturas.
En cada banda hay que reordenar también los anchos, y la cantidad
de rectángulos usados de cada altura debe cuadrar por separado
para cada ancho. Para cambiar de orden usaremos una franja de
rectángulos con los lados intercambiados. El intercambio de
lados se usa también en
[Pulsos con divisor](PULSOS_CON_DIVISOR.md).
Aquí la franja no requiere ningún peso uno.

## 2. Descomponer la demanda

Elegimos un centro simple $p$. Los centros no simples son a lo
sumo $P$, porque cada uno usa una pareja de exteriores que no
puede usar ningún otro centro. Denotemos por $D$ la masa de los
centros distintos de $p$.

Para el punto $p$ usamos el tablero de
[Transversales acotadas](TRANSVERSALES_ACOTADAS.md), §2,
sin pedir una cota de masa transversal. Los rayos son cada
exterior y el conjunto $A\setminus\{p\}$.
Pongamos este último al final y fijemos un orden de los
exteriores, que numeramos según ese orden. Sean
$$
            E_i=\frac1g\sum_{j>i} b_j,\qquad T=E_1 .
$$
El tablero es un rectángulo de ancho $K$ y alto $D$ más la
escalera de alturas adicionales $gE_i$ en los anchos $b_i$.
La edad es la distancia a una marca avanzando hacia arriba o a
la derecha. Se requiere que todas sean finitas y que la cuenta
por edades sea la suma de los polinomios de las rectas que
evitan a $p$.

Usamos $[d]=1+\cdots+z^{d-1}$ con $[0]=0$.
Para una de esas rectas tomemos $d$ igual al peso de su centro
si lo tiene, y cero si no. Sea $L$ su conjunto de índices
exteriores. Su polinomio es
$$
                \sum_{i\in L}[b_i]\left[d+\sum_{j\in L,\ j>i} b_j\right].
                                                                    \tag{3}
$$
Basta usar la descomposición por rectángulos en el orden
fijado, dejando el centro último.
Un centro simple distinto de $p$ aporta en total
$[d]\sum_i[b_i]$.

Hagamos una lista $\ell$ por centro no simple, reuniendo
sus rectas distintas de $A$. Hagamos además otra lista
por cada recta sin centro. Para una lista de centro usamos
$d_\ell$ igual al peso de ese centro. Para las otras
$d_\ell=0$. Ponemos en la posición $i$ de la lista
$$
       t_{\ell i}=\frac1g\sum_{j\in L,\ j>i} b_j
$$
si el exterior $i$ aparece en el conjunto $L$ de alguna de las
rectas de la lista. En caso contrario ponemos cero.
Esto no es ambiguo, ya que para cada centro los grupos
exteriores particionan los índices. El polinomio pedido por
la lista es
$$
                     \sum_{i=1}^e [b_i][d_\ell+g t_{\ell i}].       \tag{4}
$$
Sea $B$ la cantidad de listas y pongamos
$h_\ell=\max_i t_{\ell i}$, $H=\sum_\ell h_\ell$.
La identidad importante vale **por índice**.
$$
     \sum_\ell t_{\ell i}=E_i,\qquad
     B\le P,\qquad H\le \sum_i E_i\le P b_*/g .                    \tag{5}
$$
En efecto cada pareja exterior aparece en una sola lista,
porque $p$ y los demás centros simples no usan parejas.
Cada lista usa al menos una.

## 3. Bandas de igual altura total en todos los anchos

Fijemos una palabra $W$ de elementos de $S$ de suma $V$
que cumpla
$$
                              g+V=mu                                \tag{6}
$$
para un entero $m\ge1$. Puede ser vacía. Existe porque
el subgrupo generado por $S$ módulo $u$ contiene $-g$.
Basta reducir los coeficientes de una combinación entera
módulo $u$ para hacerlos no negativos.

En una banda de una lista $\ell$ ordenamos los índices según
$t_{\ell i}$ no decreciente, con el ancho $b_i$ correspondiente.
En ese ancho apilamos, desde abajo, rectángulos con las alturas
que siguen. Se omiten las alturas nulas.

1. Una altura $d_\ell+g t_{\ell i}$.
2. $m(h_\ell-t_{\ell i})$ alturas $u$.
3. $t_{\ell i}$ copias de la palabra $W$ de alturas.

El total es $d_\ell+mu h_\ell$, independiente del índice.
La primera parte realiza (4) si las marcas de esquina superior
derecha se usan en cada rectángulo. Comprobamos esto en el §4.

Para terminar en la parte superior del tablero volvemos al orden
original de los exteriores. En el ancho $b_i$ apilamos primero
$T-E_i$ copias de $W$ y después $mE_i$ alturas $u$. El alto de
la pila es $VT+gE_i$. Por (5), entre todas las bandas de las
listas y este final hemos usado para cada índice $i$, además de
los términos de (4),
$$
 \begin{aligned}
    \sum_\ell m(h_\ell-t_{\ell i})+mE_i &= mH
                                  &&\text{alturas }u,\\
    \sum_\ell t_{\ell i}+T-E_i &= T &&\text{copias de }W .
 \end{aligned}                                                       \tag{7}
$$
Son exactamente los aportes de $mH$ centros simples de peso $u$
y $T$ veces los centros simples de la palabra $W$.
Hacen falta centros distintos para cada aparición, pero los
mismos centros sirven en todos los anchos. Estas cuentas
explican también la altura. Encima de la masa de los centros
usados aquí solo se agregan las alturas $gE_i$ requeridas.

## 4. Cambiar de orden sin acortar las edades

Numeramos desde uno. Dividimos el tablero en rectángulos y
marcamos la esquina superior derecha de cada uno.
A cada celda le asignamos la suma de coordenadas de esa esquina.
Basta que la suma no disminuya al subir ni al dar un paso a
la derecha. En efecto cada marca alcanzable tendrá suma al menos
igual a la asignada, y la distancia se obtiene restando la suma
de las coordenadas de la celda. Un rectángulo de ancho $a$ y alto
$b$ dará entonces $[a][b]$.

En una misma banda del §3 los cortes verticales entre los anchos
son fijos. Al subir se cumple la condición. Al cruzar horizontalmente
hacia el ancho siguiente, la abscisa del destino aumenta en ese
ancho, al menos $b_0$.

* En el primer rectángulo de una lista, el de la derecha llega
  por lo menos hasta la misma altura por el orden elegido.
* En los rectángulos de altura $u$ se suben a lo sumo
  $u-1\le b_0$ filas hasta la marca asignada.
* Las copias de $W$ que terminan arriba en una lista son un
  sufijo de las copias del ancho siguiente. Las que comienzan
  abajo en la parte final son un prefijo de las siguientes.
  En ambos casos, a la derecha hay un corte a la misma altura
  para cada extremo superior de esos rectángulos.

Así las sumas no disminuyen. Las comparaciones en la parte
final solo se requieren cuando existe la celda de la derecha.

Una banda ordinaria de altura $s$ usa el orden de anchos
exteriores que se elija, con un rectángulo por índice. Representa
un centro simple de peso $s$. Cuando dos bandas consecutivas
conservan el orden, el contacto vertical es inmediato.

Pongamos un puente justo antes de cada una de las $B$ bandas
de listas y otro antes de la parte final. El puente termina
con una banda ordinaria de altura $v$ en el orden de anchos
pedido por la banda que sigue. Para la entrada hay dos casos.

* Si $v\ge b_*-1$ el puente solo usa esa banda ordinaria.
  En efecto, respecto a la banda anterior, el extremo derecho
  puede retroceder desde una abscisa dada a lo sumo $b_*-1$
  posiciones. La altura aumenta en $v$ o más al pasar de
  una esquina a la siguiente.
* En el otro caso elijamos una palabra $R$ de elementos de
  $S$ con suma $K$. Debajo de la banda de altura $v$ coloquemos
  una cuadrícula con anchos $R$ y alturas los pesos exteriores,
  poniendo **primero $b_*$ desde abajo**. Su aporte es
  $$
                          \sum_{s\in R}\sum_i [s][b_i]
  $$
  contando repeticiones. Usa los centros simples de la palabra
  $R$ y el alto correcto $K$. Dentro de la cuadrícula todas
  las comparaciones se cumplen porque los cortes son comunes.
  Al entrar desde abajo se gana altura $b_*$ y el retroceso
  horizontal es a lo sumo $b_*-1$. Al salir hacia la banda
  ordinaria se gana $v$ y el retroceso es a lo sumo $v-1$,
  pues los anchos de $R$ son a lo sumo $v$.

En el primer caso se usa $R$ vacía para contar los centros
del puente. Los centros simples sobrantes, salvo $p$, se ponen
antes del primer puente en bandas ordinarias, siempre en el
mismo orden. Se cumplen todas las condiciones de contacto.
El histograma es el del §2 por (4), (7) y la cuenta de los
puentes. Así se obtiene la conclusión de PPDV1.

## 5. Reserva suficiente

Escribamos $n_s(W)$ y $n_s(R)$ para las cantidades de veces
que aparece $s$ en las dos palabras. Por (5), (7) y el §4,
basta tener, para cada $s\in S$, al menos
$$
 P+1+
 \frac{P b_*}{g}\,m\,{\bf1}_{s=u}
 +T n_s(W)
 +(P+1)\big(n_s(R)+{\bf1}_{s=v}\big)                              \tag{8}
$$
centros de peso $s$. Los primeros $P+1$ permiten excluir centros
no simples y elegir $p$. Se pueden usar en su lugar reservas
reales de centros simples, con $mH$ en vez de $mP b_*/g$ y
$B+1$ puentes. Las palabras solo dependen de $S$ y los pesos
exteriores. Para $S=\{c\}$ se toma $W$ vacía, $g=u=v=c$, $m=1$
y se permiten $K/c$ letras en $R$. Esto da (2). $\square$

## 6. Control auxiliar

El [programa](control_puentes_de_pesos_divisibles.py) verifica
182 geometrías con 2 a 8 exteriores y usa las reservas del
§5 según las cantidades efectivas. Hay ejemplos de los dos
tipos de puente. Se comprueban los destinos de cada rectángulo
mediante las distancias a marcas calculadas por recurrencia.
El histograma total se compara con los numeradores simétricos
de las transversales. Se recorrieron 1 075 listas, 155 951
marcas y 2 687 311 celdas. El control no interviene en la prueba.

El [registro](puentes_de_pesos_divisibles.log) se reproduce
con Python 3.12 y aserciones activas.

~~~sh
python3 -B control_puentes_de_pesos_divisibles.py | diff - puentes_de_pesos_divisibles.log
~~~
