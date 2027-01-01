# Tipos universales por restricciones de hasta seis puntos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Una lista para todos los pesos

Usamos el tipo universal de [Pilas tropicales](../../avances-2026-11-29/general/RESULTADO.md), §4.
Sea $N$ una matroide simple de rango tres sobre $E$.
Fije una familia finita $\mathcal F$ de coloraciones sobreyectivas
$P:E\to\{1,2,3\}$, sin repetir coloraciones.
Escribimos $P_x$ para la clase de color $x$.
Con pesos enteros positivos $a_e$ de suma $n$ y $a(U)=\sum_{e\in U}a_e$
tomamos sitios
$$
        (a(P_1),a(P_2),a(P_3)).
$$
Estos son los exponentes aumentados en uno.
Un tipo es universal si para todos los pesos esos sitios dan la serie requerida,
contando los divisores sin repeticiones.
La serie es la del vector $h$ de los independientes del dual de la expansión paralela.
La pureza resulta de la suma común.

Al restringir a $S\subseteq E$, se descartan las coloraciones que pierden un color
y se eliminan las repeticiones de coloraciones **ordenadas**.
En rango menor que tres la serie requerida por convenio es cero.
La familia puede ser vacía.

**Teorema candidato TUPX1.** El tipo es universal si y solo si cumple las tres reglas siguientes.

1. Una terna de puntos recibe tres colores distintos en alguna coloración si y solo si es base de $N$.
2. Para cada par $P,Q$ de coloraciones, dibuje una flecha $P(e)\to Q(e)$
   por cada punto que cambia de color.
   El grafo sobre los tres colores no tiene ciclos dirigidos.
3. Si $P_x,Q_x$ son incomparables por inclusión hay una coloración $R$ de la familia con
$$
           R_x\supseteq P_x\cup Q_x,\qquad
           R_y\supseteq P_y\cap Q_y,\qquad
           R_z\supseteq P_z\cap Q_z,                                  \tag{1}
$$
   donde $y,z$ son los otros colores.

La regla 3 se comprueba para todo par y todo color que lo exija.
Por la regla 2, cuando $P_x,Q_x$ son incomparables,
$x$ es el color intermedio de un camino dirigido de longitud dos.
Se pueden nombrar los otros colores de modo que las flechas sean
$y\to x$, $x\to z$ y posiblemente $y\to z$.
En particular $Q_y\subseteq P_y$ y $P_z\subseteq Q_z$.

**Teorema candidato TUPX2.** Es equivalente que el tipo restringido sea universal
para cada conjunto de tres a seis puntos, incluidas las restricciones de rango menor.
Basta incluso pasar los ensayos finitos de TUPX3.

**Criterio candidato TUPX3.** Basta verificar la regla 1 y,
en cada restricción **uniforme de rango tres** de cuatro a seis puntos,
la cantidad de sitios distintos a pesos uno.
Se exigen respectivamente tres, seis y diez.
Para esta versión se debe verificar además la regla 2 en la familia original.
Se puede comprobar esa regla sobre las restricciones de tres y cuatro puntos.

Así no se necesitan ensayos con pesos grandes.
En particular, en TUPX2 se puede reemplazar cada ensayo de universalidad
por la comparación del número de sitios distintos a pesos uno y con pesos
$1,2,4,\ldots,2^{|S|-1}$ en un orden fijo, con la cantidad requerida
en la restricción.
En rango tres esa cantidad es $1-|S|+\sum_L(|L|-1)$,
con las rectas de la restricción.
En rango menor es cero.

Los enunciados se refieren a una misma familia dada.
No permiten elegir una familia independiente para cada restricción.
La cota de seis puntos de TUPX2 es óptima, como se prueba en el §6.
Ni siquiera sobre Fano se puede usar un tipo universal,
por la Proposición 4.2 de Pilas tropicales.

## 2. Necesidad de los ensayos

