# Los haces con una altura adicional y una recta dominante

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Hipótesis y resultados

Use [Una altura adicional y los destinos](UNA_ALTURA_Y_LOS_DESTINOS.md), §§1–2.
Conserve sus hipótesis salvo la de rango de $D$.
En particular $K\ge5$, $d=m-K+1$ y $r=m-K=d-1$.
Se excluyen relaciones enteras no nulas entre pesos de norma máxima hasta $m!(h+1)^m$.
Llame $w_2$ a la segunda masa de recta, contando repeticiones.
Los rangos son racionales.
Fije los caminos.

**Resultados candidatos a mano.**

- Si $\operatorname{rg}D=d$, considere el caso 4 de la nota anterior.
  Necesariamente $w_L<2w_2$.
  Si $w_L>w_2$, la única columna exterior nula es la primera.
  Todas las esquinas iniciales sobreviven a la segunda fila.
  Se obtiene entonces $w_L<2w_2-b_2$.
- Si $\operatorname{rg}D=r$, sea $L$ la recta máxima determinada por los destinos.
  Se tiene $B=w_L$.
  La primera fila tiene exactamente los $K$ pesos de $L$ como huecos.
  Cada haz por $L$ usa exactamente un paso de cada fila.
- En este último rango, suponga que cada exterior aparece solo en algún rayo por $L$.
  No se requiere el mismo haz para todos.
  Los espesores son entonces los pesos exteriores con uno partido en dos.
  Salvo a lo sumo un haz, se recuperan sus rayos por masas.
  El §6 precisa el sentido de esta recuperación.

Estas condiciones son necesarias.
No dan un procedimiento general para producir sitios.

## 2. Identidades de las filas sin asignar de antemano los espesores

Se tiene $\operatorname{rg}E=\operatorname{rg}(D\mid E)=d$.
Use el corolario de [Espesores independientes](ESPESORES_INDEPENDIENTES.md).
La igualdad de rango conjunto se demuestra por cofactores como en la nota anterior.
Por tanto cada $b_j$ es una forma racional en los pesos.
Todas las ecuaciones de caminos son identidades al sustituir esas formas.

También vale como identidad, para cada fila $j$,
$$
                 \sum_{g\text{ de }j}u_g=M_j+\sum_{i\text{ activa en }j}\delta_i.       \tag{1}
$$
Aquí $u_g$ es el hueco de una flecha y $\delta_i$ es la edad de una esquina.
Para verlo exprese cada hueco desde el destino de su camino.
Sume los espesores de los pasos posteriores a su flecha.
Use $B=n-\sum b_i$ y $M_j=n-\sum_{i\ge j}b_i$.
Se obtiene una ecuación más en las variables $a,b$.
En ella los coeficientes de los pesos tienen módulo a lo sumo $h+1$.
Los de los espesores tienen módulo a lo sumo $2(h+1)^2$.
En efecto, hay hasta $h+1$ huecos por fila y hasta $h+1$ pasos de cualquier fila.
Cada edad usa cada espesor a lo sumo una vez.

Añada esta ecuación a una base de $d$ filas con menor no nulo de $E$.
Elimine los espesores por cofactores.
Cada coeficiente de los pesos queda acotado por
$$
                    2(d+1)!(h+1)^{d+1}\le m!(h+1)^m,
$$
pues $d+1\le m-3$.
Por la exclusión de relaciones cortas todos se anulan.
Esto prueba (1) como identidad.
En particular se pueden comparar coeficientes, sin conservar las desigualdades en los datos auxiliares.

## 3. Masa de la recta en el caso 4 de rango completo

Suponga $\operatorname{rg}D=d$.
Use el caso 4 de [Una altura adicional y los destinos](UNA_ALTURA_Y_LOS_DESTINOS.md), §5.
La recta $L$ termina en un punto y otra fuente $U$ termina en $B$.
Las formas exteriores son $a_x=\sum_j c_{xj}b_j$.
Escriba $Q_j=\sum_{x\notin L}c_{xj}$.
Se tiene $Q_j\ge0$.
Si $Q_j=0$, toda la columna exterior es nula.
En efecto, una columna con alguna entrada negativa exigiría $Q_j\ge K-1$.

Cuando el destino de $L$ es $p\in L$, ponga $A=w_L-a_p$.
Cuando es exterior, ponga $A=w_L$.
Escriba $A=\sum_j\gamma_j b_j$.
Los $r$ unitarios exteriores y el indicador de esta suma de pesos pertenecen al espacio de filas de $D$.
Para $A$ use la ecuación de $L$, sumando el peso exterior de destino si corresponde.
Forman una base por independencia.
Sus formas sobre $b$ tienen rango $d$.
Por tanto hay a lo sumo una columna exterior nula.

