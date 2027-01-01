# Revisión de Plano con una altura más que el mínimo

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Plano con una altura más](PLANO_CON_UNA_ALTURA_MAS.md), PA, junto con [Puntos omitidos por un eje](PUNTOS_OMITIDOS_POR_UN_EJE.md), PO. Cuando se omite la recta entera, PO asigna la capa auxiliar a la recta del infinito y todas las reales a los demás rayos. Los $r$ puntos afines son las coordenadas de las diferencias. La generación entera requerida se obtiene de [Elección de un lado](ELECCION_DE_UN_LADO.md) por la igualdad de retículos del §4 de PO.

Recalculé las identidades de PA, §2. Las $q+1$ rectas de una capa tienen $q(q+1)$ intersecciones con multiplicidad de parejas ordenadas de direcciones distintas. En dos capas se suman además $qh$ al contar las parejas de la misma dirección que coinciden. Esto da la norma y (2) tras restar la fila de unos y dividir por $q$. La fórmula $TU=Q$ se verifica recta por recta. Como $D$ es sobreyectiva en enteros, todo elemento de su núcleo módulo $q$ se levanta al núcleo entero tras restarle un múltiplo de $q$. La existencia de un hueco fuerza una coordenada invertible en el generador. Las dos cotas de norma para la proporción y su inversa dan $a^2,b^2\le q$ porque $q^2/(q-1)=q+1+1/(q-1)$. Así $ab\le q$ y si es uno módulo $q$ tiene que valer uno.

Dos filas congruentes distintas difieren por una raíz $e_x-e_y$, por la suma nula y el cuadrado de norma menor que tres. En la alternativa de una sola sustitución, al restar $(\mathbf1_B-\mathbf1_A)/q$ queda un vector entero de suma uno. En $B$ las entradas de la fila original son $1/q$, en $A$ son $-1/q$ o $(q-1)/q$ y en el resto son cero. Por tanto la diferencia es realmente un vector unitario de centro en $A$. En las demás filas no concurrentes, las dos clases de congruencia opuesta suman $e_x+e_y$ pues la suma es entera, no negativa y de norma menor que dos. En efecto sus entradas antes del redondeo son al menos $-2/q>-1$. Al sumar las columnas de $D$ con los signos correspondientes hay a lo sumo tres sumandos con entradas de valor absoluto a lo sumo uno, así que una congruencia a cero es una igualdad. La positividad de los espesores y el rango en $DT=I$ dan el caso 3. Para volver al caso 1 se asigna un haz a cada una de las dos columnas iguales, uno por $x$ y otro por $y$. El centro repetido pasa a ser $y$.

## 2. Segunda lectura y todos los caminos

En PA, §4, las dos columnas de $c$ completan su columna regular y las demás incluyen $e_z$. Al trasladar $qe_z$ al miembro de la relación se obtiene un generador primitivo porque hay coeficientes de módulo uno y el núcleo tiene rango uno. Su coordenada de módulo $q$ impide diferencias de indicadores no nulas para **cada** recta. Así se fuerzan todos los conjuntos de índices incluso si se admiten elecciones arbitrarias por capa.

Para la dirección de $xy$ se evita $z$ y se pueden usar como $y$ al menos $h-1$ opciones por cada $x$ indicado. La elección para ese rayo no contiene ninguno de los dos pasos de $c$. Los índices de $x,y$ no se pueden agrupar juntos por la capa de $B_1$ que sigue a la de $x$. La coordenada de $z$ vale uno en el origen del camino, solo cambia en las flechas de esos dos índices y obliga a quitarla antes de agregarla. La de $x$ vale cero en el origen y solo la agrega su propia flecha. El tramo de $y$ empieza en su índice pues el precedente se asigna a otra recta. Por ello el origen de esa flecha contiene la suma parcial que ya incluye a $x$. La contradicción no presupone el orden de las flechas ni dónde se subdividen los demás tramos.

En PA, §5, verifiqué (3) al sumar las contribuciones de los haces a $DT$ y separar los cambios entre $A,B$. Los únicos posibles centros ausentes pertenecen a esas dos rectas. Para cada uno, (3) fijaría $v$ como su vector unitario con signo, luego hay a lo sumo uno. La alternancia se aplica a las regulares dentro de un mismo tramo. Las demás capas de ese tramo no cambian la coordenada de $z$. Si $x$ está entre dos regulares de $B$, el valor $v_x=-1$ dejaría dos incrementos sucesivos en esa coordenada, imposible para indicadores. Para el $y$ posterior basta que haya una regular intermedia ajena al camino. La flecha de $y$ puede empezar antes de su índice, pero siempre después de la capa de $x$, y esa coordenada no cambia entre ambas capas. De nuevo se contradice la condición sobre el origen de la flecha. La segunda lectura no dejó objeciones.

