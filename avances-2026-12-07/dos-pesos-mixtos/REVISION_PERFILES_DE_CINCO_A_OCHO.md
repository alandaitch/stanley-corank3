# Revisión de Perfiles de cinco a ocho unitarios

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Reducciones e incidencias

Revisé [Perfiles de cinco a ocho unitarios](PERFILES_DE_CINCO_A_OCHO.md). Las referencias del §1 cubren las alternativas allí indicadas. La parte comprobada nuevamente aquí es el tramo finito con $5\le u\le8$ y $3\le d\le31$. No se repiten los cálculos auxiliares de los teoremas anteriores.

En el §2, si una recta de corte positivo tiene $i$ unitarios y $j$ dobles, por el mínimo de exteriores se cumple $u+d-i-j\ge6$. Se obtienen $W-c\ge6$ y $W-c\ge12-u+i$ contando respectivamente la masa y el doble de la cantidad de puntos menos los unitarios en el exterior. Además $i\equiv c\pmod2$. Así se justifica el límite inicial de las particiones.

Verifiqué el argumento de rango de la matriz de incidencias. La matriz de unos es semidefinida positiva y sumar una diagonal estrictamente positiva da rango completo. Para cada unitario la diagonal adicional es el número de rectas hacia los demás unitarios menos uno. Es positiva por no colinealidad. Contando las multiplicidades de rectas con dos o más unitarios, recuperé 4, 9, 20 y 44 listas posibles para $u=5,6,7,8$ respectivamente.

En la cuenta de incidencia mixta verifiqué por separado los casos pares e impares de $i$. Si $c>0$, la resta del término $(c+3)/2$ en el caso impar deja $\lfloor i/2\rfloor(c+3)-\binom i2$. Si $i=3$ y $c=0$, hay una recta de masa tres que resta uno, justificando la puntuación de omisión. Para $i=2,j=0$ la cota admite exceso de dos, que amplía el barrido. Es correcto tomar el máximo de la puntuación por índice $R$ puesto que solo se necesita una cota inferior de $g$. Verifiqué el intercambio de dos cortes de la misma paridad, incluidos los casos de omisión permitida.

## 2. Segundo recorrido

Programé un segundo recorrido a partir de las fórmulas y criterios comunicados antes de consultar el código del autor. Los archivos son [prueba.cpp](revision_perfiles_de_cinco_a_ocho/prueba.cpp), [prueba.py](revision_perfiles_de_cinco_a_ocho/prueba.py) y su [registro](revision_perfiles_de_cinco_a_ocho/prueba.log). La instrucción de reproducción desde su carpeta es

~~~sh
python3 -B prueba.py
~~~

El programa espera la tabla del artículo en la carpeta superior. También acepta como argumento su ruta. Utilicé Python 3.12.16 y un compilador C++17. La implementación de revisión cuenta las listas por sus multiplicidades de tamaños tres a siete y recupera el número de doses por resta de las parejas cubiertas. Basta una ocurrencia entre las de tamaños cinco a siete porque dos tamaños de al menos cinco excederían $u+1$ en su suma.

Para calcular la puntuación separo los cortes por paridad y uso sumas de prefijos en cada lista decreciente. Un tamaño obligatorio, si existe, tiene factor al menos dos y en su paridad solo puede competir con tamaños de factor uno. En efecto seis y cuatro ya sumarían diez. Para ese tamaño obligatorio uso el mayor corte permitido y la suma del prefijo admisible de factor uno con esa posición borrada. Si no hay obligación en la paridad par, los cuatros reciben un intervalo consecutivo desde la primera posición admisible, con longitud acotada por su multiplicidad y la cantidad de posiciones restantes. Se cuenta dos veces su suma y se añade el prefijo admisible de los doses borrando ese intervalo. En la paridad impar descuento los treses no atendidos. Estas fórmulas implementan el máximo por intercambio sin construir las asignaciones.

El número de particiones se comprueba de nuevo en Python por el producto de las series geométricas $1/(1-x^c)$ sobre los tamaños admitidos, truncado en grado $W$ y omitiendo el grado cero. En cada par formado por partición e índice $R$ se cuenta la progresión de valores de $g$ que admiten $D$ entero positivo. Se usa $A=F-g$ y
$$
                     8(q-D)=A+4g-2L.
$$
Por tanto si $A\ge\sigma$, solo hace falta continuar en $4g\le 2L-8-A$. Si $A<\sigma$, también se continúa cuando $g\le W+T-3-A$. El resto se resuelve por el criterio inmediato de cuadrados o el de colores de NU. Esta poda es previa al recorrido individual de los parámetros $g$.

## 3. Criterios y excepciones

