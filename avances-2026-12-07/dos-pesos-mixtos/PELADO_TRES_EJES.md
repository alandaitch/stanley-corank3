# Cuatro capas impiden el pelado en tres ejes

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

**Teorema candidato a mano.**
En todo plano proyectivo finito de orden $q\ge19$ hay pesos enteros positivos que impiden completar el pelado en tres ejes.
Se permite elegir libremente el punto, el eje y el orden de los rayos en cada paso.
El ejemplo usa el plano completo, sin suprimir puntos.
Para $q=19$ tiene 381 puntos.

El pelado aplica repetidamente la [regla W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md), §1.
Se quita una clase paralela completa por paso.
Al reconstruir se traslada el ideal anterior sobre un eje por el peso de la clase.
Se rellena la franja con copias de la escalera pura de la contracción.
La escalera se obtiene ordenando los rayos de los puntos restantes.
Se continúa el pelado hasta dejar un conjunto colineal.
Para los pesos del §3, la última capa siempre conserva todos sus puntos salvo a lo sumo tres.
En particular se pueden exigir al menos $q(q-13)-3$ puntos en el núcleo final.

La idea parte de [Dos rectas pesadas](DOS_RECTAS_PESADAS.md).
Usaremos dos restricciones que siguen valiendo pese a los desplazamientos entre dos usos del mismo eje.
La primera impide cambiar a una capa inferior.
La segunda impide empezar demasiadas veces por las capas inferiores.
Juntas exigirían cuatro ejes.

El resultado deja abierta la existencia de ideales puros.
Tampoco excluye combinar un número menor de pasos con otro método en un núcleo grande.

## 2. Dos usos de un eje

Lea los centros en orden de eliminación.
En el paso de un centro $p$ de peso $a_p$, agrupe los puntos todavía presentes distintos de $p$ por sus rectas con $p$.
Cada grupo no vacío es un rayo.
Si la masa total de los rayos es $M$, cada prefijo propio no vacío de masa $c$ aporta a la escalera un rectángulo de lados $c,M-c$.
Los lados se miden desde cero en las dos coordenadas transversales.
El corte es $c$.

Sean $p,u$ dos usos sucesivos de un eje.
Se admiten pasos intermedios por los otros dos ejes.
Forme los conjuntos $V,W$ de puntos intermedios eliminados respectivamente por la primera y la segunda coordenada transversal.
Use $w$ para la suma de pesos.
Por cada prefijo propio no vacío $X$ de rayos de $u$, debe haber un prefijo propio no vacío $Y$ de rayos de $p$ con
$$
            w(V\cup X)\le w(Y)\le w(V\cup X\cup\{u\}).                 \tag{1}
$$
Aquí los prefijos denotan uniones de puntos.
En efecto, la proyección del bloque de $u$ aporta el rectángulo correspondiente trasladado por $(w(V),w(W))$.
Para cubrir su esquina superior derecha en la escalera de $p$ se necesita un rectángulo que la contenga.
Las masas de los rayos en ambos pasos difieren en $w(V)+w(W)+a_u$.
Al comparar los dos lados resulta (1).
El sentido del eje transversal se mantiene fijo al comparar ambas escaleras.
Si se permutan los ejes del ideal anterior al montarlo, lea todos los pasos en las coordenadas del ideal final.
Se puede invertir la lista de rayos para intercambiar las dos coordenadas.

## 3. Capas y pesos

Fije un punto $o$.
Parta las $q+1$ rectas por $o$ en cuatro familias.
La primera tiene al menos dos rectas.
Cada otra familia tiene al menos seis.
Sea $L_i$ la unión de las rectas de la familia $i$, sin $o$.
Agregue $o$ a $L_1$ únicamente.
Las cuatro capas particionan los $s=q^2+q+1$ puntos.

Para cada conjunto de puntos escriba una lista de dígitos.
Recorra las capas en orden $1,2,3,4$.
En cada una escriba primero cuántos puntos elegidos contiene.
Después escriba un indicador por punto de esa capa, en un orden fijo.
Use base $s+1$, desde el dígito más significativo.
El peso de un punto es el entero de la lista de su conjunto unitario.
Todas las sumas de subconjuntos se leen sin acarreos.
Así comparar masas equivale a comparar listas lexicográficamente.

Ponga $S_i=L_i\cup\dots\cup L_4$.
Si $u\in L_j$, los dos extremos de (1) coinciden en todas las capas anteriores a $j$.
Por ello $Y$ y $V\cup X$ contienen exactamente los mismos puntos de esas capas.
En la capa $j$ sus cantidades difieren en cero o uno, con la cantidad de $Y$ mayor o igual.

## 4. Un eje ya usado en una capa superior

**Primera restricción.**
Suponga $u\in L_j$ con $j\ge2$.
Al quitar $u$ suponga que ya se quitaron a lo sumo tres puntos de $L_j$.
El uso anterior del mismo eje, si existe, no puede ser un punto $p$ de fuera de $S_j$.

