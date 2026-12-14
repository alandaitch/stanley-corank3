# Revisión de los descensos unitarios con pausas

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [DESCENSOS_Y_PAUSAS](DESCENSOS_Y_PAUSAS.md). Revisión a mano.

- Las aperturas C y D necesitan una individual de una pareja anterior. En E hay al menos tres miembros disponibles y se pueden elegir dos de parejas distintas. La entrada a la fila de llegada no fija las parejas nuevas y la salida de esa fila no exige reasignar las individuales fijadas. Los saltos desde o hacia cero cumplen las reglas de [AMPLITUD_PAREJAS](AMPLITUD_PAREJAS.md).
- En B las posiciones antiguas desde la segunda se comparan con las nuevas desde la primera. En D la primera individual mantiene el inicio de la pareja que se abre. Las posiciones a comparar por retroceso empiezan en la tercera antigua y la segunda nueva. En esas comparaciones el ajuste $u_i$ nunca cambia el inicio usado. Las cotas de AP, §3, dan $2B-d>M$ y $B-d>1$, suficientes para las dos clases de partes.
- Si la fila anterior recibió el adelanto de la primera individual, su inicio es entero. La primera parte marcada nueva llega al menos $C_0$ más tarde porque D no puede partir de esa palabra. Antes solo hay cortes enteros. La prohibición de longitud a lo sumo uno queda libre. Los demás inicios no cambian. El adelanto alarga el hueco siguiente a costa del primero, sin otra exigencia de espacio.
- Hacia atrás una subida permite abrir la primera pareja si la palabra empezaba por ella y agregar una individual al final. En una pausa puede ocuparse un extremo libre. Un descenso consume uno. La fórmula de §3 sale por iterar el mínimo con dos. El término del extremo final se desdobla en el número real de individuales y en el sumando de dos más el balance del tramo entero. Las cotas de los subintervalos garantizan que nunca se quede sin extremo un descenso.
- La cuenta de presupuesto se conserva y el ejemplo $4,3,2,1$ usa diez parejas sin repetir ningún par. Tres descensos sucesivos consumirían tres extremos sin liberar ninguno en la reconstrucción inversa.

El resultado sigue requiriendo las cotas de pesos y la condición sobre cada subintervalo sin subidas.
