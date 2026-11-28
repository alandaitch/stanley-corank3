# Un centro de peso arbitrario con tercer rayo de tamaño hasta cuatro

**Teorema.** Sean iguales los pesos exteriores al centro $p$, cuyo peso es arbitrario.
Supongamos que hasta dos rayos por $p$ contienen más de cuatro puntos exteriores.
El vector $h$ del dual admite un certificado puro.
Las rectas que evitan $p$ tienen tamaños arbitrarios.

## Empaquetar triángulos con una holgura constante

Denotemos por $D_u$ los sitios no negativos $(x,y)$ con $x+y\le u$.

**Lema.** Sean $t_1,\ldots,t_m$ enteros positivos de suma $T$.
Existen traslaciones disjuntas de $D_{t_i+1}$ dentro de $D_{T+4}$.

**Demostración.** Dentro de $D_N$ coloquemos tres triángulos de grados $a,b,c$.
Sus orígenes serán $(0,0),(N-b,0),(0,N-c)$, respectivamente.
Son disjuntos si cada suma entre dos grados resulta estrictamente menor que $N$.
La misma regla sirve para dos triángulos, omitiendo el tercero.

Una rejilla con orígenes $(3i,3j)$, $i+j\le d$, empaqueta $\binom{d+2}2$ triángulos $D_2$.
Todos quedan dentro de $D_{3d+2}$.
Por ello diez entradas unitarias pueden sustituirse por una entrada de valor diez.
Dejemos hasta nueve entradas unitarias y hagamos estas sustituciones en las demás.

Tres entradas $a,b,c\ge2$ se reúnen en una entrada de valor $a+b+c$.
Aplicamos la regla de vértices con $N=a+b+c+1$ a sus triángulos respectivos.
La hipótesis $\min(a,b,c)\ge2$ asegura las tres desigualdades estrictas.
Repetimos hasta tener como máximo dos entradas mayores y $u\le9$ unitarias.

Los $u$ triángulos pequeños caben en $D_{u+4}$ por la rejilla anterior.
Si quedan dos entradas grandes, usamos tres vértices en el triángulo final.
En efecto, $a+b+u+4$ supera cualquier suma entre $a+1,b+1,u+4$.
Si únicamente quedan entradas pequeñas, ya terminamos.

Con una sola grande, dividimos los $u$ pequeños según esta tabla.
Los extremos vacíos pueden omitirse.

| $u$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| grupos | vacío | 1 | 1+1 | 3 | 3+1 | 3+2 | 6 | 6+1 | 6+2 | 6+3 |

Los grupos de uno, dos, tres y seis caben en grados $2,5,5,8$.
Cada grado utilizado es hasta $u+2$.
Cuando hay dos grupos, la suma de sus grados es menor que $u+6$.
Como la entrada grande $a$ vale al menos dos, sirven nuevamente los tres vértices.
Esto demuestra el lema. $\square$

## Aplicación a los rayos

Trabajamos con peso exterior uno.
El [resultado para tercer rayo hasta tres](TERCER_RAYO_TRES.md) permite suponer tercer rayo igual a cuatro.
Sean $r\ge B\ge4$ los dos mayores tamaños y $n\ge3$ la cantidad de rayos con tamaño al menos cuatro.
Todos los $n-2$ restantes de ese grupo tienen tamaño cuatro.
Denotemos por $s$ la cantidad total de rayos, y por $W$ su masa total.
Sea $H$ la mayor longitud exterior. Podemos suponer $H\ge8$ por el [caso hasta siete](../hall/SIETE_EXTERIORES.md).

Ordenemos primero $B$, luego los restantes decrecientemente, dejando $r$ para el final.
Primero intentamos los [triángulos consecutivos](../raiz/TRIANGULOS_CENTRO.md).
Si su condición falla, los rayos de tamaño tres cumplen el criterio lateral.
Esto es exactamente la consecuencia general del teorema precedente.
El primer rayo y el último siempre cumplen sus condiciones.
Por tanto una falla lateral requiere algún rayo intermedio de cuatro.
Denotemos por $v$ su comienzo y por $Q=\max(r,H)$ la máxima del núcleo simple.
En la [prueba lateral](../local/PARED_EN_NUCLEO_SIMPLE.md) necesariamente
$$R_2<v\le W-Q,\qquad v\le B+4n-11.$$
En efecto, delante aparecen $B$ y hasta $n-3$ rayos de cuatro.
Los propios rayos contribuyen $r+B+n-8$ a la demanda antes de retirar la principal.

