# Revisión independiente del tablero asintótico de dos centros

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable** para [DOS_RALO, §§1 a 4](DOS_RALO.md). Revisé la reducción, la primera ronda y el coste de la continuación. La restitución de las demandas mediante unidades de §§5 a 8 queda fuera de este dictamen.

## 1. Reducción e incidencias

Las rectas por un centro distinto del otro se cuentan por grupos de los $n$ puntos ordinarios. Al añadir la recta común se descartan a lo sumo $2n+1$ rectas. Si los ordinarios fueran colineales habría a lo sumo una restante. Por [PAREJAS_TARDIAS](PAREJAS_TARDIAS.md), una subsucesión de fallos con $x=\sqrt e\to\infty$ obliga a $H>x/100$.

Quitada la posible intersección de las dos mayores rectas de $Q$, sus pares cruzados dan secantes distintas. Si el centro está en alguna de las dos, ninguna de esas secantes pasa por él. En el otro caso cada punto de la menor pierde a lo sumo un par hacia la mayor por ese centro. Esto prueba la cota inferior sobre $e$. Como $K\ge M_*$, resulta $e\ge M_*^2-4M_*+1$. Los máximos de las tres familias no superan $M_*$. En la unión de las tres rectas y $L_0$ se pierden a lo sumo seis puntos, lo que da $k\ge h+j+J-2$ para $J>0$. Con solo las dos familias de paredes se pierden a lo sumo tres y queda $k\ge h+j-1$. Un grupo unitario respeta esas cotas.

## 2. Prefijo y primera ronda

Para las $f$ ordinarias de tamaño al menos $\epsilon x$, sea $v_y$ la cantidad de ellas por $y$. La suma de $v_y(v_y-1)$ no supera $f(f-1)$. Con $I=\sum v_y$ se tiene $I^2\le n(I+f^2)$. Si $I>0$, al usar $f\le I/(\epsilon x)$ queda
$$
 I\left(1-\frac n{\epsilon^2 x^2}\right)\le n .
$$
Por tanto $I\le2n$ para índices grandes y $f=o(x)$. Para $i\ge\epsilon x$ vale $\beta_i\le f$. Cada recta que interviene en $D_i$ contiene al menos $|M|-1$ puntos fuera de $L_0$. Las repeticiones en esa cuenta son a lo sumo $\binom{\beta_i}2$. Esto justifica (1), que para $\beta_i>0$ da $D_i-k<0$ en el intervalo indicado. Los niveles nulos tampoco pagan $k$. Así $t=o(x)$.

En las dos familias de paredes las demandas positivas son estrictamente decrecientes dentro de cada lista. Para longitudes a partir de $u$, si alguna familia contiene $1,\ldots,u-1$, el máximo conjunto es $h+j-u+1\le k-u+2$. En otro caso cada lista tiene separación al menos dos desde $u$, como en [DOS_BORDES, §4](DOS_BORDES.md). En ambos casos alcanzan dos copias de $k$.

Si $K=J+2$, después de las paredes quedan al menos $J$ copias de $k$ y la cadena ordinaria pide $J+1$ filas. Como $J\ge x/100-2$ y $t=o(x)$, sale el nivel $J$ con pedido $D_J=\beta_J=o(x)$. Los $J-3$ o más largos menores que $k$ aún disponibles son enteros positivos distintos. El mayor alcanza ese pedido. Las demás $J$ filas se pueden tomar máximas. Esto permite la regla de la menor suficiente por intercambio. Si $K\ge J+3$ alcanzan las copias máximas solas. El prefijo positivo ocupa $t+1$ de ellas. Con prefijo vacío se duplica el primer pedido cuando hay demanda. La cadena tiene etiquetas estrictamente decrecientes después de su tramo de $k$.

## 3. Coste y vida

Al permutar dos pedidos se conserva el conjunto de filas elegidas, pues si ambos quieren la misma, el otro usa la siguiente disponible. La truncación de la asignación infinita es factible por la cuenta anterior y solo reduce el coste. Una asignación suficiente en los enteros respeta la primera lista y desplaza cada pedido de la segunda a lo sumo $h$ posiciones. Para la tercera lista se elige el entero libre de índice igual al pedido, con índice inicial uno. Si $D_1$ se duplica se usa también el entero libre de índice $D_1+1$. Al ser el mayor pedido de la lista no hay colisión. El coste de ésta es a lo sumo $(J+1)(h+j)+1$. Como $h+j=O(x)$ esto da (2).

El área libre menos la demanda ponderada, después de las paredes y la primera ronda, es $e'-C+2\delta_1+\delta_2$. La identidad usa que los pedidos originales de cada pared suman exactamente los pares de sus grupos. Ninguna rebaja altera los pedidos ni el prefijo si sigue pagándose $k$ en sus niveles. Para un nivel aún positivo, el primer pago fue $k$ y no redujo la diferencia con el anterior. En el Lema 8 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md) esto basta en lugar de la primera oferta de T. Los testigos de (N3) y el descenso estricto de las demandas iniciales aseguran la vida. Con rebajas nulas sirven los $\beta_i$ por (1).

Al continuar hay $g=O(x)$ longitudes menores que $k$ ya retiradas. Con hasta $t=o(x)$ niveles, los cargos por huecos y reservas posteriores cuestan a lo sumo $tg+\binom t2=o(e)$. Los saltos de la primera oferta cuestan a lo sumo $\sqrt{D_1}=O(x^{3/2})$ por suma de impares. En un fallo cada longitud inferior a una fila sobreviviente está libre, retirada al inicio o reservada después. Al sumar filas libres y reservas posteriores se cuentan a lo sumo $t$ filas. Por tanto el máximo libre es a lo sumo $g+t$, incluso si subsiste el largo $k$. El área libre está acotada por $t(g+t)=o(e)$. La identidad de margen excluye el fallo bajo (3). No se ha supuesto $k=O(x)$ ni una cota previa sobre el mayor rayo.
