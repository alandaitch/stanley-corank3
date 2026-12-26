# Segunda revisión de Una separación local en cada terna colineal

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión matemática independiente, sin consultar programas ni dictámenes de terceros sobre el argumento. No hay prueba general de la conjetura.

Dictamen favorable para [Una separación local en cada terna colineal](SEPARACION_POR_TERNA.md), incluido el enunciado fuerte de pila real con punto máximo elegido y bloque final máximo expuesto. Esta revisión usa las construcciones matemáticas de [Umbral absoluto](UMBRAL_ABSOLUTO.md), en adelante UA, y [Cociente acotado](COCIENTE_ACOTADO.md), en adelante CA. El resultado requiere la condición local de separación.

## Ronda 1. Herencia y peso de las rectas

Toda terna colineal de una restricción ya lo era en el sistema original. En una recta de la restricción, incluso si faltan los máximos originales, para $i\ge2$ la terna de los índices $1,i,i+1$ da $Lw_{i+1}\le w_i$. Así la suma de la cola es a lo sumo $w_i/(L-1)=\delta w_i$. No se usa la desigualdad para $i=1$. El empate de los dos mayores está permitido.

Elegido cualquier máximo $f$, el segundo mayor peso de toda recta es a lo sumo el máximo $W$ entre los demás puntos, esté o no $f$ en la recta. Si hay dos puntos de peso mayor que $\delta W$ son los dos primeros de su recta y los restantes pesan en conjunto a lo sumo $\delta W$. Esto deja fuera de las ternas de tres centros incluso el caso de una recta larga con varios pesos muy pequeños. La cota para un grupo de puntos inferiores en una recta con un solo superior se obtiene aplicando la misma cuenta al subconjunto de la recta formado por ese superior y los inferiores del grupo.

Al inducir, los únicos prefijos que requieren un bloque de salida tienen al menos dos puntos. Si el prefijo es colineal, la palabra del punto solicitado tiene un solo bloque y para iniciar la pila se usa el vacío. No se afirma en ese caso que el vacío realice el polinomio del dual de rango inferior. Es la convención para la parte previa al primer paso de rango tres de la pila.

## Ronda 2. Caso de intervalo vacío y entrada de CA

Cada $a_i$ es menor que $d_i$ y $\delta<d_i$ por la elección de $C$. En el caso de un intervalo vacío, todos los superiores superan $\delta W$ y ya hay al menos dos de ellos, $f$ y algún máximo entre los restantes. Entre superiores no hay tres colineales. Si no hay inferiores, en el orden creciente que deja a $f$ para el final, el peso recién incorporado a una palabra domina a cualquier bloque de esa palabra. Se pueden usar todos los órdenes internos y dejar al final un máximo en el borde.

Con inferiores, la masa de grupo para CA se acota por $K'\le(1+\delta)a_iW$ incluso en una recta que además contenga otro superior, restringiéndola al superior considerado y a su grupo de inferiores. Entonces
$$
 C_{1/d_i} K'\le(1+\delta)d_iW/10<d_iW.
$$
Los centros no libres de esa etapa están en $[d_iW,W]$. El peso de $f$ no entra en ese cociente. La elección del orden de CA y de su salida se hace antes de construir la pila de los inferiores. Para cualquier primer superior $p$ requerido por CA, la restricción a los inferiores y $p$ tiene menos puntos y $p$ es máximo. La salida inductiva deja en el extremo de la palabra de $p$ un bloque de masa al menos la de la reserva para su segundo superior, pues la recta por ambos determina precisamente uno de los bloques de esa primera palabra si corta a los inferiores.

En esta aplicación la entrada es de una pila real, no solo de un ideal con una proyección abstracta. Se conserva esa pila hasta la palabra de $p$, invirtiendo en conjunto los dos ejes correspondientes si hace falta. Se sigue con las palabras posteriores de CA, que mantienen la primera lista de bloques en el orden recibido. Los enlaces intermedios retienen la palabra del último libre provisional como primera del grupo siguiente. Las comparaciones entre listas son ventanas de los rayos reales, y ningún punto se inserta dos veces. Esta observación da el refuerzo de la conclusión a una pila real.

## Ronda 3. Comprobación de las dos salidas máximas

En [Salida máxima de NF](SALIDA_MAXIMA_NF.md), elegir antes de construir la entrada el centro que alcanza un máximo en la palabra final puede cambiar el primer o el segundo centro solicitado. La ronda anterior permite ambas elecciones. Los intervalos de longitudes auxiliares distintas están separados por más de la máxima adherencia normalizada. Por ello el último centro no libre elegido tiene la máxima longitud auxiliar, aunque otro peso individual lo supere. Todas las zonas del último paso tienen longitud a lo sumo la reserva de ese centro por la maximalidad del bloque. En dos sectores basta entonces el argumento de Múltiplos aproximados. En el régimen de promedios se deja ese bloque al final y la masa restante es exactamente $S_{m-1}-r_{m-1}$. Usar $\lambda=x_{m-1}$ da la comparación final sin necesidad de preparar una fila posterior. En Número de franjas el bloque máximo pertenece al grupo superior por la separación entre grupos. Esos enlaces permiten pedir la reserva que se precise para el nuevo orden.

