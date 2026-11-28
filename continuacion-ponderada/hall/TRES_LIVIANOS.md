# Tres clases livianas colineales y rectas de hasta cuatro puntos

Sean $h$ puntos de peso $A$, y tres puntos colineales de peso $b\le A$.
Toda recta de la simplificación tiene hasta cuatro puntos.
**Teorema.** El dual ponderado tiene un certificado puro.

Si los pesados tienen rango inferior a tres, aplicamos MARCO_SIN_INTERIOR.md.
Para núcleo pesado de rango tres usamos el orden habitual del uniforme, colocando primero los pesados.
Sea $X$ el número de rectas con tres pesados y un liviano.
Sea $T$ el número de rectas con dos pesados y un liviano.
Fuera de la recta principal, toda recta mixta tiene a lo sumo un liviano.
La recta principal puede contener un pesado. En ese caso reservamos la última fila pesada.
Ese punto no participa en las $X+T$ rectas, por unicidad de la recta entre dos puntos.
Así quedan $n=h$ o $n=h-1$ filas para estas rectas.
La incidencia en los tres centros y la unicidad de los pares pesados implican

$$3X+2T\le3n,\quad X\le3\lfloor n/3\rfloor,\quad 3X+T\le\binom n2,\quad T\le3\lfloor n/2\rfloor.$$

## El núcleo pesado

Si $X=0$, basta cualquier certificado para ese núcleo simple y su dilatación.
Si $X>0$, sea $c=\lceil X/3\rceil$, y $D=h-3$.
Exigimos que los únicos huecos superiores en la cara $z=0$ sean

$$F=\{(3i,D-3i,0):0\le i<c\}.$$

Se cumple $3c\le n$, por la segunda desigualdad anterior.
Escribamos $q_H,t_H$ para los cuádruples y triples de la restricción pesada.
Cada una de las $X$ rectas da un triple distinto. Entonces $t_H\ge X\ge c$.
Tenemos además $3t_H+6q_H\le\binom h2$.

Para construir el núcleo, tomamos $q_H$ centros inferiores con $z$ impar y $x$ par.
Usamos estas condiciones en grado $D-1$, permitiendo $x=0$ e $y=0$.
Borramos los centros y sus tres sucesores. Ellos permanecen fuera de la cara $z=0$.
Borramos $F$ y completamos con $t_H-c$ sitios superiores con $z$ impar.
La justificación de pureza por paridad es la de IMPARES_22.md.
Los sitios inferiores con $z=0$ tienen dos sucesores faciales consecutivos.
Al menos uno sobrevive porque los índices de $F$ difieren por tres.

Para $h=2g+1$, hay $g(g-1)/2$ centros posibles y $g(g-1)$ sitios superiores impares.
Alcanzan para $q_H$ y $2q_H+t_H$ cuando $g\ge4$.
Para $h=2g$, hay $(g-1)(g-2)/2$ centros y $(g-1)^2$ sitios superiores impares.
Ambos alcanzan cuando $g\ge8$, usando las mismas cotas de pares.

Los tamaños restantes son $3,4,5,6,7,8,10,12,14$.
`pared_exacta_tres.cert` contiene máscaras para todos sus casos necesarios con $c>0$.
Para cada $q_H,c$, la máscara realiza $T_*=\lfloor h(h-1)/6\rfloor-2q_H$ en lugar de $t_H$.
Contiene exactamente $F$ en la cara, con $T_*+3q_H$ huecos superiores.
Hay exactamente $q_H$ sitios sin sucesor en grado $D-1$.
Ningún sitio de grado $D-2$ pierde todos sus sucesores.
El adelgazado de CUBO_HASTA_CUATRO.md conserva $F$ y los sucesores de aquellos $q_H$ sitios.
Por tanto funciona también para el $t_H$ requerido.
Las máscaras se enumeran en el orden lexicográfico de $(x,y,D-x-y)$.

En coordenadas de cortes, los huecos designados son $(i,h-2)$, con $i=0,3,\ldots,3c-3$.
Cada uno pierde exactamente altura $A$, pues su vecino siguiente en esa cara se conserva.
Para un intervalo elemental se toma su vecino vacío.
Los restantes cortes de la cara tienen altura cero.