Sea $b_*$ su espesor, con valor cero si tal columna no existe.
Afirmamos que
$$
                               w_L\le w_2+b_* .                         \tag{2}
$$
En la primera situación, $U$ es una recta por $p$.
El coeficiente de $w_U-a_p$ vale $s_{Uj}=\sum_{x\in U\setminus L} c_{xj}$.
El camino de $U$ exige $\gamma_j\le s_{Uj}+1-Q_j$.
En la segunda situación, si $U$ es recta, es disjunta de $L$.
La misma desigualdad vale con $s_{Uj}$ coeficiente de $w_U$.
En ambos casos $\gamma_j\le s_{Uj}$ para $Q_j\ge1$, pues $Q_j$ es entero.
Si $Q_j=0$, la cota es $\gamma_j\le1$.
Sumando resulta $w_L\le w_U+b_*$.

Si $U$ es duración, solo cabe la segunda situación.
Cambie $s_{Uj}$ por el indicador de pertenencia a esa duración.
El mismo cálculo da $w_L\le\ell_U+b_*$, con $\ell_U<w_2$ por la nota anterior.
Para concluir (2), si $w_L>w_2$ cualquier otra recta tiene masa a lo sumo $w_2$.
Si $w_L\le w_2$, (2) ya vale directamente.
Como cada espesor es menor que $w_2$, queda $w_L<2w_2$.

**Posición de la columna nula.**
Cuando existe, sea $i$ su índice.
Por la base indicada, $\gamma_i\ne0$.
En realidad $\gamma_i$ cuenta los pasos de la fila $i$ en el camino de $L$.
Por la cota anterior es uno, salvo que $U$ sea duración y pueda valer dos.

Evalúe las identidades en $b_i=1$ y los demás espesores cero.
Dé valor cero a todos los pesos exteriores.
En la primera situación dé también valor cero a $a_p$.
Reparta $\gamma_i$ entre los puntos restantes de $L$ usando valores no negativos.
Son datos compatibles con todas las ecuaciones por la base anterior.
Se tiene $B=\gamma_i-1\ge0$.

En una fila $j<i$, el lado derecho de (1) vale $\gamma_i-1$.
Todos los huecos son no negativos al leerlos desde sus destinos.
Cada punto anclado de $L$ recibe en su haz $Q_j$ pasos de la fila $j$.
Los valores de esos puntos suman $\gamma_i$.
Luego $Q_j\gamma_i\le\gamma_i-1$.
Como $Q_j$ es entero no negativo, sería cero.
La unicidad de la columna nula obliga a $i=1$.

**Supervivencia.**
Cada duración que empieza en la primera fila tiene coeficiente uno sobre $b_1$.
Si termina en un peso exterior, su camino usa un paso de esa fila.
Por la positividad del destino, su duración supera $b_1$.
Las únicas otras posibilidades corresponden a $U$ duración que termina en $B$.
Si $\gamma_1=1$, el coeficiente de $B$ es cero y vale el argumento anterior.
Si $\gamma_1=2$, el camino de $L$ usa dos pasos de espesor $b_1$.
El hueco del primero es mayor que $b_1$ por el segundo paso y el destino positivo.
La suma inicial de huecos es $B$, luego $B>b_1$ en los datos originales.
También $\ell_U>b_1$.

Así todas las esquinas iniciales llegan a la segunda fila.
Se obtiene $b_1+b_2<w_2$ por la cota de duraciones.
Si $w_L>w_2$, (2) garantiza la existencia de la columna nula.
Se deduce la primera conclusión del §1. $\square$

## 4. Cada haz utiliza una copia de los mismos espesores

Suponga ahora $\operatorname{rg}D=r$.
Por Espesores independientes, §5, hay una recta máxima $L$ con todos sus destinos prescritos.
En particular $L$ termina en $B$.
Las demás rectas por $p\in L$ terminan en copias de $p$.
Esas rectas forman el haz de $p$, sin contar $L$.
Llame $X$ al conjunto exterior y $W=\sum_{x\in X}a_x$.

Las columnas de $D$ sobre $L$ son nulas.
Por tanto las formas de los espesores solo usan pesos exteriores.
Sea $\lambda_j$ la cantidad de pasos de la fila $j$ en el camino de $L$.
Sea $k_{pj}$ la cantidad de pasos de esa fila en el haz de $p$.
En (1), el coeficiente de $a_p$ a la izquierda es $\lambda_j+k_{pj}$.
Esto se ve leyendo cada hueco desde su destino.
A la derecha el coeficiente es uno.
Se obtiene
$$
                 \lambda_j+k_{pj}=1\qquad(p\in L).                   \tag{3}
