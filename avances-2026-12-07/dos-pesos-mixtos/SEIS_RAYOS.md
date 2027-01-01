# Seis sistemas con los mismos rayos sin un orden común para el giro

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** No hay prueba general.

## 1. Obstrucción

En el giro de [Giro en nueve puntos, §2](GIRO_NUEVE.md) usamos espesores $x$, prefijos $y$ y sufijos $z$. Una regla de orden de rayos recibe los puntos de $Q$, su orden de pesos y la partición en rayos por $f$. Se permite elegir todo el resto de la pila en función del sistema completo de ternas. Cada ventana y cada condición de proyección deben tener un testigo fijo que valga por dominancia en el orden de pesos.

**Proposición asistida por cómputo.** Ya con once puntos ninguna regla así determina un orden que sirva para todos los sistemas. Seis sistemas con los mismos cinco rayos por $f$ admiten giros individualmente, pero sus conjuntos de órdenes admisibles tienen intersección vacía. Añadiendo un séptimo sistema se excluye incluso elegir el orden relativo de los dos primeros rayos después de ver todas las ternas.

Se trata del giro sobre espesores y prefijos, con el orden de los rayos medido en el eje de los prefijos. Si se permite usar el eje de los sufijos en vez del de los prefijos se obtiene el mismo problema invirtiendo todas las palabras de $Q$. En efecto, de $A\preceq B\preceq A\cup\{p\}$ se deducen las mismas desigualdades para los prefijos complementarios en los respectivos soportes, cuya diferencia es precisamente $\{p\}$. El cambio de eje lleva el mismo orden de rayos en la coordenada ahora elegida. No se está permitiendo invertir la lista de rayos en función del sistema. Tampoco se afirma que falte una pila sin giro o un testigo numérico para pesos concretos.

## 2. Datos

Tomemos $Q=\{0,\ldots,9\}$ en orden de peso no decreciente por rótulo. El peso de $f$ es libre. En todos los casos las únicas ternas por $f$ se obtienen al agregar $f$ a cada una de las parejas

$$09,\ 18,\ 27,\ 36,\ 45.$$

Las restantes ternas, una línea por sistema, son

~~~
1   467 379 025 126 489 034 017 578 068 569 135 238
2   568 167 014 028 469 139 347 235 789 057
3   468 379 035 026 234 149 578 569 047 289 125 167
4   126 567 789 068 259 358 037 015 139 234 147 469
5   129 359 038 567 137 789 468 025 047 016 234
6   124 579 169 046 489 358 028 137 256 678 239 015
7   159 034 789 126 025 137 567 469 068 248 239 358
~~~

En ningún sistema se repite un par, contando también las ternas que contienen a $f$.

## 3. Cálculo por niveles

Para dos conjuntos $A,B\subseteq Q$, $A\preceq B$ significa que en cada cola de los rótulos $A$ tiene a lo sumo tantas letras como $B$. Equivale a que la lista de $A$ en orden descendente quepa en la de $B$, con cada término menor o igual al correspondiente. En efecto, cada término de la primera lista que excediera el de la segunda produciría una cola con exceso, y una cola con exceso produce una de tales posiciones, contando también la falta de un término en la segunda.

El estado $(M,L)$ lleva el conjunto de centros de $Q$ pendientes de borrar y la lista de cortes propios de la fila posterior en orden de inserción. A cada estado se adjunta el conjunto de órdenes de rayos que admiten las filas ya elegidas. En el estado inicial $(Q,*)$ se admiten las $5!=120$ permutaciones.

Para cada $p\in M$ ponemos $T=M\setminus\{p\}$. Sus bloques son las parejas de $T$ que completan una terna con $p$ y las sueltas restantes. Recorremos todas las permutaciones de los bloques con lista $K$ de cortes propios. Si $L\ne *$, cada $A$ de $K$ debe tener en $L$ un testigo $B$ con

$$A\preceq B\preceq A\cup\{p\}.$$

Es válido abandonar la permutación apenas falte un testigo para un corte ya fijado. Si $K$ tiene último corte propio $P$, solo pasan los órdenes de rayos que contienen un prefijo $S$ con

$$P\preceq S\preceq T.$$

Esta es exactamente la ventana del giro por dominancia. Si $K$ está vacío no hay proyección que comprobar. Los órdenes que pasan ambas condiciones se **unen** a los ya reunidos en $(T,K)$. La inducción por tamaño de $M$ es exacta porque todos los pasos anteriores ven solo $T,K$ y el orden que se está comprobando. Una vez que quedan dos puntos sus filas no tienen cortes propios. Por tanto la unión de los órdenes en ese nivel es el conjunto completo de soluciones para el sistema.

[Verificador en Python](control_seis_rayos.py) y [registro](control_seis_rayos.log). Basta ejecutar `python3 control_seis_rayos.py` con Python 3.10 o posterior. El verificador comprueba los pares y trabaja por niveles conservando los conjuntos de órdenes en máscaras de 120 bits. El bit cero corresponde a la lista de rayos de §2, y los demás siguen el orden lexicográfico.

| Sistema | Órdenes excluidos | Excluidos por primera vez |
|---:|---:|---:|
| 1 | 48 | 48 |
| 2 | 45 | 28 |
| 3 | 67 | 18 |
| 4 | 54 | 17 |
| 5 | 57 | 6 |
| 6 | 50 | 3 |

Los seis sumandos de la derecha dan 120. Ninguna fila excluye por sí sola todos los órdenes. El registro identifica un sistema que excluye cada orden.

## 4. Libertad en los dos primeros rayos y extensión

Las permutaciones forman 60 pares si se permite permutar sus dos primeras posiciones. Un sistema excluye un par si excluye ambas permutaciones. Los primeros seis sistemas eliminan sucesivamente $22,12,8,8,5,4$ pares nuevos. El único par restante tiene los rayos $09,27$ en sus primeras dos posiciones y termina en $45,36,18$. El séptimo sistema excluye 71 órdenes, incluidos los dos de este par.

La obstrucción persiste en todo tamaño mayor. En cada uno de los sistemas agregamos los mismos puntos inicialmente más livianos, por ejemplo sin ternas. Un orden común en los sistemas ampliados daría, al borrar esos puntos, un orden común en los sistemas iniciales por [El orden por máximos, §4](MAXIMO_RAYOS.md). El lema de restricción se aplica a un orden cualquiera, sin exigir que sea el de máximos. Si se permite decidir solo el orden relativo de los dos primeros rayos, al borrar los puntos agregados queda como máximo esa misma libertad. La tesis sigue siendo exclusivamente sobre reglas que desconocen las ternas interiores al fijar el orden.


[Revisión independiente](REVISION_SEIS_RAYOS.md) en sentido de inserción.