## Tablero de tres columnas

Sus columnas son $j=h-1,h,h+1$. Usamos las alturas de IMPARES_22.md.
Primero supongamos $X>0$. Tomemos $c$ franjas de tres filas desde arriba.
Cada franja recibe tres cuádruples excepto, posiblemente, la última.
Ubicamos los cuádruples al principio de su franja, uno por columna.
Por cada cuádruple borramos arriba y en medio; inicialmente conservamos la guardia inferior.
Las alturas respectivas son $2A,A$.
En la primera columna, la primera altura sale por el hueco pesado a su izquierda.
Su vecino horizontal ya perdió exactamente $A$ y el desplazamiento pesa $A$.
La fila media conserva a su izquierda un ápice pesado o un intervalo vacío.
Por eso cuesta exactamente $A$, incluso si después borramos su guardia inferior inicial.
En las columnas posteriores la guardia inferior sigue presente.
El paso vertical produce $A$ en medio y $2A$ arriba.
Los pasos horizontales provienen de alturas anteriores iguales y añaden $b$.

En la última franja quedan $R=3c-X$ columnas libres.
Cada una ofrece un triple de altura $A$ en su fila superior, mediante un prefijo de borrados.
La fila media queda presente en ese sufijo.
Sobran $n-3c=2d+v$ filas, con $v\in\{0,1\}$.
Sus $d$ parejas admiten hasta tres triples por pareja, borrando un prefijo en la fila superior.
Además, la primera columna ofrece hasta una plaza en cada guardia, incluidas las franjas triples.
Si hay fila final impar, ofrece otra allí mismo.
Sólo se descarta una plaza cuando esa posición pertenece a la diagonal vacía.
Todas esas plazas adicionales cuestan $A$ porque conservan su vecino pesado izquierdo o elemental.
Cuando la guardia de una pareja se borra, su fila superior inicial también conserva dicho vecino.
Las alturas siguientes se obtienen por sus guardias retenidas.

La capacidad total es al menos $R+4d+c+v-1$.
La cota de pares mixtos para $T$ es $3d+\lfloor3(R+v)/2\rfloor$.
La capacidad la alcanza si $c+d-1\ge\lfloor(R+v)/2\rfloor$.
Esto se cumple para $c+d\ge2$ porque $R+v\le3$.
En caso contrario $c=1,d=0$ y $n=3$ o $4$.
Dos triples en hasta cuatro pesados compartirían un par pesado; luego $X=1$.
La cota $T\le\binom n2-3$ alcanza entonces, siendo $R=2$.
Tomamos primero prefijos de las plazas ordinarias; después, las guardias adicionales necesarias.

Si $X=0$, las $\lfloor n/2\rfloor$ parejas ofrecen tres plazas ordinarias cada una.
El vecino vertical realiza la altura $A$ en la primera columna, sin condición de pared.
La cota $T\le3\lfloor n/2\rfloor$ basta.

## Pérdidas y conclusión

La restricción a los tres livianos tiene rango dos y se borra su único ápice interno.
Si la recta principal contiene un pesado, falta incorporar su parte mixta.
Borramos los dos sitios de la fila pesada reservada, con alturas $b,2b$.
El primero es un intervalo elemental; el segundo tiene borrado el ápice liviano contiguo.
Estos cambios no interfieren con las filas que usaron pesados efectivos.
Para sus rectas, cada grupo $3H1L$ perdió $[A][b]([A]+[2A])$ en el tablero mixto.
Su parte monocromática ya se restó mediante el triple pesado correspondiente.
La recta $1H3L$, si existe, perdió análogamente $[A][b]([b]+[2b])$.
Las rectas $2H1L$ perdieron $[A]^2[b]$.
Estas identidades también salen borrando todos los cortes uniformes locales de cada recta.
La relajación por rectas da el vector completo. Los ápices conservados tienen grado común.

`tres_livianos.py` reconstruye los ideales por las alturas de cada intervalo de cortes.
Comparó 484 instancias y 31.892.160 monomios con sus polinomios geométricos.
