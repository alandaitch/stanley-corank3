# Revisión de Orugas con la clase liviana impar y más numerosa

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión independiente. No hay prueba general.

## Ronda 1. Hipótesis y cambios de raíz

Dictamen favorable para [Orugas CB](ORUGAS_CB.md). Revisé el argumento y las referencias matemáticas [Caminos CB](CAMINOS_CB.md), [Orugas impares](ORUGAS_IMPARES.md), [Estrellas](ESTRELLAS.md) y [Orugas con mínimo impar](ORUGAS_MINIMO_IMPAR.md), sin consultar programas ni registros ajenos.

Como en esas referencias, la marca común a los hijos indica un color y los puntos utilizados son distintos en las aristas incidentes a cada vértice. Un saturado solo puede ser incidente a aristas de marca $C$. Si necesita dos letras de ese color, la cantidad de $C$ fuera de las mixtas es impar y al menos dos. Por tanto es al menos tres, y en la cola existe una pareja para abrir. Lo mismo se aplica si una raíz saturada tiene varios hijos. La capacidad real se ajusta abriendo las puras de sobra. Si $c=2n+1$, ningún saturado puede tener grado mayor que uno.

Los únicos progenitores ordinarios de patrón $f$ con salidas de marca $C$ son las raíces no saturadas y los interiores $CC$ no saturados. Los $BC$ usan $H$. Para los interiores $CC$ con algún hijo saturado la hipótesis provee una hoja no saturada y el orden propuesto la coloca antes de los saturados. Si faltan hijos saturados no se necesita esta condición.

Las raíces no saturadas con salidas de marca $C$, con algún hijo saturado y sin hojas no saturadas, admiten exactamente las alternativas de §4.

- Sin hojas solo hay un hijo interior saturado. Se invierte la arista, se mantiene a todos sus otros hijos, y la antigua raíz pasa a ser hoja no saturada de la nueva. El nuevo progenitor emite solo marca $C$, ya usaba ese color por saturación y ahora no paga arista entrante.
- Con hojas se puede invertir la arista de una de ellas, necesariamente saturada. La antigua raíz pasa a hoja o interior con llegada $C$. Si aún tiene hijos pero ninguno saturado, se usa el interior ordinario $CC$ de patrón $f$. Si quedan saturados, o hay una hoja saturada que se puede anteponer al hijo interior, o solo queda un hijo y es saturado. En ambos casos se permite $E\to CC_g\to E$ con signos $+,-$. La antigua raíz tiene al menos dos puntos distintos de $C$ disponibles al conservar hijos, como requiere $CC_g$. No se exige otra reserva a esa fila.

Salvo los vértices descritos, los progenitores y los colores de llegada se conservan. Al invertir una arista no se introduce un segundo hijo interior. La posibilidad de tratar al extremo sin hijos como hoja permite también una sola arista y una estrella.

## Ronda 2. Prefijos, inventarios y cierres

Para los patrones consecutivos $P,Q$ de CB se verifican en los cuatro residuos las identidades $Q(m)-P(m)\in\{0,2\}$ y $|Q(m+1)-P(m)|=1$, con inicio común cero. Si falta un corte de destino, hay un corte vecino en la dirección elegida. De ahí se obtiene el signo positivo para subir y el negativo para bajar. Las palabras con cortes repartidos entre $f,H$ pueden recibir desde $f$ con $+$, desde $H$ con $-$ y volver a cualquiera de los dos con el signo inverso.

Las hojas de marca $B$ tienen las cantidades de sueltas $(2,1)$ en índice par y $(1,0)$ en impar, en orden $B,C$. Las de marca $C$ tienen $(0,1)$ en par y $(1,2)$ en impar. Así se alcanza el máximo de puras tras descontar la reserva. Se aplica la misma cuenta a los interiores de CB tras descontar las dos marcas. La casilla $BB$ impar exige $h\ge1$, como resulta de la cantidad impar de $B$ fuera de las mixtas y de las dos aristas.