Si $Q=H$, apartemos una exterior principal de longitud $H$.
Sea $T=\sum_{L\ne L_0}(|L|-3)^+$ entre las exteriores restantes.
La demanda vale $R_2=T+r+B+n-8$.
Luego $T\le3n-r-4$.
Con $U=W-H$ y $m=s-H\ge0$, tenemos
$$ U=\sum_j(g_j-1)+m\ge r+B+3n-8+m.$$
Por tanto $U-r\ge T+4$, pues $r+B\ge8$.
La escalera de contracción contiene $D_{W-r-1}$ por su máxima brecha $r$.
Situemos el triángulo $D_{H-2}$ en el origen.
Desde $(H-1,0)$ cabe otro triángulo de grado $U-r$.
Allí el lema empaqueta las restantes exteriores largas usando $t_L=|L|-3$.

Si $Q=r>H$, elegimos el rayo máximo como principal.
Ahora $T$ incluye todas las exteriores y $R_2=T+B+n-5$.
Luego $T\le3n-7$.
Además $W-r\ge B+4(n-2)$.
Así $W-r-1\ge T+4$, y todos los triángulos caben directamente.

**Eliminación en cualquier geometría.** Aun con rayos intermedios mayores que cuatro, sirve el argumento.
Ante un fallo de tamaño cuatro, pongamos $A=\sum_j(g_j-3)^+$.
Los rayos de al menos cuatro ocupan $3n+A$ posiciones.
El comienzo del rayo que falla vale hasta $3n+A-r-3$.
En la rama exterior, $R_2=T+A$, apartando previamente la máxima exterior.
En la rama del rayo, $R_2=T+A-(r-3)$.
Al cancelar $A$, reaparecen las dos cotas anteriores para $T$.
Todos los presupuestos espaciales sólo necesitan las cotas inferiores anteriores sobre los rayos.
Por consiguiente basta construir marcas cuando falla algún rayo de cuatro.
En la búsqueda restante sólo hace falta estudiar los fallos de tamaño cinco o mayor.

## Candidato suficiente para cada triple

Sean $e_2,e_3$ las cantidades de exteriores ordinarias y triples.
El [criterio de triángulos disjuntos](TRIANGULOS_DISJUNTOS.md) requiere $e_2+e_3\ge s-1$.
Escribamos $P=\sum_{i<j}g_i g_j$ para el área de la escalera.
Cada exterior de longitud $d$ consume $\binom d2$ parejas.
Para $4\le d\le H$, $H\ge8$, se cumple
$$ \binom d2\le (H+4)(d-3)/2.$$
En efecto, $d(d-1)/(d-3)=d+2+6/(d-3)$ es convexa.
Los valores en $4$ y $H$ son ambos hasta $H+4$.

Si $Q=H$, cada punto ajeno a la máxima forma al menos $H-1$ parejas con ella.
Omitimos solamente la posible pareja dentro del mismo rayo.
Por tanto
$$e_2+3e_3\ge (H-1)U-(H+4)T/2.$$
Restando $3(s-1)$, el resultado es al menos
$$ (H-1)(r+B+3n-11)-(H+4)(3n-r-4)/2+(H-4)m.$$
Como $r,B\ge4$, esto domina $(3H/2-9)n+H+19>0$.
Así $3(e_2+e_3)\ge3(s-1)$.

Si $Q=r>H$, vale $P\ge r(W-r)$ y $s-1\le W-r$.
Por ello basta $2(r-3)(W-r)\ge(H+4)T$.
Se tiene $W-r\ge4(n-1)$, $T\le3n-7$ y $8(r-3)\ge3(H+4)$, pues $r\ge8$.
Esto completa ambos casos.

Las distancias a las marcas realizan las contribuciones de todas las rectas exteriores.
La pared resultante sirve para cualquier peso central.
La misma [dilatación de paredes](../raiz/MARCAS.md) admite cualquier peso exterior común. $\square$

El [control](tercer_rayo_cuatro.py) empaquetó 2.000 familias arbitrarias.
También construyó 230 geometrías apuntadas genuinas.
Llegaron al nuevo argumento 48 geometrías, incluyendo ambas posiciones de la recta principal.
Verificó 1.211 triángulos y el histograma exacto de 86.745 casillas. [Registro](tercer_rayo_cuatro.log)

La [auditoría independiente](../hall/rev_triangular_cuatro.py) construyó 240 geometrías que llegan al nuevo argumento.
Incluyó 207 principales exteriores y 33 principales en un rayo.
Verificó 5.619 exteriores largas, 346.919 casillas y otros 350 empaquetados. [Registro](../hall/rev_triangular_cuatro.log)
