# Intervalos por resta de filas

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

Use las hipótesis de [Integridad con cuatro exteriores en rango completo](INTEGRIDAD_CON_CUATRO_EXTERIORES.md),
en adelante IC, cambiando la cota de tamaño de la recta máxima.

**Teorema candidato a mano.** Con $K\ge5$ y $2K>3r-4$, si $d=r+1$
y $\operatorname{rg}D=d$, todo certificado real para los pesos enteros
sin relaciones cortas de IC tiene sitios enteros.

Para $r\le4$ se aplica IC. Suponga $r\ge5$.
Se tiene $K\ge r+1$ y esto basta para los casos 1, 2 y 3 de IC, §1.
En el caso 4 trabajaremos primero con la sola cota $K\ge r+1$.
Puede ocurrir en las estimaciones que alguna fila exterior no sea un
intervalo de unos. La reduciremos mediante una operación entera.

## 2. Coeficientes de cero o uno

Conserve todas las notaciones de IC, §§2–3, en particular
$$
  W_{kj}=\delta_j-Q_k\gamma_j=Q_j-1+(1-Q_k)\gamma_j\ge0
  \qquad (k\le j).
$$
Los coeficientes de los exteriores son no negativos por $K\ge r+1$.
La misma estimación diagonal da
$$
 (K-1)\sum_{x\notin L}\binom{c_{xj}}2\le (Q_j-1)(1-\gamma_j).
$$
Un coeficiente mayor que uno obligaría a $K=r+1$, $Q_j=r+1$,
$\gamma_j=0$, con un coeficiente dos y todos los demás uno.
En efecto $\sum_x\binom{c_{xj}}2\ge\max(1,Q_j-r)$ en este supuesto.
Se requiere igualdad y solo $K-1$ haces anclados.
Así $L$ termina en $p\in L$ y $U$ es una recta por $p$.
Si todos los exteriores pertenecen a $U$, su camino usa un paso de $j$
y el destino $B$ ya aporta $\delta_j=r$ unidades adicionales.
Si no, hay un único exterior $y$ de coeficiente uno fuera de $U$.
Su recta con el exterior de coeficiente dos da un exceso positivo,
por la cuenta de IC, final del §3. Esto descarta la igualdad.

## 3. Caracterización de un hueco en el soporte

Tome $i<k<j$ y suponga que hay exteriores de patrón $101$, en el orden
de esas tres columnas. Use $X$ para el conjunto de esos exteriores.
Sean $a,b$ las cantidades de exteriores de patrones $100,001$.
Recordemos la cuenta de IC, §4. Sea $\ell=1$ si $L$ termina en $X$
y $\gamma_k=0$, y $\ell=0$ en otro caso. Sea $\mathcal Y$ la familia
de rectas disjuntas de $L$ y de $X$ que terminan en $X$ sin usar $k$.
Con $e=|\mathcal Y|$,
$$
        |X|(K-1)-\ell-e\le W_{kj}\le Q_j-1 .                        \tag{1}
$$
Aquí $Q_k\ge1$ pues $k$ no es la primera fila.

La fuente $U$ de $B$ no puede ser una duración, por la misma contradicción
de IC con $Q_i,Q_j\le2$. Si $e=0$ se requiere $K\le Q_j+\ell\le r+1$.
Esto fuerza $Q_j=r$, $\ell=1$, $\gamma_j=1$.
La recta $U$ contiene entonces todos los exteriores, pero $\gamma_k=0$.
Por (1) de IC, $U$ usa un paso de $k$ y el destino $B$ ya agota
$\delta_j$ en la cuenta de $W_{kj}$, imposible.

Por tanto $e>0$. Cada recta de $\mathcal Y$ requiere un punto de cada
uno de los patrones $100,001$. En cada patrón hay a lo sumo uno fuera
de $U$, y cada pareja elegida en una de esas rectas contiene al menos
uno fuera de $U$. Como en IC,
$$
 \ell=0,\quad Q_j\le r-a,\quad
 e\le a+b-1\le r-Q_k-|X|-1\le r-3 .
$$
Por (1) se tiene $|X|=1$, ya que $2(K-1)>Q_j-1+e$.
Escriba $X=\{x\}$. La contribución $K-1-e$ es positiva y procede
de pasos cuyo destino es $x$, por lo que $U$ no usa ningún paso de $k$.
En efecto, de usarlo el destino $B$ agotaría la cota $\delta_j$.
Así, por (1) de IC,
$$
               \gamma_k+\sum_{y\notin L,\ y\notin U}c_{yk}=1.       \tag{2}
$$

Se tiene $e\ge K-Q_j\ge a+1$.
Debe haber un punto $y$ de patrón $100$ fuera de $U$.
En otro caso existirían a lo sumo $a$ parejas, cada una con el único
posible punto de patrón $001$ fuera de $U$.
Este $y$ es único. El propio $x$ pertenece por tanto a $U$,
porque tiene también coeficiente uno en la columna $i$.
A lo sumo $a-1$ rectas de $\mathcal Y$ pueden evitar $y$, ya que
necesitarían un punto de patrón $100$ en $U$ y el posible $001$ exterior a $U$.

