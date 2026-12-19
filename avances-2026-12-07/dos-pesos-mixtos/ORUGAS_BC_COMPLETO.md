# Eliminación de la excepción de enlace para la clase pesada impar mayor

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

**Teorema.** En [Orugas con la clase pesada impar mayor](ORUGAS_BC.md) se admite cualquier número de componentes excepcionales. Se mantienen las demás hipótesis.

Usamos el recorrido y la entrada de esa nota, con todas las componentes de raíz saturada primero, en cualquier orden entre ellas. La única comparación pendiente es salir de una componente excepcional hacia otra raíz saturada, de palabra $E=X^{2n}B$. Recordemos que $c=2n<b$ y que las parejas excedentes $L$ se han separado en una cola fija exterior.

Según §3 de la referencia basta tratar un último progenitor de patrón $f$ con todas sus hojas de marca $C$ e índices impares $j\le2n-3$. Para una de esas hojas ponemos $W=X^j$, $h=n-1-\lfloor j/2\rfloor\ge1$ y $T=(SL)^h$. La palabra usual es $CWTL$, con reserva inicial. Fuera de la reserva las cantidades no mixtas de los dos colores son pares.

**Si en alguna de las hojas sobra una pareja pura**, es decir, las ternas con dos letras inferiores dejan dos sueltas adicionales del mismo color, ponemos esa hoja al final de sus hermanas. Las demás siguen la regla previa, en orden de índice no decreciente. En la hoja elegida usamos la tabla interior de patrón $f$ de [Caminos, §3](CAMINOS_BC.md), con entrada $C$.

- Con dos $B$ adicionales libres usamos la palabra $CWBTB$ de tipo $CB$.
- Con dos $C$ adicionales libres usamos la palabra $CCL(SL)^{h-1}CWL$ de tipo $CC$.

Se reserva la primera $C$ y no hay arista saliente. La supuesta segunda marca de la tabla solo sirve para dejar dos sueltas adicionales del mismo color. Las capacidades bastan incluso si la pareja sobrante podía abrirse en la cola. Al utilizarla en la parte activa, se deja una cerrada más en la cola si es necesario. Se dispone de suficientes letras activas por $j\le 2n-3$. La palabra de patrón $f$ recibe con $-$ si la hoja es única o con $+$ si sigue a otra hermana. Después llega con $+$ a $E$, de patrón $g$.

**Si no sobra ninguna pareja pura**, usamos sin cambios el orden de las hojas y la palabra $CWTL$ de la última. En la comparación a $E$ se abre en el origen el pago de la arista entrante, pero se conservan cerradas las puras, pues todas ellas son reales. El peso del centro que pasa es al menos $\beta$. Verificaremos las ventanas por masa.

Sea $A=\beta+\gamma$. Los cortes de $E$ tienen masas $iA$ para $0\le i\le2n$ y la masa total $2nA+\beta$. Los cortes de $CWTL$ son el inicio, el final y los siguientes.

- En $CW$ y al terminar cada copia de $SL$ tienen masa $iA+\gamma$ para $0\le i\le j$ o $i=j+2l$ con $1\le l\le h$. Se pueden usar $iA$ y $(i+1)A$ con avances $-\gamma$ y $\beta$. En efecto $j+2h=2n-1$.
- Tras la $S$ de una copia de $SL$ la masa es $iA+3\gamma$ con $i=j+2l$, $0\le l<h$. El corte $(i+1)A$ produce avance $\beta-2\gamma$.

Así se admite $-$ por masas si $\beta\le2\gamma$, pues $-\beta\le\beta-2\gamma\le0$. Se admite $+$ si $\beta\ge2\gamma$. En el primer caso se inserta el último centro a la izquierda y en el segundo a la derecha. No hay cierre de arista en la raíz nueva. Los extremos y la cola se conservan como en la referencia.

Esto completa el único enlace pendiente. El descenso, la serie y la pureza no cambian. $\square$

[Revisión independiente, ronda 3](REVISION_ORUGAS_BC.md).