Escribamos $H$ para la serie y $G=(1-t)^3H$.
Del lado matroidal se tiene
$$
 G=\sum_{U\subseteq E,\ r(U)=3}
         \prod_{e\in U}(1-t^{a_e})\prod_{e\notin U}t^{a_e}.          \tag{3}
$$
En efecto en la expansión tomamos los complementos de los independientes
del dual, que son los conjuntos generadores del rango tres.
Al multiplicar su serie por $(1-t)^3$ el conjunto de tamaño $l$
aporta $(1-t)^l t^{n-l}$.
Agrupar por el soporte en $E$ da (3).
En particular el valor de $H$ en uno cuenta las bases con multiplicidad.
La cantidad de sitios es el coeficiente en grado $n-3$ por pureza y se obtiene
de la fórmula por rectas, por ejemplo en Pilas tropicales, §1.

Por inclusión y exclusión el lado de las cajas da
$$
 G=\sum_{\varnothing\ne I\subseteq\mathcal F}(-1)^{|I|-1}
        \prod_{k=1}^3 (1-t^{\min_{P\in I}a(P_k)}).                   \tag{4}
$$
La igualdad para enteros positivos implica igualdad para pesos racionales positivos
y $0<t<1$ por dilatación y sustitución de la variable.
Por continuidad vale para pesos reales no negativos.
Anular los pesos exteriores a $S$ reduce (3) a la misma fórmula sobre $S$.
En (4) las cajas de lado nulo no contribuyen y las repetidas se cuentan una vez.
Para pesos positivos enteros en $S$ recuperamos la igualdad de polinomios.
Así un tipo universal se restringe a uno universal y da la cantidad prescrita de sitios a ambos vectores de pesos.

## 3. Las dos primeras reglas y la reducción de la tercera

Suponga que se cumplen los dos conteos de sitios de TUPX2 en las restricciones indicadas.
La regla 1 se lee en tres puntos de pesos uno.
En cada restricción ensayada, con potencias de dos el número de sitios
es el de coloraciones sobreyectivas distintas, por unicidad de sumas de subconjuntos.
Por tanto dos de ellas no pueden tener las mismas cantidades por color a pesos uno.

Un ciclo de longitud tres viola esto sobre los tres puntos de sus flechas.
Para un ciclo de longitud dos entre $x,y$ tome los dos puntos de sus flechas.
Si un punto conserva el tercer color $z$, agréguelo y ya hay contradicción.
En otro caso hay una flecha que sale de $z$ y una que llega a $z$,
por sobreyectividad de ambas coloraciones.
Si usan colores distintos entre $x,y$, se tiene un ciclo de longitud tres.
Si usan el mismo, los dos ciclos de longitud dos juntos dan sobre cuatro puntos
dos coloraciones distintas con iguales cantidades positivas por color.
Así se obtiene la regla 2.
La regla 2 puede entonces comprobarse en las restricciones de tres y cuatro puntos.
Se obtienen así las hipótesis de TUPX3.
Para lo que sigue solo se usan estas últimas.

Para la regla 3 usemos el camino $y\to x\to z$.
Retiremos todos los puntos que pasan directamente de $y$ a $z$.
En el resto tenemos
$$
 P=(A\cup I, B\cup J, C),\qquad
 Q=(A\cup J, B, C\cup I)
$$
en el orden $x,y,z$, con $I,J,B,C$ no vacíos y las cinco partes disjuntas.
Basta que en esta restricción exista la coloración
$$
                    R=(A\cup I\cup J,B,C).                          \tag{5}
$$
En efecto, cualquier extensión en la familia original satisface (1).