En [Salida máxima de CA](SALIDA_MAXIMA_CA.md), si $H$ es máximo no hay que modificar nada. Cuando no lo es, la letra $T$ elegida para el extremo tiene peso $t$ entre $W'-1$ y $W'$, donde $W'$ es el peso de la nueva letra interior de ese paso de CA. Se usa que el bloque de esa letra mide al menos $W'$ y la adherencia de $T$ es a lo sumo uno en la escala de CA. También $W'\ge H-1\ge J+1$. De ahí que $J$ no tenga zona, $H$ necesite a lo sumo dos unidades y $T$ se cubra desde el extremo del antiguo $H$. Si $T$ era interior se lo sustituye por la letra nueva en su color, cuyo ancho de masas completas aumenta a lo sumo a $h+2$. Se conservan todas las cantidades de posiciones y el cambio de suma ponderada de las medias fijas cuesta a lo sumo uno. Los tres exteriores usan a lo sumo tres unidades de aporte y $n+3\le2(n+2)$, de modo que se conserva el salto de relleno de CA. El error total es a lo sumo $2E'+4l+22$, menor que la mitad de la separación mínima. Con $n=0$ no hay zonas interiores. Se confirma así la exposición de una masa máxima de toda la última palabra.

## Ronda 4. Los cuatro intervalos ocupados

Se trata de una verificación directa de las estimaciones de UA, no de una aplicación de su umbral a toda la nueva base. En unidades de $\delta W$ el máximo sin $f$ es $M=10C$. El límite inferior de los centros es cuatro. Las rectas por dos de ellos tienen aporte inferior a lo sumo uno. En las demás, el grupo de base mide menos de $4(1+\delta)\le5$. Una base vacía deja esos aportes y el relleno ordinario en cero. Los cuatro intervalos contienen puntos distintos y el menor de sus extremos inferiores es $\varepsilon M\ge10^6l>4$.

La palabra de $f$ contiene al centro de peso $M$ en algún bloque. Un bloque máximo pesa por tanto al menos $M$ y no puede ser ordinario. La letra de centro $g$ de ese bloque tiene peso entre $M-1$ y $M$. Es mayor que todos los puntos de peso inferior a $M/2$, que incluyen al menos cuatro puntos disponibles. Se puede aplicar la inducción a éstos con $g$ como último, aunque otro punto del sistema completo alcance un peso individual mayor. Falta siempre $f$ en esta restricción. La palabra de $g$ tiene el bloque máximo preparado para recibir desde ese mismo extremo su siguiente aparición. El grupo de $g$ con el punto siguiente se encuentra en esa palabra si no es vacío. El bloque de $g$ tiene entonces la única zona posible, de longitud igual al aporte de ese grupo. Los demás centros pesan menos de $M/2$ y sus bloques no pasan de $M/2+1\le w(g)$.

En los pasos posteriores se incorpora un peso $w\ge M/2$. El bloque de $g$ queda en el mismo extremo absoluto y su zona mide a lo sumo $w(g)+1-w\le w(g)$, cubierta por el bloque previo. Los demás centros presentes pesan a lo sumo $w$ por el nuevo orden, incluso con empates o si el verdadero máximo individual se agrega después. El extremo de $g$ sigue siendo máximo en la palabra de $f$ por la elección original. Si no hay pasos adicionales, la propia primera palabra con $g$ ya sirve.

## Ronda 5. Escala interna, relleno y constantes

En P cada paquete contiene tres bloques diferentes y su masa fija es menor que $(2/3+\kappa)M<M$. Es posible que esa suma supere $w$, pero no se la trata como un único bloque real. Sus tres componentes no tienen zona, y en ambos sentidos la primera mide al menos $\kappa M$. Las cantidades adheridas siguen acotadas por tres por posición interior. En M los minúsculos tienen peso al menos cuatro, de donde $S\ge4t\ge r$ bajo $2t>r$. Esa es toda la cota inferior sobre sus pesos que utiliza la compensación de la masa de los medianos en UA. El exceso de relleno después de retirar los medianos de su hueco tiene las mismas metas monótonas y la misma suma total válida que en UA. Puede haber cero interiores o cero ordinarios.

En P el tamaño máximo de un bloque de relleno sube de uno a cinco, sin cambiar las estimaciones de los aportes ni la resolución de colores. Con $h=M/l$ y $E=(h+3)(7\sqrt l+2)$, se tiene
$$
 2E+12l+3h+50\le137\varepsilon M/10^5<\varepsilon M/5,
$$
usando $M/\sqrt l\le\varepsilon M/10^5$ y $1\le\sqrt l\le l\le\varepsilon M/10^5$. En M el tamaño máximo $\kappa M+1$ ya cubre los ordinarios de masa hasta cinco. La cota de UA queda intacta, porque la diferencia de contribuciones de $g$ en el extremo durante la comparación depende solo de su aporte variable de masa a lo sumo uno. El auxiliar móvil y las guardias conservan sus márgenes en ambos casos. La comparación por colores requiere únicamente que toda posición peligrosa distinta de $g$ contenga una letra individual de peso en $(w-1,w]$, lo que se cumple aquí.

Así las ventanas y las inclusiones de escaleras se verifican para los pesos originales. Las palabras de las restricciones se conservan al enlazar con los pasos finales y la cuenta del teorema de la pila resulta aplicable. No quedan objeciones pendientes.
