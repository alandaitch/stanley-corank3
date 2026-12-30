# Exteriores y caídas en corrango tres

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado conjunto

Quitamos los colazos de un matroide de corrango tres.
Llamamos $h$ al vector de independencia del matroide restante.
Al reponer los colazos se omiten los ceros finales.
El dual $N$ tiene rango tres y no tiene lazos. Su simplificación
tiene $m$ puntos, cada uno con peso $a_x$ igual al tamaño de su
clase paralela. Sea $e$ la menor cantidad de puntos fuera de
una recta. La masa $w_L$ de una recta es la suma de los pesos
de sus puntos. Se incluyen las rectas de dos puntos.
Sean $n$ la masa total y $r=n-3$ el rango de $N^*$.

Una caída estricta es un índice $1\le i\le r$ con $h_i<h_{i-1}$.
Una O-sucesión pura cuenta en cada grado los monomios distintos
que dividen a alguno de una lista finita de monomios de un
mismo grado.

**Teorema EXCF1.** Para todo entero fijo $k\ge1$ existe $B(k)$
tal que si $h$ tiene a lo sumo $k$ caídas estrictas y $e\ge B(k)$,
entonces $h$ es una O-sucesión pura. Los pesos son arbitrarios.

En efecto, si no existiera $B(k)$ habría una sucesión de
contraejemplos con $e\to\infty$, luego también $m\to\infty$.
Tomemos una subsucesión en la que $e/m$ tenga límite.

* Si el límite es positivo, desde cierto término $e\ge\epsilon m$
  para algún $\epsilon>0$. Se aplica ITO1 de
  [Islas en el tablero ordinario](ISLAS_EN_EL_TABLERO_ORDINARIO.md)
  con cota de caídas $\max(k,2)$.
* Si el límite es cero se aplica RCLA1 de
  [Recta con exterior divergente](RECTA_CON_EXTERIOR_DIVERGENTE.md).

Ambas conclusiones contradicen la elección de la sucesión.
Las dos usan [Tablero de frecuencias](TABLERO_DE_FRECUENCIAS.md).
El primer caso trabaja con rayos artificiales. El segundo elige
un punto real en una recta con la mayor cantidad de puntos y
comprime parte de ella. En los dos casos, para las rectas grandes,
se recortan regiones de edades altas pero se deja una contribución
de masa acotada que permite controlar las cuentas restantes.

El resultado quita la hipótesis de muchos puntos de peso uno
de [Exterior sin cota](EXTERIOR_SIN_COTA.md). No da un umbral
efectivo. Por sí solo tampoco da un número finito de posibles
contraejemplos para $k$ fijo, pues pueden quedar acotados los
puntos exteriores a una recta y crecer la longitud de esa recta.

## 2. Criterio por familias de rectas

Para un entero $s$ con $3\le s\le n-1$ pongamos
$$
      b_x=\min(a_x,s),\qquad n'=\sum_x b_x,\qquad
                         w'_L=\sum_{x\in L}b_x .
$$
El vector $h$ tiene a lo sumo $s-2$ caídas si y solo si para
cada familia $\mathcal F$ de al menos dos rectas distintas
$$
          \sum_{L\in\mathcal F}w'_L-n'\le (|\mathcal F|-1)s.        \tag{1}
$$
Basta en efecto verificar la familia de todas las rectas con
$w'_L>s$, cuando son al menos dos.

Por [Diferencias](DIFERENCIAS.md), §§2 y 3, las diferencias
negativas forman un segmento final y en grado $r-(s-2)$,
incluido el grado cero con $h_{-1}=0$, la diferencia es
$$
                      n'-s-\sum_L(w'_L-s)_+ .
$$
Esto da la equivalencia al maximizar $\sum_{L\in\mathcal F}(w'_L-s)$.
Las familias vacía y de un miembro cumplen siempre la cota
porque $n'\ge s$ y $w'_L\le n'$. Se puede leer el lado izquierdo
de (1) como la suma de $b_x$ por cada incidencia de un punto
después de la primera en la familia, menos la masa recortada de
los puntos no cubiertos. No se debe omitir esa última resta
al usar la equivalencia.

**Corolario EXCF2.** Dados enteros fijos $l\ge0$ y $c\ge2$,
si a lo sumo $l$ rectas tienen masa mayor que $c$, basta que
$e$ sea suficientemente grande en función de $l,c$ para que
$h$ sea una O-sucesión pura. En las rectas excepcionales se
permiten masas arbitrarias.

Supongamos primero que todos los pesos son a lo sumo $c$.
Tomemos $s=\max(3,c,\lceil lc/2\rceil)$. Podemos exigir
$e$ lo bastante grande para tener $n>s$. Hay a lo sumo $l$
rectas de masa mayor que $s$. En una familia de $u\ge2$
de ellas, el peso contado después de la primera incidencia
es a lo sumo $c\binom u2$, pues un punto de multiplicidad
$i\ge1$ en esa familia aporta a lo sumo $c\binom i2$ y cada
par de rectas tiene a lo sumo un punto común. Como
$c\binom u2\le(u-1)s$, vale (1). Aplicamos EXCF1 con $k=s-2$.

Por último, si existe un punto $p$ de peso superior a $c$,
todas las rectas por él son excepcionales. Si hubiera otro
punto así, fuera de la recta que los une habría a lo sumo
$(l-1)^2$ puntos por las intersecciones de las demás rectas de
los dos haces. Tomemos $e>(l-1)^2$. Entonces todos los puntos
salvo $p$ pesan a lo sumo $c$. Cada recta que evita a $p$ corta
a cada rayo de $p$ en a lo sumo un punto y por ello tiene masa
a lo sumo $lc$. Usamos [Transversales acotadas](TRANSVERSALES_ACOTADAS.md),
TACT1, con una cota fija suficiente. Esto completa la prueba.

## 3. Control auxiliar

[Programa](control_exteriores_y_caidas.py) y
[registro](exteriores_y_caidas.log). Se compara (1) con la
cantidad de caídas obtenida por conteo de conjuntos independientes
en ejemplos pequeños. También se controlan las cotas del corolario.
La reducción por subsucesiones es a mano.