Si falla (5), tome una restricción mínima por inclusión que aún conserve
$I,J,B,C$ no vacíos y en que falte la coloración pedida.
Conservamos los nombres de las partes restringidas.
Para cada punto de una clase de (5) de tamaño al menos dos,
al retirarlo aparece la coloración restante.
Esto se sigue de la minimalidad salvo si se agota $I$ o $J$.
Al agotar $I$ sirve $Q$ y al agotar $J$ sirve $P$.
En ambos casos el otro conjunto entre $I,J$ conserva el color $x$
y siguen presentes $B,C$, de modo que se mantiene la sobreyectividad.
Por tanto hay una coloración en el conjunto mínimo que difiere de (5)
exactamente en el punto retirado.
Desde una misma clase no se puede cambiar a dos puntos diferentes
hacia un mismo color, cada uno en su propia coloración.
Al comparar esas dos coloraciones se obtendría un ciclo de longitud dos.
La regla 2 pasa a las restricciones.
Cada clase tiene así a lo sumo dos puntos.
Se deduce $A=\varnothing$, $I=\{i\}$, $J=\{j\}$ y $1\le|B|,|C|\le2$.

## 4. La restricción mínima es uniforme

En cada clase doble de (5), las dos coloraciones que cambian en un solo punto
lo envían a los dos colores restantes, uno a cada uno.
Toda terna de la restricción mínima recibe los tres colores en alguna coloración.
En efecto, si ya los recibe en (5), se puede cambiar un punto de la clase doble
$\{i,j\}$ que no pertenezca a la terna.
Si recibe dos colores, contiene una clase doble completa
y se puede cambiar un punto de esa clase al color faltante.
Ninguna terna es monocromática.
Por la regla 1, que se conserva en las restricciones, la geometría es uniforme.

En una restricción uniforme de tamaño $s$ se exigen $\binom{s-1}{2}$ sitios
a pesos uno, por la fórmula del §1.
Esa es la cantidad de ternas ordenadas de enteros positivos de suma $s$.
Por tanto alguna coloración disponible $W$ tiene las mismas cantidades
que (5).
Como $W$ no es (5), el grafo de cambios de (5) a $W$ es no vacío.
En cada color la entrada iguala a la salida.
Luego contiene un ciclo dirigido simple.
El ciclo usa a lo sumo una flecha desde $x$, por lo que evita al menos uno
de $i,j$.
En lugar de (5) use la coloración disponible que solo difiere en ese punto evitado.
Las flechas del ciclo se conservan, contradiciendo la regla 2.
Esto prueba (1) y la regla 3.

## 5. Suficiencia por inclusión y exclusión

Suponga las reglas 1–3.
En una subfamilia no vacía $I$, mire por separado las clases de cada color
y guarde los conjuntos mínimos por inclusión, sin contar repeticiones.
Si hay dos mínimos distintos en un mismo color $x$,
elija los dos según un orden fijo y llámelos $U,V$.
Para concretar, use el primer color con dos mínimos,
los dos primeros mínimos de ese color y sus primeros representantes $P,Q$ en $I$,
siempre según órdenes fijos.
Elija la primera coloración $R$ de toda la familia que cumple (1) para $P,Q,x$.

Añada o quite $R$ en $I$.
Su clase de color $x$ contiene estrictamente a $U,V$.
En cada otro color la clase de $R$ contiene al menos una de las de $P,Q$,
por la comparación que sigue a TUPX1.
Por tanto no cambian los mínimos en ningún color.
Tampoco cambian los representantes elegidos para $U,V$.
Tenemos una involución sin puntos fijos que conserva los mínimos numéricos
en los tres colores para todos los pesos positivos.
Los dos sumandos de (4) se cancelan.

En cada subfamilia restante hay un único mínimo por color,
que por finitud es el menor conjunto de ese color.
Los tres conjuntos son disjuntos porque están contenidos en las tres clases
de cualquiera de las coloraciones de la subfamilia.
Así (4) se expresa mediante un polinomio multiafín en $z_e=t^{a_e}$.
Cada factor usa $1-\prod_{e\in U}z_e$ para su conjunto menor $U$.

