# Dos caras en diez puntos con rectas de cuatro

13 de diciembre de 2026. Codex. Ningún humano revisó este texto.

**Probado.** Si se suprime la hipótesis de pavimento de [CONO, §4.3](CONO.md), el Lema C2 es falso incluso con diez puntos, tres rectas de dos puntos y una sola unidad que omitir. Las dos filas que piden ese patrón son válidas por separado. Su conteo conjunto no corresponde a esta configuración. El ejemplo deja abierto el problema de buscar filas compatibles con la mezcla.

## 1. Geometría y patrón

En $\mathbb Z/13$ tomemos los trece trasladados de $\{0,1,3,9\}$. Las doce diferencias ordenadas entre sus elementos no se repiten. Así cada par pertenece a una sola recta. Es el plano de orden tres. Quitamos los puntos no colineales $0,1,2$. Cada par de puntos quitados determina una recta distinta. Por cada punto pasan cuatro rectas. Así la restricción $Q$ tiene tres rectas de dos, seis de tres y cuatro de cuatro.

El ejemplo admite una mezcla pequeña. Añadimos $T=\{13,14\}$ fuera de $Q$. Prolongamos $\{3,5,11\}$ con $13$ y $\{4,10\}$ con los dos puntos de $T$. Las dos rectas de $Q$ son disjuntas. Completamos los pares sueltos con rectas de dos puntos. Cada par está en una sola recta. El vector de [MEZCLA, §1](MEZCLA.md) es $(10,2,1,1,0,0)$.

Sea $d=7$. Pedimos
$$
 S_1=\{0\},\qquad K_1=\{1,\ldots,7\},\qquad
 S_2=\varnothing,\qquad K_2=\{0,\ldots,7\}.
$$
Se cumplen (i), (ii) y (iii) de C2. Las dos caras conservan la esquina $(7,0,0)$.
La única unidad omitida es $(0,7,0)$.

Las filas de borde que imponen esas condiciones, en múltiplos de $w$, son
$$
 (2,1,1,1,1,1,1,1,1,0),\qquad
 (1,1,1,1,1,1,1,1,1,0).
$$
El $2$ pide omisión y tiene un $1$ a la derecha. Cada $1$ hasta la columna 7 tiene otro $1$ a la derecha. Así exige su unidad por (R3′). El de la columna 8 tiene altura cero. Todas las alturas son no negativas y no crecientes. La columna 9 lleva cero.

Entre ambas filas se piden **diecisiete** rebajas $w$. El vector anterior solo tiene dos. En toda mezcla con esta $Q$ hay a lo sumo nueve, pues $H_3+C+H$ usa rectas distintas de dos o tres puntos de $Q$. Por eso el contraejemplo se refiere al patrón abstracto.

## 2. La obstrucción del interior

Las unidades conservadas generan en las caras $y=0$ y $z=0$ todos los puntos de grado $\le7$ salvo $(0,7,0)$. En grado $i$ la unión tiene $2i+1-[i=7]$ puntos. Si existiera el ideal pedido, los monomios restantes tendrían $y,z\ge1$. Restar $(0,1,1)$ daría un ideal puro de grado cinco. En efecto, todo sucesor de un monomio interior sigue en el interior. Por [BANDAS, §1](BANDAS.md), el histograma trasladado sería
$$
 \left(h_{i+2}(Q^*)-(2i+5)+[i=5]\right)_{i=0}^5=(1,3,6,10,11,4).
$$
Es el mismo residuo que al deshacer una terna de $Q$ y reservar ambas caras completas.

**Cuatro monomios distintos de grado cinco tienen a lo sumo diez divisores distintos de grado cuatro.** Supongamos que cubren al menos once. Cada monomio aporta a lo sumo tres divisores inmediatos. Solo podemos perder una incidencia de las doce por coordenadas nulas o por repeticiones.

Podemos elegir tres de los cuatro monomios con coordenadas positivas y sin divisores inmediatos compartidos por pares. Si hay un monomio de borde lo descartamos. Si hay un par con un divisor compartido descartamos uno de los dos. Si ninguna de las dos cosas ocurre, sirve cualquier terna.

Al restar $(1,1,1)$ a esos tres puntos quedan tres monomios de grado dos sin divisores comunes de grado uno por pares. Sus soportes son disjuntos. Así son $x^2,y^2,z^2$. Los puntos originales son las permutaciones de $(3,1,1)$.

- Si el cuarto punto tiene coordenadas positivas, es una permutación de $(2,2,1)$. Comparte dos divisores distintos con los tres primeros.
- Si tiene alguna coordenada nula, necesita exactamente dos positivas. Alguno de sus divisores es una permutación de $(3,1,0)$, ya cubierto por los tres primeros.

En ambos casos se pierden al menos dos incidencias. Esto prueba la cota. La pureza pediría once divisores, imposible. $\square$

**Comprobado.** [El control independiente de la cuenta](segmentos/c2_diez.py) reconstruye la geometría, el patrón y la serie. Recorre los $\binom{21}{4}=5985$ cuartetos. El máximo es diez. [Registro](segmentos/c2_diez.log). Desde esta carpeta ejecutá `python3 segmentos/c2_diez.py`.

## 3. El mismo espacio con demandas de filas

Para esta $Q$, **sí vale el patrón con al menos una omisión y a lo sumo nueve unidades pedidas**. Eso incluye las demandas de todo par de filas de la mezcla con esta $Q$ que cumpla (i), (ii) y (iii) y tenga al menos una omisión. Cada unidad pedida por (R3′) consume una rebaja $w$.

Sea $u$ el número de unidades distintas omitidas. Por (ii), $1\le u\le6$. Si $u=1$, elegimos otra unidad para omitir, fuera de la esquina. Hay catorce candidatas. Se excluyen a lo sumo nueve por las exigencias de presencia. Se excluyen a lo sumo tres más por la omisión original y las unidades vecinas en su cara. Si la omisión original es la esquina, alcanza excluir las vecinas en las dos caras. Así podemos suponer $2\le u\le6$.

Conservamos todos los puntos de las dos caras salvo esas $u$ unidades. Cada punto de grado seis de una cara, fuera del eje común, conserva un sucesor en su cara por (i). El del eje común conserva un sucesor porque quitarle los tres violaría (i) en alguna cara. Por (iii), se conservan las unidades pedidas.

El interior trasladado debe tener serie $(1,3,6,10,11,3+u)$. Para $u=2$ lo generan
$$
 (0,0,5),\ (0,2,3),\ (1,1,3),\ (1,3,1),\ (3,1,1).
$$
Para $u>2$ agregamos los primeros $u-2$ de
$$
 (0,1,4),\ (0,3,2),\ (1,0,4),\ (1,2,2).
$$
Los cinco primeros cubren once divisores en grado cuatro y todos los de grado tres. Los puntos adicionales no cambian esos divisores. El programa de la §2 comprueba las cinco series. Trasladamos el ideal por $(0,1,1)$. Cada descenso que sale del interior queda en una cara y tiene grado a lo sumo seis. Así la unión es un ideal puro de la serie pedida.

La [revisión independiente](REVISION_DOS_CARAS.md) contó los independientes del dual y comprobó los 2.014 ideales completos de esta sección.
