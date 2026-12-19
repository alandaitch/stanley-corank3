# Doce filas superiores con un pago por fila

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

**Mejora con cálculo finito.** En el segundo caso de [Un pago por fila](UN_PAGO_POR_FILA.md) se puede reemplazar $a\ge22$ por $a\ge12$. Se mantienen todas las demás hipótesis, en particular $P_B+P_C\le a-1$. Usamos la misma notación.

Los casos de cero y un pago se trataron en [Cinco tipos sin cota](CINCO_TIPOS_SIN_COTA.md) y [Una AAt](UNA_AAT.md). Quedan $2\le M=P_B+P_C\le a-1$ y $12\le a\le21$. Modificamos la elección de la lista de cantidades mixtas y optimizamos la distribución de las etiquetas. Se mantienen las transiciones y el recuento de la oferta de Un pago por fila.

## 1. A lo sumo tres niveles

Ponemos $m=\min(b,c)$, $n=m-x$, y $N=am-\#ABC$. Los niveles son los valores de $n$, en orden creciente. Cada $n_T=m_T-x$ difiere de $n$ en una constante no negativa. Hay que conservar $\sum n=N$, $0\le n\le m$ y las dos holguras $L_T\ge0$. Esto basta para tener (1) de Un pago por fila, por la cuenta de incidencias reales.

**Paridades distintas de $b,c$.** Se usa la transferencia de dos unidades de Un pago por fila, §3. Si queda un hueco de dos, con al menos dos filas en el nivel inicial y con pagos de ambos colores, se sustituye una copia de cada extremo por dos copias del nivel intermedio. Las otras correcciones de aquel apartado solo eran para paridades iguales. Quedan a lo sumo tres niveles consecutivos, admitiendo que el del medio esté vacío.

**Paridades iguales.** Elegimos primero
$$
 p=2\lfloor N/(2a)\rfloor,\qquad R=N-ap.
$$
Si $p+2\le m$, escribimos $R=2k+\epsilon$, con $\epsilon=0,1$. Tomamos $k$ filas de nivel $p+2$, $\epsilon$ de nivel $p+1$ y las $a-k-\epsilon$ restantes de nivel $p$. Todas las cantidades son no negativas porque $0\le R<2a$. Si $p+2>m$, entonces $R\le a$ y tomamos $R$ filas de nivel $p+1$ y las demás de nivel $p$. Cuando $p=m$ vale $R=0$.

Esto maximiza simultáneamente las capacidades puras de ambos colores antes de los pagos. En la primera rama queda a lo sumo un residuo impar y el número de impares tiene paridad fija. En la segunda, si $m=p+1$, cada residuo par es a lo sumo $p$ y cada impar a lo sumo $p+1$, de manera que se necesitan al menos $R$ impares. Si $m=p$ todos los residuos $n$ son $p$. Como $n_T-n$ es par, este mismo argumento sirve para los dos colores. Luego los $L_T$ son no negativos.

Hacemos estas operaciones en orden.

1. Si $b=c$ y el mínimo es cero, procuramos al menos $M$ filas positivas. Si faltan $h>0$, sustituimos $h$ veces dos niveles $0,2$ por $1,1$. Es el segundo ajuste de Un pago por fila, §3. Alcanza el número de doses, queda al menos un cero y se conservan $L_T\ge0$.
2. Si hay exactamente dos niveles ocupados separados por dos unidades, sin nivel intermedio, con al menos dos filas en el primero y se exigen ambos colores, reemplazamos un par de extremos por dos copias del nivel medio. Antes todos los residuos eran pares y $L_T\ge P_T\ge1$.
3. Si los extremos son pares, el primer nivel tiene más de una fila, el central tiene exactamente dos, el último al menos una y $P_B,P_C\ge2$, reemplazamos una copia de cada extremo por otras dos copias del central. Antes $o_T=2$ implicaba $L_T\ge P_T-1\ge1$. Se puede perder una unidad de capacidad pura para cada color.