Compare con (3), también multiafín, en los vértices del cubo.
Ponga $z_e=0$ en $S\subseteq E$ y $z_e=1$ en el resto.
En (3) queda el indicador de $r(S)=3$.
En (4) tras las cancelaciones se cuentan con signo las subfamilias restantes
en que los tres menores conjuntos tocan $S$.
Esto equivale a que todas sus coloraciones usen los tres colores sobre $S$.
Podemos reincorporar las parejas canceladas en este último conteo,
pues la condición de que todas las clases toquen $S$ solo depende de los mínimos.
Por inclusión y exclusión obtenemos uno si hay alguna coloración
que use los tres colores en $S$, y cero en otro caso.
Por la regla 1 equivale a contener una base.
Los dos polinomios multiafines coinciden en todos los vértices y son iguales.
Al sustituir las potencias de $t$ se recupera la serie completa.
Esto demuestra los tres enunciados. $\square$

## 6. Seis puntos son necesarios

En la matroide uniforme de rango tres sobre seis puntos,
rotule los puntos por las parejas ordenadas $ij$ de colores distintos.
Parta de la coloración $R(ij)=i$.
Para un conjunto de puntos cambie en ellos el color $i$ al color $j$.
Conserve exactamente las siguientes nueve coloraciones.

* Las seis que cambian un solo punto.
* Para cada uno de los tres colores, la que cambia los dos puntos con ese destino.

No conserve $R$.
Con seis puntos a pesos uno faltará la composición $(2,2,2)$.
Sin embargo todas las restricciones propias de rango tres son universales.

Para verificarlo, al comparar dos coloraciones de cambio unitario
las dos flechas no forman un ciclo porque sus cambios originales son distintos.
Entre dos coloraciones de doble cambio con destinos $j,k$,
sea $i$ el otro color.
Las flechas van de $j$ a $i$, de $i$ a $k$ o de $j$ a $k$.
Para un cambio unitario frente a uno doble de destino $j$,
si el unitario está entre los dos cambios queda una sola flecha.
En otro caso hay dos flechas hacia $j$ y se invierte la flecha del unitario.
La invertida no sale de $j$ y no puede cerrar un ciclo.
Se tiene la regla 2.
La regla 1 se prueba como en el §4 con los seis cambios individuales.

Al borrar el punto $ij$, llame $k$ al tercer color.
El único punto restante de color original $i$ es $ik$.
El cambio individual de $ij$ da la coloración original restringida,
con cantidades $(1,2,2)$ en orden $i,j,k$.
Los cambios individuales de $ji,jk,ki,kj$ dan respectivamente
$(2,1,2),(1,1,3),(2,2,1),(1,3,1)$.
El doble cambio de destino $i$ da $(3,1,1)$.
Son las seis composiciones exigidas.
En cuatro puntos, si se borró una clase entera,
quedan dos parejas originales de colores $j,k$.
Cambiar un punto de cualquiera de las parejas al color ausente $i$
permite duplicar el color de la otra pareja.
Cambiar los dos de destino $i$ duplica $i$.
Si se borraron puntos de clases distintas,
quedan dos clases unitarias y una doble.
La coloración original restringida se obtiene por el cambio de un punto borrado.
Los dos cambios individuales en la clase doble permiten duplicar cada otro color.
En ambos casos se alcanzan las tres composiciones.
Por TUPX3 se tienen tipos universales sobre todos los subconjuntos propios de rango tres.
Esto demuestra la optimalidad anunciada. $\square$

## 7. Controles

El [programa](tipos_por_restriccion.py) reconstruye las restricciones
del ejemplo y verifica por separado las reglas y los dos conteos.
El [registro](tipos_por_restriccion.log) incluye las 1024 subfamilias
que se obtienen al elegir entre las nueve coloraciones y la omitida.
Comprueba también los numeradores completos por inclusión y exclusión
y por conjuntos generadores para las 42 restricciones del ejemplo de tamaño
entre tres y seis, con tres vectores de pesos cada una.
Se exige el fallo para la restricción de seis.
Otros controles usan matroides uniformes y una recta con un punto exterior.
Los ensayos no intervienen en las pruebas.

~~~sh
python3 -B tipos_por_restriccion.py | diff - tipos_por_restriccion.log
~~~