Tenemos además
$$
                         Q_i\le a+Q_k.                               \tag{3}
$$
Si $\gamma_k=1$, basta $W_{ik}=Q_k-Q_i\ge0$.
Si $\gamma_k=0$, por (2) hay un exterior fuera de $U$ con entrada uno
en $k$. Es distinto de $y$, que era el único fuera de $U$ con entrada uno
en $i$. Luego a lo sumo $Q_k-1$ exteriores tienen unos a la vez en $i,k$.
Los que usan $i$ pero no $k$ son los $a$ y el propio $x$, dando (3).

## 4. El mismo punto para toda la primera parte

Fije $x,k,j$ y varíe $i<k$ entre los índices con $c_{xi}=1$.
La familia $\mathcal Y$ no depende de esa elección porque en cada terna
$X=\{x\}$. Hay a lo sumo un punto $w$ fuera de $L$ y de $U$ con coeficiente
uno en $j$. Sea $\mathcal Y_0$ la subfamilia de rectas que evitan $w$,
o toda la familia si $w$ no existe.

Cada recta de $\mathcal Y_0$ contiene a $y$. En efecto, su punto de patrón
$001$ pertenece a $U$. Por tanto el de patrón $100$ debe quedar fuera.
Cada recta restante contiene un punto de patrón $100$ y contiene a $w$.
Los puntos elegidos de patrón $100$ son distintos por unicidad de rectas,
luego $|\mathcal Y_0|\ge e-a\ge1$.
Si la subfamilia tiene al menos dos rectas, su punto común $y$ queda
determinado independientemente de $i$.
Si tiene una sola, $e=a+1$, y de $e\ge K-Q_j\ge r+1-Q_j\ge a+1$
se sigue $a=r-Q_j$. En tal caso todos los exteriores con entrada cero
en $j$ tienen patrón $100$. El único de ellos fuera de $U$ sigue siendo
el mismo $y$ para todo $i$.

Sea $i_0$ el primer uno de la fila de $x$.
Para todo hueco $k$ con unos antes y después podemos tomar $i=i_0$.
El $y$ obtenido es siempre el mismo, pues es el único fuera de $U$
con entrada uno en $i_0$. Por lo probado, su fila tiene un uno en cada
uno de los índices anteriores a $k$ donde la de $x$ vale uno.
No tiene unos en $k$ ni en ningún índice posterior a $k$ donde la de $x$
vale uno, porque se puede tomar ese índice como $j$.
Esto impide dos huecos separados por un uno en la fila de $x$.
La fila de $y$ es un intervalo, pues ya probamos que todo punto con
un hueco debe estar en $U$. Termina exactamente al final del primer
bloque de unos de $x$.

## 5. La cota de tamaño y el determinante

Volvamos a $i=i_0$ y supongamos que el soporte de $y$ empieza en $i'<i$.
Cada una de las al menos $e-a+1$ rectas de $\mathcal Y$ que contienen a $y$
usa un paso de $i'$, porque su destino $x$ no tiene ese índice.
El mismo destino da una unidad en la columna $i$.
Como $y$ está fuera de $U$ con entrada uno en $i$, se tiene $\gamma_i=0$.
Por tanto
$$
              e-a+1\le W_{i'i}=Q_i-1 .
$$
De esta desigualdad y de las dos cotas para $e$ y $Q_j$ del §3 resulta
$$
 K\le Q_j+e\le r+Q_i-2,\qquad
 K\le Q_j+e\le 2r-a-Q_k-2\le2r-Q_i-2,
$$
usando (3). Sumando saldría $2K\le3r-4$, imposible.

Así $C_y$ es exactamente el primer bloque de unos de $C_x$.
Reste $C_y$ de $C_x$ en cada fila con un hueco en su soporte.
Las filas sustraídas quedan intactas porque están fuera de $U$.
Todas las filas exteriores resultantes son intervalos de unos.
Las operaciones sobre $\gamma$ de IC, §5, no cambian. En efecto, las
únicas filas exteriores que allí se suman a $\gamma$ están fuera de $U$
y ya eran intervalos. Si $U$ es duración no había huecos que corregir.
Con columna exterior inicial nula se desarrolla el determinante como en IC.
En todos los casos el valor absoluto del determinante es uno y vale
el mismo descenso entero. $\square$

## 6. Controles

Ejecute `python3 control_intervalos_por_resta.py` con Z3 para Python.
Vea `intervalos_por_resta.log`. Las cuentas agregadas se verifican por
aritmética lineal entera. Se ensayan además filas binarias hasta once
columnas y familias de parejas de los patrones $100,001$ para $a,b\le6$.
Los controles no intervienen en la demostración.