En los §§3.1–3.3 comprobé los presupuestos de cuadrados. Para un rectángulo $x$ por $y$ con ambos lados pares la reserva de base y protecciones requiere $xy/4+(x+y)/2$ cuadrados. La esquina externa noreste no hace falta. La suma máxima de coordenadas en las franjas de protección es $x+y$, que cabe con $T\ge x+y+1$. También basta la inclusión rectangular indicada. Reconstruí las marcas de los cuatro rectángulos y contrasté directamente la disyunción de las primeras sombras y la cobertura en dos pasos.

En los triángulos, las columnas usadas por tramos sucesivos no se superponen y dos tramos sucesivos comparten solo el corte de la diagonal que los separa. Las $s$ posiciones pares y $s+1$ impares de la corrida están disponibles por (5). No intervienen marcas exteriores en su primera sombra y los desplazamientos salientes no alcanzan una esquina inferior izquierda de un cuadrado completo. La comprobación de ambos triángulos en el programa de revisión da los pares de edad dos y coste $(14,13)$ y $(19,13)$ para los lados diez y doce. Así se verifica la diferencia de costes que distingue $i$ y $j$.

Para el criterio de colores uso que el complemento $C$ de un ideal contenido en el tablero está cerrado hacia arriba dentro de este. Por tanto, para una celda de $C$, una sucesora que falta en $C$ falta ya en el tablero. Para cada color, la cantidad de marcas es el número de celdas del color más el número de sucesoras ausentes de ese color, contadas desde las celdas de $C$. Las dos sucesoras tienen colores distintos entre sí y distintos del de la celda. Se evalúan los tres costes a la vez.

Mi revisión reconstruye cada vector pendiente mediante conteo de celdas del tablero por diagonal y las dos caídas prescritas. Para verificar un certificado de la tabla, se guarda por cada pareja $(i,j)$ la mayor altura de una caja de divisores que contiene esa columna. Si su mayor exponente vertical es $z$, contribuye una unidad en los grados $i+j$ hasta $i+j+z$, inclusive. Una suma de intervalos da todos los coeficientes. El control también verifica que los maximales sean distintos, no negativos y del grado final.

| Unitarios | Particiones | Tuplas no resueltas por los criterios geométricos |
|---:|---:|---:|
| 5 | 38 362 035 | 316 |
| 6 | 44 984 157 | 16 |
| 7 | 52 683 518 | 70 |
| 8 | 61 628 304 | 3 |

En total las 197 658 014 particiones dejan 405 tuplas. Se obtienen exactamente los 363 vectores distintos de la tabla y coinciden sus 6347 coeficientes a partir de 11 385 maximales. La inclusión del rectángulo de ocho por veinte cubre once vectores que quedaban pendientes en una versión del recorrido sin ese rectángulo.

## 4. Segunda lectura y contraste con los controles del artículo

Releí el texto terminado y contrasté ambos programas. El ideal de protección del §3.4 con una zona tiene alturas $(4,4,3,2)$ y con dos zonas tiene $(4,4,4,4,4,3,2)$, en cuadrados. Es exactamente el de NU. Para $p>0$, el número $m=D-3p$ no excede $q$ y es al menos $q-2$. NU garantiza $q\ge15$ con una zona y $q\ge36$ con dos. Las reservas son 13 y 25 cuadrados respectivamente. Los cuatro órdenes eligen un mínimo disponible, pues al sumar una celda en una columna se exige que su altura previa sea estrictamente menor que la altura de la columna precedente, salvo en el borde izquierdo. La cobertura exterior es compatible con la protección ya descrita. En particular el aumento de marcas hasta el valor exacto es posible por $g+8p\ge0$.

Verifiqué la cota rápida del §4, que no utilicé en mi recorrido. Cada entrada aporta una copia básica como máximo y las demás copias consumen presupuesto $C-R$. Una entrada de tamaño seis o siete emplea al menos doce unidades y, por la restricción sobre sumas de dos entradas, no pueden darse dos de ese tamaño. Si aparece una, dos copias adicionales tienen el mismo tamaño y a lo sumo $a-3$ provienen de otras entradas distintas. Poner la copia de factor dos en el máximo y completar con los mayores restantes, admitiendo ceros, acota la suma aun si la asignación real de ese máximo no fuera admisible. La omisión de un tres solo puede reducir la puntuación. La poda cuando $A+4g_0\ge2L-7$ se deduce de $8(D-q)\le7$ y de la integridad de $D$.

Tras el recorrido independiente leí el programa del artículo y lo ejecuté, obteniendo el registro publicado en la carpeta sin diferencias. Su cálculo de la parte inicial de $h$ resta en cada grado la contribución de los triángulos eliminados en ese grado o en grados inferiores. Es la misma cuenta que la acumulación por diagonales del tablero. La tabla se verifica allí por división sucesiva de monomios y aquí por alturas de columnas. Las dos lecturas y la comparación no dejaron objeciones pendientes al tramo finito.
