# Revisión independiente del enlace BC completo

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** No hay prueba general.

**Dictamen favorable.** Revisé a mano [BC completo](BC_COMPLETO.md) para la rama $s=b$, $J\le b-2$ de [Árboles con máximo libre](ARBOLES_MAXIMO_LIBRE.md). La unión de ambas notas admite la opción de máximo único con enlace $BC$ sin las condiciones adicionales sobre $s,J,b,F$ de la primera prueba.

## Primera ronda. El cambio de eje

El requisito utilizado para recibir la primera losa de $B$ y la pieza dilatada de $C$ es la presencia de un tramo inicial de al menos $c-1$ letras $C$ en $R_1$, con bloques de una o dos letras. El corte tras ese tramo sigue disponible en $C^{c-1}BC$. Da el rectángulo de lados $\beta+\gamma,(c-1)\gamma$ en $x,y$. Para un maximal de la base trasladada se necesita uno de los cortes en las posiciones $j+1,j+2$ del tramo inicial, que están entre $1$ y $c-1$ por $i+j\le c-3$. No pueden faltar ambos cortes. Esto incluye el caso en que el extremo del tramo es el segundo de los dos. La cara por el eje $z$ de la pieza anterior se mantiene, y las inserciones por $z$ desde la segunda $B$ anteponen exactamente los espesores correspondientes.

## Segunda ronda. Palabras, descenso y extremos

Se tiene $c\ge b\ge2$ y $p=b-k\ge2$. Ambas fórmulas de $W_p$ usan $p-1$ letras $B$ y $p$ letras $C$. El tramo $CCBB$ da los avances $\beta,\beta-\gamma,\beta$ hacia dos bloques $X$ y conserva su masa total. En $p$ par el primer $CB$ tiene avance $\beta$ en su primer corte y cero en su extremo. En ambas paridades la última $C$ produce el aumento total de $\beta$. Las eventuales parejas de $C$ de la potencia inicial de $P$ sirven a los cortes que las dividan con aumento $\gamma$.

Al descender las filas, siempre que se retira una $B$ exterior hay una disponible. Si baja la mixta se está en $j=b-J\ge2$ y se preserva la última $B$ exterior. Se conserva la fila final pretendida incluso con $p=2$, donde $W_2=CBC$, y con $J=b-2$, donde la caída de la mixta se produce justo antes de $R_1$. Abrir la $X$ al suprimir su $B$ no crea una separación de otras mixtas. Las ventanas de cortes se conservan en el orden inverso al descenso al insertar una sola $B$ y cerrar las parejas disjuntas de la fila de destino.

## Tercera ronda. Capacidades

Al quitar la primera $B$ exterior se conserva la agrupación de las $B$ contadas desde la derecha, de dos en dos y con una posible individual a la izquierda. Las rachas de $C$ exteriores a la mixta y anteriores a la última $C$ son pares salvo posiblemente la primera. Al eliminar las primeras $B$ solo se unen a esa racha grupos pares y cuando cae la mixta se agrega otra $C$ al inicio. De aquí resultan simultáneamente las ofertas de $BB$ y $CC$ del texto. El pago de $F$ usa las mismas capacidades que en Dos primeras.

Si $c$ es impar, el coste de la reserva en $CC$ respecto de $b\lfloor c/2\rfloor$ es exactamente una pérdida por cada fila con mixta. Hay $J$ filas así y $2J+2Y+b\le bc$ alcanza para cubrirlas. Si $c$ es par, incluso quitando también la última $C$ en $R_0$, se ofrecen $b(c-2)/2$ plazas. Cada $B$ ya usa una letra de $C$ en una terna con $f$, por lo que solo puede formar hasta $(c-2)/2$ parejas disjuntas de ese color en sus otras ternas. Esto incluye $c=b=2$, donde no se necesita ninguna pareja $CC$ en los centros de $B$. No queda una pérdida de capacidad sin compensar.