$$
No se tiene $\lambda_1=1$.
En efecto, el hueco de ese paso sería al menos $B$.
En la primera fila hay al menos dos huecos positivos de suma $B$.
Luego cada haz usa una vez la primera fila.

El hueco de ese paso del haz de $p$ es al menos $a_p$.
Los $K$ haces usan huecos distintos.
Por tanto
$$
                          B\ge\sum_{p\in L}a_p=w_L.
$$
Pero el camino de $L$ termina en $B$.
Esto obliga a $B=w_L$ y a que ese camino sea vacío.
Todos los $\lambda_j$ son cero.
En la primera fila ya no cabe ningún otro hueco.
Queda un hueco por punto de $L$ y pesa exactamente $a_p$.
El paso correspondiente es el último de su camino.

Por (3), cada haz usa una vez cada fila.
Al sumar sus pasos se obtiene
$$
                             \sum_{j=1}^d b_j=W.                       \tag{4}
$$
Para cada recta del haz de $p$, su rayo es el conjunto de sus exteriores.
Su masa es la suma de los espesores usados por esa recta.
Los rayos de cada haz particionan $X$.
Así los mismos $d$ espesores refinan las particiones de masas de todos los haces. $\square$

## 5. Cada exterior aparece solo en algún rayo

Añada la siguiente hipótesis al rango $r$ de $D$.
Para cada exterior $x$, algún rayo de algún haz consta solo de $x$.
No hace falta un haz común.
Escriba $J=\{1,\ldots,d\}$.

Elija un rayo unitario por exterior.
Escriba sus ecuaciones
$$
                         a_x=\sum_{j\in T_x}b_j,\qquad T_x\subseteq J.
$$
La matriz $T$ de indicadores tiene rango $r$.
En efecto las igualdades valen como formas en los $r$ pesos exteriores independientes.
Si no hay columna nula, (4) y la positividad obligan a usar cada espesor una vez.
Queda una partición de $J$.
Si hay columna nula $j_0$, es única.
Escriba $m_j$ para la cantidad de puntos $x$ con $j\in T_x$.
Por (4) se tiene
$$
                      b_{j_0}=\sum_{j\ne j_0}(m_j-1)b_j .            \tag{5}
$$
Es una relación de formas.
Toda relación de formas entre los espesores es múltiplo de esta, por el rango $r$.

En cada haz elija el rayo $U$ cuyo camino usa $j_0$.
Por (3) hay exactamente uno.
El indicador de los pasos de ese camino representa la masa de $U$.
También la representa la suma de las filas de $T$ para $x\in U$.
La diferencia entre los dos vectores es una relación de formas.
El coeficiente de $j_0$ fija el múltiplo de (5).
Para cada $j\ne j_0$, el número de incidencias de $j$ en $T_x$ con $x\in U$
es al menos $m_j-1$.

Forme un grafo sobre $X$.
Una dos puntos si alguna columna de $T$ los contiene a ambos.
Cada uno de los $K$ rayos elegidos toca todas las aristas del grafo.
Dos aristas disjuntas darían solo cuatro maneras de elegir un extremo de cada una.
Dos rayos de haces distintos no pueden contener la misma pareja de puntos.
Como $K\ge5$, no hay aristas disjuntas.
Tampoco hay triángulo, pues cada rayo debería entonces contener dos de sus tres vértices.
Solo habría tres parejas para $K$ rayos.

Hay alguna arista por (5) y la positividad de $b_{j_0}$.
Por tanto todas las aristas tienen un extremo común $x_*$.
En efecto, dadas dos aristas distintas incidentes, toda otra toca su centro o completa un triángulo.
El caso de una sola arista es inmediato.
Cada columna repetida tiene exactamente dos incidencias, una en $x_*$.
En la representación de $a_{x_*}$ sustituya todas esas columnas por $j_0$ usando (5).
Queda una partición de $J$ por las representaciones de los exteriores.
Ningún conjunto queda vacío.
Hay $r+1$ índices para $r$ exteriores.
Exactamente un exterior tiene dos índices, y todos los demás tienen uno. $\square$

## 6. Qué haces pueden separar las dos partes

Suponga que se obtuvo la partición del caso $|J|=r+1$.
Llame $x$ al exterior partido y $b_i,b_j$ a sus dos espesores.
En cada haz compare los pasos con esa partición.
Si las dos partes van juntas, todas las masas fijan los grupos reales.
En efecto, cada grupo de pasos ya es un conjunto de pesos exteriores.
Solo un conjunto puede tener la masa del rayo, por la exclusión de relaciones cortas.

