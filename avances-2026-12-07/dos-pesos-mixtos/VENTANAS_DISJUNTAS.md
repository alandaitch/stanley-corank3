# Distancia sin cota a los prefijos ideales por ventanas disjuntas

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

En un ideal de orden puro, una M-partición consiste en intervalos de
monomios disjuntos que lo cubren y terminan en maximales. Un *M-shelling*
es una M-partición ordenada con cada prefijo un ideal de orden. Usamos las
convenciones de [Tres cajas necesarias](TRES_CAJAS_NECESARIAS.md), en
adelante TC. Para dos conjuntos de la misma cardinalidad medimos distancia
por la cantidad de elementos del primero que faltan en el segundo. Se
puede aplicar a conjuntos de sitios o a conjuntos de cajas.

**Teorema candidato a mano.** Para cada entero $m\ge1$ hay una matroide
de corrango tres y rango $26m-3$ cuyo vector de independencia $h$
tiene en tres variables las siguientes realizaciones.

1. Hay $2^m$ ideales puros distintos con M-partición, indexados por
   subconjuntos $I\subseteq\{1,\ldots,m\}$. Entre ellos exactamente
   el de $I=\varnothing$ admite un *M-shelling*.
2. Entre los ideales de $I$ y $J$ la distancia en sus sitios es
   $2|I\triangle J|$, y en las M-particiones dadas es $3|I\triangle J|$.
3. Para **cualquier** realización en tres variables de $h$ con
   *M-shelling*, su distancia en sitios al ideal de $I$ es al menos
   $\lceil |I|/2\rceil$. Su distancia en cajas, midiendo el
   *M-shelling* frente a la M-partición dada de $I$, es al menos $|I|$.

Se obtiene distancia total sin cota incluso si solo se contabilizan los
cambios de maximales. Esto vale también minimizando sobre las permutaciones
globales de los ejes. El enunciado no implica una cota inferior creciente
para el tamaño del **mayor paso** de una cadena. En la familia dada
se puede cambiar un bloque por vez en pasos de tres cajas.

## 2. Restricción a un filtro principal

En exponentes escribimos $[b,p)=\prod_j[b_j,p_j)$ con sitio $p$.
El maximal de esa caja es $p-\mathbf1$. Para un vector entero $v\ge0$
restrinjamos el ideal a los exponentes $x\ge v$ y restemos $v$.
El resultado es un ideal de orden, quizá vacío. De una M-partición se
retienen las cajas con $p_j>v_j$ en cada eje, reemplazándolas por
$$
                   [\,\max(0,b-v),p-v\,).
$$
El máximo es por coordenadas. Los sitios supervivientes son exactamente
los de la restricción después de trasladarlos, porque cada monomio
retenido está dominado por un maximal también retenido. Si el ideal
inicial era puro sigue habiendo un grado común de los maximales.
La misma operación se aplica a cada prefijo, de modo que la restricción
de un *M-shelling*, omitiendo intervalos vacíos, es un *M-shelling*.

## 3. Dos bloques locales

Tomamos la simplificación de rango tres de TC, §2, con seis puntos de
pesos $9,5,4,3,3,2$ en orden desde el índice cero y rectas largas
$\{1,3,5\},\{0,3,4\},\{2,4,5\}$. Denotamos por $A$ la partición
inicial y por $B$ la partición que allí se exhibe con prefijos ideales.
Se usan únicamente las dos tablas y la identidad polinomial, que pueden
comprobarse a mano. Ambas tienen siete cajas, de las cuales cuatro
coinciden. De los siete sitios coinciden cinco, pues el sitio $(5,9,12)$
del $P_2$ inicial se conserva con otro origen.

Damos una verificación directa de que el ideal de $A$ no tiene
*M-shelling* aun cambiando toda la partición. Los sitios son

| $R$ | $P_0$ | $Q_0$ | $P_1$ | $Q_1$ | $P_2$ | $Q_2$ |
|---|---|---|---|---|---|---|
| $(11,7,8)$ | $(14,3,9)$ | $(13,7,6)$ | $(12,11,3)$ | $(8,10,8)$ | $(5,9,12)$ | $(11,5,10)$ |

Si una caja $[b,p)$ fuese la última, el prefijo anterior sería la unión
de los $[0,q)$ de los demás sitios. En cada eje $j$ el origen satisface
$$
      b_j\le \max\Big(\{0\}\cup\{q_j:q\ne p,\ q_l\ge p_l
                                            \text{ para }l\ne j\}\Big).
$$
En efecto, para $b_j>0$ el vecino inmediatamente inferior de la esquina
más alta de esa cara debe estar cubierto. Tampoco puede ningún $q$
dominar estrictamente a $b$ en todos los ejes.

Estas dos condiciones son incompatibles para los seis sitios no centrales,
tanto con $R$ como sin él. Esta tabla da cotas superiores por coordenadas,
leídas de los sitios. En cada fila el sitio de la última columna domina
estrictamente las dos cotas.

| $i$ | Cota para el origen de $P_i$ | Cota para el origen de $Q_i$ | Sitio |
|---|---|---|---|
| 0 | $(11,0,0)$ | $(11,3,0)$ | $P_1$ |
| 1 | $(0,7,0)$ | $(0,7,3)$ | $P_2$ |
| 2 | $(0,0,8)$ | $(5,0,8)$ | $P_0$ |

