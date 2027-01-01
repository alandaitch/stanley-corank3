# Integridad con cuatro exteriores en rango completo

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance y consecuencia

Sea $m$ la cantidad de puntos de una simplificación de rango tres,
$K$ el tamaño de una recta máxima, $r=m-K$ y $h$ el número de sitios.
Use pesos enteros positivos sin relación entera no nula de norma máxima
hasta $m!(h+1)^m$. Suponga que existe un certificado real con $d=r+1$
alturas en el eje elegido. Fije los caminos de
[Espesores independientes](ESPESORES_INDEPENDIENTES.md) y sus matrices
$Da=Eb$.

**Teorema candidato a mano.** Si $\operatorname{rg}D=d$ y
$$
                     K\ge\max(5,2r-3),
$$
todos los sitios son enteros.

**Corolario.** Si $K\ge5$ y $r\le4$, se puede pasar del certificado real
a uno entero sin condición de rango ni de partición. Basta redondear
las abscisas hacia arriba y las ordenadas hacia abajo, y ajustar la altura
de cada sitio para conservar suma $n$. También sirve intercambiar los sentidos.

En efecto, los rangos posibles son $r$ y $d$ por Espesores independientes
y la exclusión de relaciones cortas. Para el rango $r$ se aplica el corolario
de [Dos etiquetas negativas posteriores](DOS_ETIQUETAS_NEGATIVAS.md).
Para el rango $d$ el teorema deja los sitios intactos.
El corolario presupone la existencia de los sitios reales con esas alturas.

Para probar el teorema use [Una altura adicional y los destinos](UNA_ALTURA_Y_LOS_DESTINOS.md).
En el caso 1 los espesores son pesos enteros. Para los casos 2 y 3 se aplica
[Integridad con dos cambios](INTEGRIDAD_CON_DOS_CAMBIOS.md), pues $K\ge r+1$.
Tratamos el caso 4 en el resto del texto.

## 2. Las filas de coeficientes

Conserve la notación de [Haces y recta dominante](HACES_Y_RECTA_DOMINANTE.md),
§§2–3. Use la recta $L$ de tamaño $K$ determinada por los destinos.
La fuente de $B=n-\sum b_j$ se llama $U$. Hay dos posibilidades.

- La recta $L$ termina en $p\in L$. La fuente $U$ es una recta por $p$
  distinta de $L$. Ponemos $A=w_L-a_p$.
- La recta $L$ termina en un exterior $z$. La fuente $U$ es una recta disjunta
  de $L$ o una duración. Ponemos $A=w_L$.

Escriba
$$
 A=\sum_j\gamma_j b_j,\quad a_x=\sum_j c_{xj}b_j\ (x\notin L),\qquad
 Q_j=\sum_{x\notin L}c_{xj},\quad \delta_j=\gamma_j+Q_j-1.
$$
La matriz cuadrada de filas $\gamma$ y $C_x=(c_{xj})_j$ es entera y no singular
por las notas citadas. Los coeficientes de $C_x$ son no negativos,
ya que hay al menos $K-1>r-1$ puntos anclados. Algún rayo desde ellos
contiene a $x$ como único exterior y sus pasos dan la expresión de $a_x$.
En la primera situación $\gamma$ cuenta los pasos de $L$. En la segunda
cuenta los pasos de $L$ más $C_z$. En particular $\gamma\ge0$.

Sea $\eta_j$ el número de pasos de $j$ en el camino de $U$.
Por la ecuación de ese camino,
$$
 \begin{array}{ll}
 \eta_j=1-\gamma_j-\sum_{x\notin L,\ x\notin U}c_{xj}
     &\text{si }U\text{ es recta},\\
 \eta_j=\mathbf1_{j\in U}-\delta_j
     &\text{si }U\text{ es duración}.
 \end{array}                                                   \tag{1}
$$
La pertenencia en el segundo caso se refiere al intervalo de actividad.
En particular, si $U$ es recta, en cada columna hay a lo sumo una unidad
exterior fuera de $U$ y $0\le\gamma_j\le1$.
Si es duración se tiene $\gamma_j+Q_j\le2$.

## 3. Una cota común para las contribuciones a los huecos

Fijado $j$, evalúe las identidades de filas de Haces, §2, poniendo $b_j=1$
y los demás espesores a cero. Dé a los puntos anclados de $L$ que figuran
en $A$ pesos no negativos de suma $\gamma_j$, y ponga $a_p=0$ si el destino
de $L$ es $p$. Es una evaluación válida porque las formas de $A$ y los
exteriores vienen de una base del espacio de filas de $D$. En ella $B=\delta_j$
es no negativo, pues $\gamma_j,Q_j$ no pueden anularse juntos por el rango.