Si se separan, los demás rayos se recuperan igualmente.
Quedan dos rayos, uno de ellos contiene a $x$.
Llame $X_p$ al que contiene a $x$ e $Y_p$ al otro, en el haz de $p$.
El espesor separado que va a $Y_p$ es una diferencia de sumas de exteriores distintos de $x$.
Sus coeficientes positivos corresponden a puntos de $Y_p$.
Sus coeficientes negativos corresponden a puntos de $X_p\setminus\{x\}$.
En efecto, los pesos de los demás rayos ya se consumieron.

Si dos haces separan, ambos apartan de $x$ el mismo espesor.
En otro caso la suma de las dos diferencias expresaría $a_x$ sin usar $x$.
Esto contradice la exclusión de relaciones cortas.
Al comparar las dos expresiones del mismo espesor, sus coeficientes deben coincidir.
No hay coeficiente negativo, pues los dos rayos por $x$ solo comparten $x$.
A lo sumo hay un coeficiente positivo, pues los dos rayos restantes comparten a lo sumo un punto.
Por positividad hay exactamente uno.
El espesor apartado es el peso entero de otro punto, si los pesos son enteros.
En cada haz que separa, intercambie en la lista de masas ese espesor con el peso igual.
Quedan reunidas las dos partes dentro del rayo de $x$.

Así, salvo a lo sumo un haz, los grupos se recuperan como listas de masas.
No se afirma que se puedan permutar flechas concretas entre filas de igual espesor.
Si cualquier haz separa, ambas partes son enteras para pesos enteros, por la fórmula de diferencia.
No se ha probado aquí esa integridad cuando ningún haz separa.

## 7. La cota del primer espesor puede alcanzarse

Fije $K\ge5$ y una recta $L$ de $K$ puntos con un único exterior.
Los pesos sobre $L$ son $P,u_1,\ldots,u_{K-1}$.
Ponga $A=\sum_{i=1}^{K-1}u_i$.
Use un peso exterior $X$ con $A-u_1<X<A$.
Suponga que $P$ es mayor que cada $u_i$.
Ponga $b=A-X$.
Escriba $S_i=u_1+\cdots+u_i$.

Considere los $K-1$ sitios
$$
             (P,X,A),\qquad
             (P+S_i,A-S_i,X)\quad(1\le i\le K-2).
$$
Son positivos y distintos porque $0<b<u_1$.
Sus sumas valen $n=P+A+X$.
El primer sitio queda como esquina en la segunda fila.
Las demás proyecciones allí tienen abscisas mayores y ordenadas menores.

Los espesores son $b,X$.
Los huecos de la primera fila son $P,X$.
Los de la segunda son $P+b,u_1,\ldots,u_{K-1}$.
La única edad positiva es $b$.
Se tiene $B=P+X$.
Los caminos siguientes agotan exactamente las flechas.

- La recta $L$ termina en el punto de peso $P$, restando $X$ y luego $b$.
- La recta de esos dos puntos de pesos $P,X$ termina directamente en $B$.
- Cada recta restante termina en su punto de peso $u_i$ al restar $X$.
- La duración $A$ termina en el exterior al restar $b$.
- Las otras $K-2$ duraciones terminan directamente en el exterior.

Sumar las diferencias de los caminos da la identidad de perfiles por capas.
El rango de $D$ es dos.
En efecto, sus filas generan el indicador del exterior y el de $L$ sin el primer punto.
Se está en el caso 4 con destino de $L$ sobre $L$.
La segunda masa de recta es $P+X$.
Luego $b_1=b=w_L-w_2$.

La familia admite la exclusión requerida de relaciones cortas.
Tome potencias consecutivas de una base entera mayor que la cota.
Asigne las tres mayores a $P,u_1,X$ en ese orden.
La reducción sucesiva módulo la base asegura la exclusión.
Se cumplen las desigualdades de la construcción.

## 8. Control

Ejecute `python3 control_haces_y_recta_dominante.py`.
Consulte `haces_y_recta_dominante.log`.
Los ensayos no intervienen en las demostraciones.

- Se prueban 95 certificados del §7 por inclusión y exclusión.
  Se calculan también las duraciones, los huecos y las flechas.
- Se examinan los 1094 grafos no vacíos sobre dos a cinco vértices.
  Para cada uno se busca una familia de cinco cubiertas por vértices.
  Se permiten intersecciones de tamaño a lo sumo uno.
  Exactamente 94 grafos las admiten y todos tienen un centro común.
- Se ensayan pares de separaciones del §6 sobre tres a siete exteriores.
  Se respetan las intersecciones entre los rayos comparados.
  No se exige que se extiendan a una geometría completa.
