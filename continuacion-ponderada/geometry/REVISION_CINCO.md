# Control independiente para rectas exteriores de hasta cinco puntos

Usamos las tres fases indicadas en [la demostración principal](../raiz/EXTERIORES_CINCO.md).
Aquí probamos directamente que alcanzan todas las capacidades necesarias.
Esta comprobación emplea exclusivamente aritmética entera.
Los casos restantes anteriores se reducen a cuatro puntos por recta exterior.

## Una fase para todo $W\ge81$

Sean $B$ los pares entre grupos, y $s$ su cantidad.
Sea $g$ el tamaño de un grupo.
Una quíntuple exterior garantiza $s\ge5$ y $g\le W-4$.
La palabra es $012010123$.
La fórmula periódica de la prueba principal da
$$81(C_j-h_jB/9)=D_j(W)-\sum_g D_j(g).$$
La suma cuenta cada grupo con su multiplicidad.
Para $j=1$, los residuos pertenecen a $[-72,0]$.
Por integridad, $C_1\ge\lfloor B/3\rfloor$.
Para $j=2$, los residuos pertenecen a $[-27,27]$.
Entonces $C_2\ge 2B/9-(s+1)/3$.
La cota geométrica $B\ge s(W-1)/2$ implica $B\ge 15(s+1)$.
Así $C_2\ge B/5$.

Para $j=3$ tenemos $D_3(g)=9r(9-r)/2$, donde $r=g\pmod9$, $0\le r<9$.
Afirmamos $g(W-g)\ge10r(9-r)$.
Si $g\le9$, basta $W-g\ge10(9-g)$, válida para $W\ge81$.
Si $10\le g\le W-4$, la concavidad reduce ambos extremos.
Allí $g(W-g)\ge\min(10(W-10),4(W-4))\ge308$.
Además $10r(9-r)\le200$.
Sumando obtenemos $B=\sum_g g(W-g)/2\ge(10/9)\sum_g D_3(g)$.
Como $D_3(W)\ge0$, resulta $C_3\ge B/10$.
Las capacidades alcanzan entonces $F_1,F_2,F_3$.

## Tres fases entre cinco y ochenta puntos

Escribamos $t,q,v$ para las cantidades de triples, cuádruples y quíntuples exteriores.
Fijemos $W$, la partición de grupos y $v\ge1$.
Pongamos $H=\binom{W-5}2$.
El conteo de pares da $3t+6q+10v\le B$.
El mínimo de $s$ rectas exteriores da $2t+5q+9v\le B-s$.
Fijando una quíntuple obtenemos también $t+3q+6(v-1)\le H$.
Estas desigualdades valen para toda incidencia considerada.

Para $q$ fijo, las tres cotas determinan $t_{\max}$.
Basta comprobar la demanda con ese máximo.
La profundidad uno requiere $t_{\max}+2q+3v$, función no creciente de $q$.
Esto resulta sumando $2q$ a cada cota, incluso sus partes enteras.
Las otras profundidades requieren $q+2v$ y $v$.
Retengamos inicialmente sólo las fases con $C_3\ge v$.
Una fase sale de juego cuando $q=C_2+1-2v$.
Dentro de cada intervalo sin salida, alcanza verificar su primer entero.
Por eso basta $q=0$ y esos umbrales, siempre que cumplan las restricciones.

El programa cinco_corto.cpp enumera particiones crecientes de $W$.
Para acelerar, descarta algunas ramas completas mediante otra programación dinámica.
Pongamos $d_1=3,d_2=5,d_3=10$.
Cada nuevo grupo $g$ cambia $d_j C_j-B$ en $\binom g2-d_jT_j(g)$.
Para completar peso $n$ con partes desde $l$, calculamos la aportación mínima.
La recurrencia compara omitir $l$ con incorporarlo y reducir $n$ en $l$.
Las partes máximas valen $W-4$.
Si una fase garantiza $d_j C_j-B\ge1-d_j$ para cada $j$, cubre toda esa rama.
En efecto, estas tres cotas equivalen a $C_j\ge\lfloor B/d_j\rfloor$.
El programa procesa las demás particiones con la frontera anterior.

**Registro.** cinco_corto.log incluye 92.983 ramas cerradas por programación dinámica.
Quedan 4.817 particiones examinadas individualmente.
De ellas, 2.010 necesitan las cotas conjuntas.
Se verificaron 49.702 puntos de las fronteras.
Todas las demandas admitieron alguna fase.
