# Revisión de los pesos en un arco

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto ni el código.

**Dictamen.** [ARCO](ARCO.md) pasa la lectura y los controles de ideales completos. La demostración admite borrar cualquier subconjunto de los marcados con tal de conservar rango tres. Abajo se distingue la prueba general de los ejemplos reconstruidos para comprobarla.

## Orden común y pesos

Sea r el tamaño del arco original A, incluidos los puntos que se van a eliminar. Para un orden de inserción $x_1,\ldots,x_m$ con $m\le r$, elegimos $r-1$ posiciones distintas de masa d en la lista ordinaria. En el paso j, las primeras $j-1$ de esas posiciones reciben, en su orden, los pesos de $x_1,\ldots,x_{j-1}$ además de d. Esto describe una contracción real porque las rectas $x_jx_i$ para $i<j$ son distintas y cada una ya contenía masa ordinaria d. El resto de la lista es el multiconjunto inicial tras retirar esos $j-1$ lugares. La identificación de las clases ordinarias puede cambiar entre pasos.

Al pasar a $j+1$, un solo lugar aumenta en el peso de $x_j$. Si un corte anterior de la escalera separaba lados de tamaños $l,M-l$, en la nueva escalera los lados correspondientes son $l,M-l+a_j$ o $l+a_j,M-l$. Cada rectángulo previo queda contenido en su sucesor. La cara de coordenada cero del pegado de [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md) es exactamente esa escalera. Así se puede iterar sin cambiar de eje. Borrar marcados sólo acorta la lista que se inserta y deja intacta la lista de masas del fondo. Para $r=1$ no hay lugares que reservar y para $r=0$ basta el fondo.

## Alcance de la primera cara

Adoptamos la notación de ARCO. En un diseño de bloques de tamaño $q+1$ con $q\ge2$, cada marcado ve $r-1$ clases ordinarias de $q-1$ puntos y $t-r+1$ de q. En particular la masa d es positiva cuando se necesita. Verifiqué las dos cotas para la primera cadena de D′.

1. Si $1\le r\le t$, una recta tangente por un marcado deja q puntos, luego $K\ge q$. Para $q\ge3$ cada recta conserva al menos dos puntos y aporta al nivel $q-2$ dos menos la cantidad de marcados en ella. Tras excluir la recta final se pierde a lo sumo dos. La resta decisiva es
$$
2b-rt-2-(W-q)
=(t-r)(t-1)+\frac{(q-1)t(t-q-1)}{q+1}
+\frac{2t}{q+1}+q-3.
$$
Los dos primeros términos no son negativos y la suma de los dos últimos es al menos $q-1$. Por tanto $R_{q-2}\ge W-q\ge k$. El primer ladrillo mide al menos $q-1$ hasta el último piso.
2. Si $r=t+1$, todas las clases son de tamaño $q-1$. Se tiene $K\ge q-1$. Para $q\ge4$ cada recta secundaria aporta al menos una unidad en el nivel $q-3$. En rango tres el número de secundarias es al menos $W-1$, así que el ladrillo extremo mide al menos $q-2$ en todo piso.

En el primer caso con $q=2$ y en el segundo con $q\in\{2,3\}$ basta que el extremo sea positivo. Los cortes llegan al menos a k porque la última clase no supera K. El siguiente corte desde s excede a s a lo sumo en el tamaño de la clase mayor menos uno, dentro del extremo comprobado. Al dilatar por w se multiplican ambas dimensiones de cada rectángulo y se mantiene la inclusión de caras. Esto permite pesos de los marcados menores que el fondo.

Si Q es colineal, $t(q-1)\le q+1$ y $t\ge q+1$ dan sólo $q=2,t=3,r=4$. En ese caso el primer punto que se inserta está fuera de la línea de Q. Los generadores deben usar al menos una de sus copias, por lo que basta el intervalo por la escalera de la contracción. El resto usa el mismo paso anterior. Si $q=1$, el simplificado es uniforme y toda sucesión de borrado hasta dejar dos clases cumple las ventanas al conservar el orden relativo de las clases individuales.

## Control con incidencias reales

El [programa](control_arco.py) reconstruye nueve espacios y verifica que cada pareja esté en una única recta, que los tamaños de las rectas sean constantes y que no haya tres marcados colineales. En la tabla q siempre significa el tamaño de recta menos uno, incluso en los ejemplos afines.

| Espacio | Puntos | q | t | Tamaño máximo ensayado del arco |
|---|---:|---:|---:|---:|
| Plano proyectivo de orden 2 | 7 | 2 | 3 | 4 |
| Plano proyectivo de orden 3 | 13 | 3 | 4 | 4 |
| Plano proyectivo de orden 4 | 21 | 4 | 5 | 6 |
| Plano proyectivo de orden 5 | 31 | 5 | 6 | 6 |
| Ternas binarias en dimensión 4 | 15 | 2 | 7 | 8 |
| Ternas binarias en dimensión 5 | 31 | 2 | 15 | 16 |
| Plano afín de orden 3 | 9 | 2 | 4 | 4 |
| Espacio afín de dimensión 3 sobre el campo de 3 elementos | 27 | 2 | 13 | 8 |
| Plano afín de orden 5 | 25 | 4 | 6 | 5 |

Para los planos proyectivos se usan las gráficas homogéneas de la parábola con su punto en el infinito, y se añade el núcleo en característica dos. Para orden cuatro se usa el campo definido por $X^2+X+1$ sobre el de dos elementos. Los sistemas binarios tienen ternas $\{x,y,x+y\}$ de vectores no nulos y se eligen los puntos de primera coordenada uno. En los espacios afines se toman las gráficas de la parábola o los vectores de coordenadas cero y uno. Para las geometrías de dimensión mayor que dos se toma el matroide de rango tres del espacio lineal de puntos y rectas.

Para cada arco de tamaño máximo ensayado m se probaron los tamaños distintos de $\{1,2,3,m-1,m\}$. Se usaron $w=1,2$ y pesos $1+((3i+w)\bmod 5)$ para los índices i desde cero. El programa construye D′ desde las rectas realmente presentes en Q y verifica las composiciones, la inclusión de la cara y, en cada incorporación, que las masas ordenadas coincidan como multiconjunto con la contracción por incidencias. Cada prefijo ensaya a su vez la eliminación de los marcados restantes.

Se enumeran todos los monomios del ideal, se prueban sus divisores inmediatos y se exige que toda celda de grado inferior al esperado tenga un sucesor. Para la serie se multiplica el histograma por $(1-y)^3$ y se compara hasta el grado final con el numerador contado por las masas de rectas y los grados de los puntos de la restricción presente. Esta comprobación no utiliza la identidad del pegado como criterio de aceptación.

Pasaron **84 expansiones finales**, con **82 fondos de rango tres** y **2 fondos colineales**. Los primeros sumaron 409.563 monomios. Se controlaron **316 pegados** completos, con **3.082.947 monomios** contando por separado cada etapa. El programa usa un proceso de la cola compartida con 1 GB, sin dependencias externas, con tope de 100 segundos y sin archivos de entrada. Los casos enumerados no agotan los pesos ni los órdenes de inserción posibles.
