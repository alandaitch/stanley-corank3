# Una cadena de excepciones en el árbol de cajas de un plano proyectivo

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general de Stanley.

## 1. Repartos y rayos

En una geometría simple de rango tres, una caja tiene tres partes no vacías
y disjuntas. Su soporte es la unión de sus partes. Recibe los subconjuntos
del soporte que tocan las tres partes. Un reparto es una familia de cajas
que recibe una vez cada conjunto de rango tres y ninguna vez los otros.
En particular, ninguna recta puede cortar las tres partes de una caja.

En un árbol de [Orígenes y subconjuntos](ORIGENES_Y_SUBCONJUNTOS.md),
abreviado OS, el soporte de la raíz es el conjunto de puntos. Cada hijo
tiene por etiqueta el soporte del padre menos una de sus partes. Puede
ser hoja, en cuyo caso carece de caja. Todo descendiente tiene etiqueta
contenida en la de su antepasado. OS, §§2–4, obtiene estos árboles para
toda M-partición en tres variables cuando los pesos cumplen
$$
      \sum_i k_i a_i=\sum_i a_i,\quad k_i\in\mathbb Z_{\ge0}
         \quad\Longrightarrow\quad k_i=1\quad\text{para todo }i.    \tag{1}
$$
El argumento combinatorio de los §§2–3 no usa pesos.

Fije un punto $p$ de un plano proyectivo finito de orden $q$.
Los **rayos** son las rectas por $p$ quitando el propio punto.
Usaremos dos hechos. Cada rayo tiene $q$ puntos. La recta por dos
puntos en rayos distintos corta una vez cada rayo. Podemos trabajar también en otra geometría simple de rango tres.
Allí elegimos rayos por el mismo $p$, todos de tamaño $q\ge2$
tras retirar $p$. Pedimos que cada recta por puntos de dos rayos
distintos corte una vez cada rayo elegido.
Se admiten puntos exteriores a la familia.

**USS1.** Sean $A,B$ uniones disjuntas de rayos, cada una con al menos
dos rayos. Denote por $S(A),S(B)$ los soportes de las cajas que reciben
a $A,B$ en un reparto. Se cumple
$$
                  S(A)\cap B\ne\varnothing\quad\text{o}\quad
                  S(B)\cap A\ne\varnothing.                       \tag{2}
$$
Esto incluye todo reparto, aunque no se haya construido un árbol.
Las uniones tienen rango tres, pues hay al menos dos puntos en un
rayo y un punto fuera de su recta.

## 2. Los tres soportes

Suponga que fallan ambas alternativas. Retire las dos cajas receptoras
y restrinja las demás a $A\cup B$, intersectando sus partes con esa unión.
Descarte las que pierden una parte. Todo generador que corta ambos lados
y está en $A\cup B$ se sigue recibiendo exactamente una vez, pues ninguna
de las dos cajas retiradas podía recibirlo. Ni $A$ ni $B$ se reciben.
Las cajas restantes siguen sin recibir conjuntos de rango menor que tres
y no hay repeticiones.

La caja que recibe $A\cup B$ tiene una parte $U\subseteq A$, pues
no recibe $B$, y otra $V\subseteq B$, pues no recibe $A$. Llame $W$
a la tercera. Denote los rayos de $A$ por $A_i$ y los de $B$ por $B_j$.
Marque los puntos de $U\cup V$. Cada recta por $u\in U$ y $v\in V$
tiene marcados todos sus puntos de $A\cup B$ por la prohibición de
tres partes en una recta.

Fijando $u$, la proyección por $u$ entre dos rayos de $B$ es una
biyección que conserva los marcados en ambas direcciones. Así todos los
$B_j$ tienen el mismo número $s>0$ de marcados. Con $v$ fijo resulta
lo mismo en los $A_i$, con número $r>0$. Ahora proyecte por $u$ de
un rayo $B_j$ a un rayo $A_i$ distinto del que contiene $u$. La
imagen de los $s$ marcados está dentro de los $r$ de $A_i$. Por
simetría se obtiene la desigualdad inversa. Por tanto $r=s<q$, donde
la desigualdad estricta se debe a $W\ne\varnothing$.

En particular, la recta por dos marcados de rayos distintos de $B$
corta en un marcado cada rayo de $A$. En efecto, proyecte por el primero
de esos dos puntos desde el rayo de $A$ al del segundo punto de $B$.
La inyección entre marcados es sobreyectiva por la igualdad $r=s$.

Los conjuntos $V\cup W$ y $U\cup W$ cortan ambos lados y tienen rango
tres. El primero contiene todo $B$ y puntos de $A$ y el segundo todo
$A$ y puntos de $B$. Las cajas que los reciben tienen exactamente esos
soportes, pues cualquier aumento añadiría un punto de la parte omitida
de la primera caja. El soporte aumentado lo recibirían dos cajas.

A lo sumo una de estas dos últimas cajas recibe $W$. Por simetría
suponga que la de soporte $V\cup W$ no lo recibe. Tiene una parte
$V'\subseteq V$ y, como tampoco recibe $B$, otra $U'\subseteq A\setminus U$.
Tome $u'\in U'$ y $v'\in V'$. La recta $u'v'$ corta en un punto $w$ otro
rayo de $B$. Como todo $B$ está en el soporte y $w\notin U'$, debe
cumplirse $w\in V'$. Los dos marcados $v',w$ fuerzan que $u'$ sea
marcado, contradicción. Esto prueba USS1. $\square$

## 3. Una sola cadena de excepciones

Volvemos al plano completo. Suponga que las partes de la raíz son $\{p\},A,B$. Aquí admitimos un
solo rayo en uno o ambos lados. La ausencia de rectas tricolores fuerza
que $A,B$ sean uniones de rayos completos.