Para toda fila $k\le j$, la masa previa es $\delta_j$ y las edades valen cero.
Lea cada hueco como el destino de su camino más sus pasos posteriores.
En cada haz anclado se usan $Q_k$ pasos de $k$, sumando las rectas de ese haz.
Sus contribuciones por los destinos suman $Q_k\gamma_j$ entre todos.
Así queda para **todas las demás contribuciones**, no negativas, la cantidad
$$
          W_{kj}=\delta_j-Q_k\gamma_j
                =Q_j-1+(1-Q_k)\gamma_j .                          \tag{2}
$$
En particular, si $Q_k\ge1$ y el camino de $U$ usa un paso de $k$,
el destino $B$ ya aporta $\delta_j$ al resto y por tanto $\gamma_j=0$.
Si hay una columna exterior nula $Q_j=0$, debe ser la primera.
En efecto $\gamma_j\ge1$ y (2) obliga a $Q_k=0$ para todo $k<j$,
contra la independencia de las columnas si $j>1$.

**No hay coeficientes exteriores mayores que uno.**
Para la diagonal de (2), cada rayo anclado con $s$ pasos de $j$ aporta
$\binom{s}{2}$ por repeticiones posteriores. Al sumar en los haces se obtiene
$$
 (K-1)\sum_x\binom{c_{xj}}2\le W_{jj}=(Q_j-1)(1-\gamma_j).
$$
Si algún coeficiente excediera uno, el lado izquierdo sería positivo,
$\gamma_j=0$ y $\sum_x\binom{c_{xj}}2\ge\max(1,Q_j-r)$.
Para $K\ge r+2$ es imposible, pues para $Q_j\le r+1$ la cota derecha
es a lo sumo $r$, y para $Q_j>r+1$ el lado izquierdo crece más deprisa.

Solo queda $r=4,K=5$, con $Q_j=5$ y coeficientes $2,1,1,1$.
Se tendría igualdad, así que hay solo cuatro haces anclados
y se está en la primera situación. Si los cuatro exteriores están en $U$,
entonces $\eta_j=1$ por (1) y el destino $B$ aporta cuatro unidades más,
imposible. En otro caso hay un único exterior $y$ fuera de $U$,
con coeficiente uno. Sea $x$ el de coeficiente dos.
Si su recta con $y$ toca $L$, lo hace en un punto anclado y en el rayo
la cuenta $\binom{2+1}2$ excede $\binom22+\binom12$.
Si es disjunta termina en un exterior de coeficiente entre uno y dos,
de modo que consume al menos un paso de $j$ y aporta algo positivo
por el destino. Ambas contradicen la igualdad.

## 4. Los soportes exteriores son intervalos

Suponga que $i<k<j$ y que el conjunto $X$ de exteriores con patrón
$(c_{xi},c_{xk},c_{xj})=(1,0,1)$ no es vacío.
Se tiene $Q_k\ge1$ porque $k$ no es la primera fila.

Cada $x\in X$ recibe $f_x-1$ caminos. Una duración que termina en $x$
contiene $i,j$ y por tanto $k$, así que usa un paso de $k$.
Cada paso semejante aporta al menos uno a $W_{kj}$ por el destino $x$.
Lo mismo vale para cualquier otra fuente con coeficiente positivo en $k$.
Para $L$ ese coeficiente, si termina en un exterior, es $\gamma_k$.

Descuente de esas $\sum_{x\in X}(f_x-1)$ llegadas todas las posibles
rectas disjuntas de $L$ que tocan $X$. Son a lo sumo
$\sum_{x\in X}(f_x-K)$, pues las $K$ rectas de $x$ hacia $L$ son distintas.
Descuente además $\ell=1$ si $L$ termina en $X$ y $\gamma_k=0$, y
$\ell=0$ en otro caso.
Sea $e$ el número de otras rectas que terminan en $X$ sin usar $k$.
Estas últimas son disjuntas de $L$ y de $X$, y no son $U$.
No contienen ningún exterior de coeficiente uno en $k$.
Para aportar las columnas $i,j$ al destino, cada una debe contener
un punto de patrón $(1,0,0)$ y otro de patrón $(0,0,1)$.
Sean $a,b$ las cantidades de puntos de esos dos patrones. Resulta
$$
          |X|(K-1)-\ell-e\le W_{kj}\le Q_j-1 .                     \tag{3}