Así solo $R$ podría ir último y al retirarlo ya no hay candidato.
En particular no hace falta el barrido de TC para esta conclusión.

## 4. Pegado de los bloques

Tomamos $m$ copias de la simplificación anterior y declaramos ordinarias
todas las parejas entre distintas copias. Cada pareja está en una única
recta y hay triples independientes, por lo que se obtiene una geometría
simple de rango tres. Se usan los pesos anteriores en cada bloque y se
toma el dual de la expansión.

Aplicamos el teorema de bloques disjuntos de
[Unir certificados](../../continuacion-ponderada/raiz/UNIR_IDEALES.md),
permutando los ejes. Para ambas proyecciones, $xz$ leída en $x$ e $yz$
leída en $y$, usamos en cada bloque los cortes
$$
                    0,\ 9,\ 14,\ 18,\ 21,\ 24,\ 26 .
$$
Todos los sitios de $A,B$ satisfacen la condición de la escalera.
Para $d$ igual a su coordenada $x$ o $y$, se tiene $d\le14$ y la
coordenada $z$ no supera 17 si $d\le9$ ni 12 si $d>9$.

Recordamos la disposición para comprobar las M-particiones y las
distancias. Tomemos
$$
           X_i=26(m-i),\qquad Y_i=26(i-1),\qquad v_i=(X_i,Y_i,0).
$$
Al bloque $i$ se le asigna $A$ si $i\in I$ y $B$ si $i\notin I$,
trasladando sus cajas por $v_i$. Para cada $i<j$ usaremos los
rectángulos de la cuadrícula de cortes en la región
$[X_j,X_j+26)\times[Y_i,Y_i+26)$. Para cada par de intervalos
consecutivos en las listas de cortes, digamos $[c',c)$ y $[d',d)$,
la caja mixta es
$$
 [X_j+c',X_j+c)\times [Y_i+d',Y_i+d)
       \times[0,26m-X_j-c-Y_i-d).
$$
Se omite si la altura es cero. Aquí se toma el producto de todos los
intervalos de la primera lista con todos los de la segunda.

Por el teorema citado la unión es un ideal puro con la serie requerida.
Las cajas dadas son disjuntas y cada sitio suma $26m$, por lo que hay
una M-partición. En total hay
$7m+36\binom m2-(m-1)=18m^2-12m+1$ sitios. Solo se omite una caja por
cada pareja de bloques consecutivos. Si todos los bloques son $B$ se
ordenan primero las cajas mixtas por suma creciente de las coordenadas
de su origen. En los ejes horizontales, las cajas anteriores que se
necesitan para cubrir sus vecinos inferiores tienen origen estrictamente
menor en uno y la misma coordenada en el otro. En el eje vertical cada
caja parte de cero. Se pueden completar después los bloques locales
en cualquier orden, usando dentro de cada uno el de TC. Los vecinos
inferiores fuera de cada bloque están cubiertos por las cajas mixtas.
Se obtiene el *M-shelling* declarado.

## 5. Las distancias

Entre los sitios positivos $p$ de suma $26m$ separemos las ventanas
$$
          W_i=\{p:p_x>X_i,\ p_y>Y_i\}.
$$
Son disjuntas. Si $i<j$, entonces $X_i+Y_j\ge26m$. Los sitios de
la construcción que pertenecen a $W_i$ son exactamente los del bloque
$i$ trasladado. Ninguna caja mixta tiene su sitio allí. Por tanto el
§2 con $v_i$ recupera el ideal local correspondiente. Si $i\in I$
queda excluido cualquier *M-shelling* del ideal global. Como las
cajas mixtas son comunes, las distancias entre las construcciones
se obtienen sumando las del §3.

Sea ahora una realización arbitraria del mismo vector con *M-shelling*.
Por el §2 para cada $i\in I$ su conjunto de sitios en $W_i$ debe diferir
del original. Cada ventana consume al menos un sitio de la diferencia
simétrica entre las dos listas globales. Éstas tienen la misma cantidad
de sitios por el coeficiente final de $h$. De ahí la cota
$\lceil |I|/2\rceil$ para la cantidad de sitios retirados.

Para las cajas hay una cota directa. No pueden conservarse **todas**
las cajas de $A$ de una misma ventana, pues sus dependencias internas
ya prohíben cualquier orden. En efecto, los vecinos requeridos por
$P_0,P_1,P_2$ de TC, §2, pertenecen a $Q_2,Q_0,Q_1$, respectivamente.
A su vez $Q_i$ requiere a $P_i$. Las seis dependencias se mantienen
al trasladar el bloque y forman un ciclo. Ningún intervalo añadido
puede apropiarse de un vecino ya cubierto. En cada ventana de $I$
falta por tanto al menos una de las cajas dadas. Esto prueba la cota
para las cajas y completa la demostración. $\square$

## 6. Comprobación auxiliar

El [programa](control_ventanas_disjuntas.py) recorre los 30 ideales de
las familias con uno a cuatro bloques, comprueba las distancias por
parejas, las restricciones y las series por las masas de todas las rectas.
Para la elección de todos los bloques con prefijos verifica un orden
completo. Puede reproducirse el [registro](ventanas_disjuntas.log) con
Python 3.10 o posterior y las aserciones activas.

~~~sh
python3 -B control_ventanas_disjuntas.py | diff - ventanas_disjuntas.log
~~~