Para $B$, el prefijo $XS$ de la hoja impar da $-2$ en longitud cuatro, las $X$ restantes mantienen ese valor en longitudes pares y $U$ desde un múltiplo de cuatro sigue $H$. El incremento en dos del índice cambia $LS$ por $XX$ con signo negativo. La salida a $BC$ de patrón $H$ admite el positivo, también desde una par regular.

Para $C$ desde $f$, las posiciones con valor $-3$ en residuo uno de $CSWUL$ aparecen dentro de $W$. La llegada negativa y la salida positiva a $f$ usan que el siguiente valor de $f$ es $-2$. En la salida a $E$, los impares $-1,-3$ admiten el mismo corte con valor $-1$, y los pares positivos, de valor $-2$, admiten el siguiente de valor $-1$. El cero se mantiene. El aumento de índice en las hojas pares cambia $LS$ por $XX$.

Para $C$ desde $H$, las impares siguen $f$ y las pares ordinarias $CSLTW$ siguen $f$ hasta $W$ y toman en él valor $-1$ en longitudes impares. Al aumentar el índice en dos se cambia el último $SL$ antes de $W$ por $XX$, por lo que sirve el signo positivo. Este mismo signo habilita la continuación a $E$. Es importante utilizar el signo libre de hermanos en este paso. Por ejemplo en $n=1$ el prefijo abierto $CCC$ de $CSL$ no alcanza $CXX$ con signo negativo. El signo positivo del texto sí sirve.

Los únicos finales no necesariamente en $f,H$ son las hojas $CSWUL$, cuya salida positiva a una raíz ordinaria o a $E$ ya se verificó. Toda raíz final tras los posibles cambios usa $f$ o $E$. En la entrada inferior se tiene $k\le b-1$ y las cuatro palabras de CB, §6, tienen el contacto exigido de la eventual $C$ libre con una $X$ para $k>0$. Sin mixtas superiores funciona el intervalo de la frontera, manteniendo el progenitor en el mismo borde hasta el final de la lista de hijos.

La llegada con cierre de marca $C$ usa el mínimo $\gamma$ en cualquiera de los bordes, incluido el derecho en $CC_g$. Para $B$ se llega desde $f$ con última letra $B$ o bloque $L$, de peso final al menos $\beta$ incluso con aperturas. Entre hermanos persiste la misma frontera eliminada, y se inserta por fuera del progenitor si corresponde. La cola permanece por fuera y sus cortes abiertos cubren las eventuales parejas cerradas de destino usando el principio de cada pareja con la ventaja del peso entrante. Se mantienen así las ventanas que requieren la proyección y la cuenta de las referencias.

El [control independiente](rev_orugas_cb.py) reutiliza la función de prefijos de [mi control de BC](rev_orugas_bc.py). El [registro](rev_orugas_cb.log) da 51 inventarios superiores y 646 comparaciones locales en $n=1,2$. Incluye ambos pasos alrededor del interior excepcional y las entradas inferiores. No encontré objeciones.

## Ronda 3. Pesos separados

Dictamen favorable para [Orugas CB separadas](ORUGAS_CB_SEPARADAS.md). Desde el patrón $f$, el signo negativo de primera llegada a $E$ funciona con $\beta\ge2\gamma$. En longitud $m>0$ el testigo elegido en $E$ tiene longitud $m$ en residuo uno, $m-1$ en los dos residuos pares y $m-2$ en residuo tres. Es siempre impar y positiva, pues en este último caso $m\ge3$. La cantidad de $B$ se conserva en cada una de las tres reglas. Se pierden respectivamente cero, una o dos letras $C$. Al trasladar por el peso entrante $W\ge\beta$ se obtienen avances $W,W-\gamma,W-2\gamma$ dentro de $[0,W]$, también en igualdad $W=\beta=2\gamma$. Ningún testigo de longitud antigua positiva usa el comienzo suprimido por la reserva. El origen antiguo alcanza el comienzo de la pareja. Esta comprobación admite las puras antiguas abiertas y evita también el cambio de raíz. Los demás pasos mantienen las hipótesis ya verificadas.