En los últimos dos ajustes se retiene la primera fila de nivel par. El número de filas positivas no baja en ningún paso. Por consiguiente los únicos casos con mínimo impar en la rama de paridades iguales son el de un solo nivel o el de una única fila de nivel mínimo. En el primer caso $D_B+D_C\le M\le a-1$. En el segundo hay una única fila impar, por lo que los dos $D_T$ valen cero. No hace falta el tercer ajuste de Un pago por fila, §3.

Así se aplica el reparto de §4 de aquella nota en todos los casos. Hay una distribución de pagos, con la primera fila libre. En un hueco de dos con más de una fila en el primer nivel, todos los pagos son de un solo color y se pueden colocar en un sufijo. En los demás huecos de dos se sale de la primera fila sin pago.

## 2. Estados finitos y cálculo

Guardamos tres longitudes $n_0,n_1,n_2$ de suma $a$ para los niveles a partir del mínimo, con $n_0\ge1$. Se admite longitud cero. Para cada color guardamos la paridad del residuo en el primer nivel y si se le prohíben los pagos allí por ser ese residuo cero. La prohibición solo es posible con residuo par. En cada nivel siguiente la paridad se invierte y el residuo es positivo.

Para cada estado enumeramos los calendarios de forma $0^z C^c B^b$ en cada nivel. Se exige que el primer símbolo sea cero y se respetan las prohibiciones. En un hueco de dos con $n_0>1$ imponemos que si se pagó algo antes del salto no haya ceros después. Se omiten luego los datos con ambos pagos positivos en ese caso. Los otros descartes por forma son los del §1. Con las dos paridades iniciales impares se admite $n_0=1$ incluso con $n_2>0$, lo que incluye estados adicionales.

Para cada calendario se calculan $P_C,P_B$, las cantidades de pagos sobre residuos impares $r_C,r_B$ y la suma de los $f_i$ de Un pago por fila, §6. Se guarda el máximo de esa suma para cada cuádrupla de cantidades. Al guardar $r_T$ se lo trunca en $\lfloor o_T/2\rfloor$, pues nunca se exigirá más. Una pasada decreciente por ambas coordenadas convierte el máximo para cantidades exactas truncadas en el máximo para requisitos mínimos $D_C,D_B$. En efecto, el máximo correspondiente a $(x,y)$ se toma también con los de $(x+1,y)$ y $(x,y+1)$ cuando existen.

Se omiten los estados sin calendario. El §1 garantiza que los datos reales dan al menos un calendario. Para cada estado restante se comprueba que su oferta máxima alcanza
$$
 \min\left\{\left\lfloor\frac{\binom a2-M}{3}\right\rfloor,
          \left\lfloor\frac{a\lfloor(a-1)/2\rfloor}{3}\right\rfloor\right\}.
$$
La primera cota sobre $F$ cuenta pares. La segunda cuenta las ternas internas por sus tres puntos. En cada punto hay a lo sumo $\lfloor(a-1)/2\rfloor$ de ellas.

El [control](control_doce_calendarios.cc), con su [registro](control_doce_calendarios.log), recorre calendarios de símbolos, sin enumerar matroides. Los siguientes números cuentan estados con oferta comprobada, incluidos estados que podrían no venir de una geometría.

| $a$ | Estados |
|---|---:|
| 12 | 254936 |
| 13 | 391224 |
| 14 | 585295 |
| 15 | 850741 |
| 16 | 1212898 |
| 17 | 1690500 |
| 18 | 2320672 |
| 19 | 3128068 |
| 20 | 4165130 |
| 21 | 5463088 |

No hubo fallos. Se puede reproducir en un núcleo mediante

~~~sh
c++ -O2 -std=c++17 control_doce_calendarios.cc -o doce
./doce
~~~

Como cada calendario usado conserva el orden de los niveles y las etiquetas requeridas en las transiciones de Un pago por fila, la pila construida allí tiene la oferta interna necesaria. Esto prueba la mejora, sujeta al cálculo finito. El control no decide los casos de cuatro a once filas para $M\ge2$ y $F>0$.

La [revisión independiente](REVISION_UN_PAGO.md) verificó las reglas de las dos notas y repitió los cálculos con un [programa propio](revision_un_pago.cc). [Registro](revision_un_pago.log).