$$

Si $U$ es duración, $Q_j\le2$. En ese caso $a,b\le2-|X|\le1$,
pues también $Q_i\le2$. Luego $e\le ab\le1$ y (3) es imposible.

Suponga que $U$ es recta y $e>0$.
Entonces $a,b\ge1$ y $Q_j\le r-1$.
A lo sumo un punto de cada patrón está fuera de $U$ por (1).
Como una recta contada en $e$ no es $U$, para cada pareja de patrones
prescrita en ella al menos uno de los dos puntos está fuera de $U$.
Hay a lo sumo $a+b-1$ parejas así. Esto da
$$
              e\le a+b-1\le r-|X|-Q_k-1\le r-3 .
$$
Además $\ell=0$, pues si $L$ terminase en $X$ se tendría
$\gamma_i,\gamma_j\ge1$ y los dos patrones estarían enteramente sobre $U$.
De (3) saldría $K\le Q_j+e\le2r-4$, contradicción.

Por último, con $U$ recta y $e=0$ la misma (3) da
$K\le Q_j+\ell\le r+1$. Solo cabe $K=5,r=4,\ell=1,Q_j=4$.
Como $L$ termina en $X$, se tiene $\gamma_j=1$. Así $U$ contiene
los cuatro exteriores por (1). Pero $\gamma_k=0$ por $\ell=1$.
Luego $\eta_k=1$, lo que obliga a $\gamma_j=0$ por (2).
Se excluye el último caso y los soportes de $C_x$ son intervalos.

## 5. Recuperación entera

Si $Q_1=0$, se tiene $\gamma_1=1$.
En efecto solo queda por excluir $\gamma_1=2$ cuando $U$ es duración.
En tal caso $L$ termina en $z$ y usa dos pasos de la primera fila.
Elija $j$ con $c_{zj}=1$. Ambos pasos llevan el destino $z$.
Los dos son ajenos a los haces descontados en (2), pues proceden de $L$
y no de una de las otras rectas por un punto anclado. Así $W_{1j}\ge2$. Pero $W_{1j}=\delta_j\le1$ por (1).
Con $\gamma_1=1$ se desarrolla el determinante por la primera columna.
En la matriz restante todas las filas son indicadores de intervalos.

Suponga ahora $Q_k\ge1$ para todo $k$.
Se tiene $\gamma_k\le1$ por (1) en las dos situaciones.
Sea $t$ el último índice con $\gamma_t=1$, que existe por el rango.
Por (2), $\eta_k=0$ para $k\le t$, pues un paso hacia $B$ en cualquiera
de esas filas exigiría $\gamma_t=0$.

- Si $U$ es recta, en el prefijo hasta $t$ se tiene
  $\gamma_k+\sum_{x\notin L,\ x\notin U}c_{xk}=1$.
  Ninguna de las filas de esa suma contiene $t$ en su soporte.
  Como son intervalos, cada una está a un lado de $t$.
  Sumando a $\gamma$ las que están antes se obtiene el indicador del prefijo.
- Si $U$ es duración, $Q_t=1$ por (1). Para $k\le t$,
  $0\le W_{kt}=1-Q_k$ da $Q_k=1$. Ahora $\eta_k=0$ implica
  $\gamma_k=\mathbf1_{k\in U}$ en el prefijo. La fila $\gamma$ ya es
  el indicador de un intervalo.

Así se llega a una matriz entera no singular de filas de intervalos,
conservando el valor absoluto del determinante. Este vale uno.
En efecto reste a cada columna la anterior, empezando desde la derecha.
Cada fila tiene a lo sumo un $1$ y un $-1$. Si todas tuvieran ambos,
las columnas sumarían cero. Desarrolle por una fila de una sola entrada
no nula y repita. Se concluye por inducción.

Por tanto $A$ y los pesos exteriores enteros determinan espesores enteros.
Concluya con Descenso por fracciones. $\square$

## 6. Controles

Ejecute `python3 control_integridad_con_cuatro_exteriores.py`.
Vea `integridad_con_cuatro_exteriores.log`.
Los controles ensayan la diagonal con hasta nueve exteriores y entradas
hasta siete, la cuenta de patrones hasta once exteriores y las matrices
de intervalos con hasta cuatro exteriores. En este último paso se calculan
determinantes por cofactores para ambas posibilidades de la fuente de $B$.
Las pruebas finitas no intervienen en el argumento general.