## 3. Refuerzo del §5 a órdenes desde 17

El corolario de PA, §5, vale ya para $q\ge17$. Solo queda acortar el paso de alternancia. Conservemos los nombres del §5 con $v_z>0$.

**Observación.** Si todos los centros repetidos están fuera de $A\cup B$, llamemos $P\subseteq A$ y $Q\subseteq B$ a los centros donde se efectuó la sustitución. En esta hipótesis participan una vez cada uno y $m=|P|+|Q|$. Al sumar sus columnas con los signos de PA, por (3) queda
$$
                    (q-m)v=\mathbf1_P-\mathbf1_Q .
$$
Aquí $q-m\ne0$ porque en caso de igualdad los dos conjuntos disjuntos serían vacíos, contra $m=q$. Por tanto todo punto del soporte de $v$ es un centro presente en $A\cup B$.

**Si falta algún centro**, es $z\in B$ y $v=e_z$ por (3). La observación implica que al menos uno de los repetidos está dentro de $A\cup B$. Así hay a lo sumo un punto exterior prohibido por la condición de evitar centros repetidos y a $z$. Se apartan a lo sumo cuatro capas, ya que $z$ no tiene capa propia. Hay al menos $2q-3>5\cdot6$ regulares entre a lo sumo cinco tramos. Tome siete regulares consecutivas de uno de ellos y elija la primera de $A$ como $x$, en posición uno o dos. Se tiene $v_x=0$ directamente.

**Si todos están presentes**, hay un solo centro repetido $f$. Por la observación, $f$ y $z$ no pueden ser ambos exteriores a $A\cup B$. Se apartan las dos capas de $f$ y a lo sumo otra por $z$. Hay al menos $2q-2>4\cdot7$ regulares entre a lo sumo cuatro tramos. Tome ocho regulares consecutivas de uno de ellos y elija $x$ en $A$ en posición dos o tres. Las dos regulares vecinas son de $B$, lo que da $v_x=0$ como en PA.

En ambas situaciones, a distancia tres y cinco después de $x$ en la lista de regulares hay dos posibilidades para $y$ en $B$. La recta $xy$ solo corta a $A,B$ en esos dos centros regulares, distintos de $z$. El único posible punto exterior prohibido excluye a lo sumo una posibilidad. La contradicción por caminos del §5 de PA se aplica a la otra. $\square$


## 4. Control independiente

Escribí el [programa](revision_plano_con_una_altura_mas/prueba.py) antes de ver el del autor. El [registro](revision_plano_con_una_altura_mas/prueba.log) se reproduce desde esa carpeta con Python 3.12 y las aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

En los órdenes cuatro y cinco se recorren respectivamente 1 024 y 15 625 elecciones de una recta por dirección. Para cada fila no concurrente se consideran todos los múltiplos por unidades módulo $q$ que también aparecen, con 3 408 y 27 000 comparaciones de pares ordenados.

Para el §4 de PA se usan órdenes cuatro y ocho. Se comprueban los indicadores parciales, el rango, todas las ecuaciones (1) y la relación primitiva. Los pesos de base $a_j$ se obtienen multiplicando el ejemplo de PA por $h$. Para garantizar unicidad en toda la lista de $m$ puntos, incluidos los del infinito, se usan pesos $a_j b^m+b^j$, $0\le j<m$, con $b$ mayor que la suma de los $a_j$ más $m$. El total no llega a $b$ veces el menor peso, de modo que al representar el total las cifras bajas fuerzan todas las multiplicidades. En orden cuatro se verifican además las $2^{17}$ columnas binarias posibles de asignación.

Para cada recta afín se ensayan por programación dinámica todos los órdenes de las flechas y las divisiones de sus índices en tramos consecutivos. En el estado con vértice $V$ y conjunto de índices restantes, un tramo $[i,j]$ requiere $S_{i-1}\subseteq V$. Se toma $C=V\setminus S_{i-1}$, se exige $C\cap S_j=\emptyset$ y se pasa a $C\cup S_j$. Se omiten las coordenadas constantes del infinito. Al permitir cualquier división y cualquier $C$ compatible se incluyen todos los caminos de PO. Fallan seis de veinte rectas y veintiocho de setenta y dos, incluidas las tres y catorce del obstáculo de PA, respectivamente.

Se comprobaron además los recuentos de regulares hasta orden 300 y las elecciones con todas las exclusiones posibles de los tramos indicados en PA y en el refuerzo del §3. Reproduje el registro del autor, incluidas las sesenta rectas del obstáculo en orden dieciséis.