Desde los dos hijos que conservan $p$ siga estos pasos.

- Al llegar a una hoja, termine ese camino.
- Si la caja ya no tiene la parte $\{p\}$, señálela y termine ese camino.
- Si tiene la parte $\{p\}$, señálela cuando el hijo que omite $p$ sea
  interno. En ambos casos siga por los dos hijos que conservan $p$.

**USS2.** Todas las cajas señaladas son comparables por ascendencia.
En particular, uno de los dos subárboles laterales enteros tiene la
siguiente estructura. En cada caja figura la parte $\{p\}$, su hijo que
omite $p$ es hoja y las otras partes dividen los rayos presentes en dos
grupos no vacíos. Si ese lateral tiene $k$ rayos, posee $k-1$ cajas.

**Prueba.** La etiqueta de cada nodo visitado es $\{p\}\cup C$ con $C$
unión de rayos completos, por inducción y la prohibición de tres colores.
En cada señal hay una caja de ese subárbol que recibe $C$. Puede ser
la propia caja, si ya no tiene la parte $\{p\}$, o la del hijo que
omite $p$. Por tanto $C$ contiene al menos dos rayos.

Dos señales incomparables darían uniones disjuntas $C,D$, pues se
separaron en una bifurcación que conservaba $p$ en ambos caminos.
La caja que recibe $C$ tiene soporte contenido en $\{p\}\cup C$
y análogamente para $D$. Contradice USS1.

En el lateral sin señales, los hijos que conservan $p$ y tienen al
menos dos rayos son internos. Para verlo, su etiqueta tiene rango tres
y ningún antepasado la recibe. En cada antepasado toca dos partes, una
de ellas $\{p\}$, y solo el hijo del camino puede contenerla. Un
descendiente estricto tampoco la contiene entera. La etiqueta de un
solo rayo con $p$ es colineal y exige hoja. Queda un árbol binario
con $k$ hojas al ignorar las hojas que omiten $p$. $\square$

En particular todo generador contenido en el lado sin señales lo recibe
el subárbol de la raíz que omite $p$. No lo recibe una caja lateral,
pues en ese lado exige $p$ y en el opuesto falta todo el conjunto.

## 4. Dos consecuencias para las cajas geométricas

En OS bajo (1), el origen $b(v)$ está en exponentes y
$n-|b(v)|=w(S_v)$, donde $|b|$ suma las coordenadas, $w$ suma los
pesos y $n$ es el peso total. Para $C_1,\ldots,C_t$ uniones disjuntas
de al menos dos rayos cada una, escriba $v_i$ para la caja receptora
de $C_i$ y $m_i$ para el peso mínimo individual de $C_i$.

**USS3.** Se cumple la cota
$$
  \sum_i m_i\big(n-|b(v_i)|-w(C_i)\big)
               \ \ge\ \sum_{i<j}m_i m_j .
$$
En efecto, para cada pareja $i,j$ oriente de $i$ a $j$ si $S_{v_i}$
toca $C_j$, o al revés según (2), eligiendo una sola dirección cuando
sirven ambas. El exceso de masa en el sumando $i$ domina la suma de
los $m_j$ sobre sus flechas salientes. Esto vale aun si se repiten
cajas entre los $v_i$.

**USS4.** Suponga que en la raíz las partes de los ejes $x,y,z$ son
$\{p\}, B,A$ en ese orden, con masas $a,b,c$. Si el lateral con
etiqueta $\{p\}\cup A$ conserva el eje $x$ para la parte $\{p\}$ en
cada caja y carece de señales, su unión es
$$
 [0,a)\times
 \bigcup_{j=1}^{k-1}[b,b+t_j)\times[0,c-t_j),
$$
donde $t_j$ son las sumas de los primeros $j$ pesos de rayos para un
orden de los $k$ rayos de $A$. En la expresión se entiende que el
desplazamiento común de la coordenada $y$ es $b$.

En efecto lea en cada bifurcación primero los rayos de la parte $y$ y
luego los de la parte $z$. Tras trasladar $y$ por $-b$, la caja inicial
cubre el rectángulo del corte entre los dos grupos. Por inducción, la
rama del primer grupo añade la porción superior de los rectángulos de
sus cortes, trasladada en $z$ por la masa del segundo grupo. La rama
del segundo añade la porción derecha, trasladada en $y$ por la masa
del primero. Las porciones restantes ya están en el rectángulo central.

Si no hay señales en ninguno de los dos laterales y $x$ se conserva
en ambos, queda así una capa completa de espesor $a$ con el orden del
lado $B$ seguido del de $A$. Todas las demás cajas empiezan en
$x\ge a$ y, al restar $a$ en ese eje, forman un ideal con el reparto
para la restricción sin $p$. La condición de ideal se conserva al
recortar y trasladar, y todo generador sin $p$ solo puede recibirse
en estas cajas. Esto recupera un paso del pelado. USS2 permite que
cambie el eje de $p$ o que haya una cadena de señales. No se deduce
que toda M-partición admita ese paso.

## 5. Control auxiliar

[Programa](control_un_solo_subarbol.py) y [registro](un_solo_subarbol.log).
Se construyen rayos y transversales con una matriz ortogonal de orden
primo. Con cuatro rayos de orden tres se recorren todos los pares de
partes $U,V$. En orden cinco se limita $V$ a uniones de rastros en
$B$ de las transversales por un punto de $U$, condición necesaria por
la ausencia de rectas tricolores. En cada primera caja admisible se
ensayan en los dos soportes todas las cajas que evitan a la vez $W$
y el lado intacto. En los tres casos hay cero posibilidades. Las
pruebas anteriores no dependen de esos cálculos.

~~~sh
python3 -B control_un_solo_subarbol.py
~~~