En el paso de $u$, cada recta por $u$ conserva al menos dos puntos de $L_j$ distintos de $u$.
La recta por $o$ conserva al menos $q-4$.
Cualquier otra corta todas las rectas de la familia $j$ en puntos distintos.
Se descuentan el propio $u$ y hasta tres eliminados.
Quedan al menos $6-1-3=2$.
Cada rayo tiene por tanto masa mayor que $a_u$ por el dígito de cantidad.

Las $q$ ventanas de (1) son disjuntas y están en orden.
El paso de $p$ tiene a lo sumo $q$ cortes.
Así tiene exactamente $q$ y se emparejan los prefijos del mismo índice.
Llame $P_k,U_k$ a las cantidades de puntos de $L_j$ en los primeros $k$ rayos de $p,u$.
Ponga $v=|V\cap L_j|$ y $b=|W\cap L_j|$.
Por el §3,
$$
              0\le P_k-U_k-v\le1\qquad(1\le k\le q).
$$
En el índice cero la diferencia es $-v$.
En el índice $q+1$ vale $1+b$ por el total de puntos eliminados entre ambos estados, incluido $u$ y excluido $p$.
Por resta, cada rayo de $p$ contiene al menos tantos puntos de $L_j$ como el correspondiente de $u$, menos uno.
Esto vale también en los dos extremos.
En particular cada rayo de $p$ contiene algún punto de $L_j$.

Si $p\notin S_j$ y $p\ne o$, su recta con $o$ carece de puntos de $L_j$.
Para $p=o$ sirve cualquier recta de la primera familia.
En ambos casos, esa dirección debe dar un rayo de $p$ por haberse usado las $q+1$ direcciones.
Resulta una contradicción.

## 5. Dos usos en capas inferiores

**Segunda restricción.**
Fije $i<4$.
Mientras se hayan eliminado a lo sumo tres puntos de $L_i$, no se pueden eliminar cuatro de $S_{i+1}$.

En efecto, si se eliminaran cuatro, un eje aparecería al menos dos veces entre ellos.
Si entre esas dos apariciones hay un uso del eje fuera de $S_{i+1}$, considere el primer retorno desde fuera.
El punto de retorno está entre los primeros cuatro de su propia capa $L_j$ con $j>i$.
El paso anterior de ese eje estaría fuera de $S_{i+1}$ y por tanto fuera de $S_j$.
Esto viola la primera restricción.
Así podemos tomar dos usos consecutivos $p,u$ de un mismo eje, ambos en $S_{i+1}$.

Elija dos rectas de la familia $i$.
Cada una de las $q$ rectas por $p$ distintas de $po$ corta a esas dos en puntos distintos de $o$.
Se obtienen $q$ parejas disjuntas de puntos de $L_i$.
Al llegar al paso de $u$, sobreviven completas al menos $q-3$ parejas.
A lo sumo una de sus rectas por $p$ contiene a $u$.
Elija una pareja sobreviviente en otra recta.

En $p$ los dos puntos están en un mismo rayo.
En $u$ están en rayos distintos.
Tome un prefijo propio no vacío $X$ de $u$ que los separe.
Ninguno está en $V$ porque ambos sobreviven.
La igualdad sobre $L_i$ exigida por (1) y el §3 obligaría a separarlos en el prefijo $Y$ de $p$.
Es imposible.

## 6. Cuatro usos incompatibles

Suponga que se consigue eliminar cuatro puntos de $L_4$.
Para cada capa donde se alcance esa cantidad, sea $t_i$ el instante de su cuarta eliminación.
Por la segunda restricción, la existencia de $t_{i+1}$ implica que $t_i$ existe y es anterior.
Por tanto $t_1<t_2<t_3<t_4$.
Para $i<j$, suponga que se usa el mismo eje en $t_i$ y $t_j$.
Desde $t_i$ hasta $t_j$ debe haber una primera entrada de ese eje en $S_j$.
Ocurre en una capa $L_k$ con $k\ge j$, a más tardar en $t_j\le t_k$.
El uso precedente del mismo eje está fuera de $S_j$, luego fuera de $S_k$.
Contradice la primera restricción.
Por tanto los cuatro instantes requieren ejes distintos.

En consecuencia quedan al menos $|L_4|-3$ puntos de esa capa.
Al tomar familias de tamaños $2,6,6,q-13$, quedan al menos $q(q-13)-3>q+1$ puntos.
Más generalmente $|L_4|-3\ge6q-3>q+1$ con las condiciones del §3.
Por tanto el núcleo no puede ser colineal. $\square$

El argumento de los cuatro instantes y la cota del núcleo se precisaron durante la revisión.

## 7. Control

El [programa](control_pelado_tres_ejes.py) usa planos sobre cuerpos primos de órdenes 19 y 23.
Consulte el [registro](pelado_tres_ejes.log).
Verifica la unicidad de la recta por dos puntos, las escalas de pesos y las cotas de los rayos.
Para cada capa superior del §5 recorre todos los pares ordenados de centros inferiores distintos.
En sus dos rectas elegidas cuenta las parejas separadas por el segundo centro.
Quedan $q$ si ambos centros están alineados con $o$ y $q-1$ en caso contrario.
Los recorridos tienen 181260 y 443256 casos, contando la capa elegida.
Las cotas del núcleo son 111 y 227 puntos respectivamente.
Los controles son ilustrativos.
La prueba es a mano.
