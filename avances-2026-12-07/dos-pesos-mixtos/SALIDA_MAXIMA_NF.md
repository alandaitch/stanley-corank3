# Una salida de masa máxima para Múltiplos aproximados y Número de franjas

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general de la conjetura.

## 1. Enunciado y orden

Usamos las hipótesis de [Múltiplos aproximados](MULTIPLOS_APROXIMADOS.md), en adelante MA, o las de [Número de franjas](NUMERO_DE_FRANJAS.md), en adelante NF, con sus mismos umbrales. Se mantiene la ausencia de tres centros colineales. Hay al menos un centro no libre y un último libre $f$. La base $Q$ es no vacía. La masa máxima de grupo de $Q$ por las rectas de un centro se denota por $K$.

**Lema.** Supongamos disponible la entrada para el primer y segundo centro que se elegirán a continuación. Se admite la entrada débil de [Umbral absoluto](UMBRAL_ABSOLUTO.md), §2. Entonces la última palabra, la de $f$, puede exhibir en un extremo un bloque de masa máxima entre **todos** sus bloques.

La condición de entrada es una proyección del ideal de la base sobre la escalera de la primera lista con un bloque extremo de masa al menos la del grupo de $Q$ por los dos primeros centros, si lo hay. En rango menor que tres se parte del vacío. Por tanto basta poder elegir los dos primeros a voluntad antes de construir la base. No se exige que un mismo ideal de la base sirva para todas las elecciones.

En la palabra de $f$ cada bloque con centro contiene una sola letra de centro distinta de $f$. Si esa letra es $i$, la masa del bloque es $w_i+v_i$ con $0\le v_i\le K$. Un ordinario pesa a lo sumo $K$ y los centros no libres superan $K$ por los umbrales. Elegimos $g$ maximizando $w_i+v_i$ en esa palabra. Esta elección depende solo de las rectas y pesos. Insertamos todos los centros salvo $f,g$ por peso no decreciente, después $g$ y al final $f$. En los empates se puede usar cualquier orden fijo. Si hay un solo centro no libre, los dos primeros son $g,f$.

La entrada se pide para este orden, que podría diferir en sus primeras posiciones del orden estrictamente regido por los pesos. La regla no cambia el último libre. Tampoco se precisa elegir de antemano el lado de la salida.

## 2. Última fila de MA

Normalizamos por $K$ y seguimos las notaciones de MA, §§2–5. Se permite también la variante de NF, §2, con índices de longitud $c_i/a$ y cota lineal. Escribimos $c$ para la longitud auxiliar de $g$, $W$ para su peso normalizado y $m$ para el número total de centros no libres. La última palabra tiene $m$ centros y la anterior $m-1$. La reserva $r_{m-1}$ es la masa de $Q$ por la recta $gf$ y es un ordinario de la palabra anterior si es positiva. En particular el bloque de $g$ en la última pesa $W+r_{m-1}$, que es máximo.

El orden de las longitudes auxiliares sigue siendo no decreciente. En efecto dos longitudes distintas dan una separación entre los pesos normalizados de al menos $(U-E)/K>1$ en las notaciones de MA y NF. Un centro de longitud mayor que $c$ tendría por sí solo masa mayor que $W+1$, imposible. Si el peso de algún centro anterior supera $W$, su longitud es la de $g$ y su masa de bloque final sigue sin superar $W+r_{m-1}$. De ahí dos hechos decisivos en el paso final.

- Una zona no vacía solo puede corresponder a un centro de longitud $c$.
- Su longitud es a lo sumo $r_{m-1}\le1$.

Hasta la palabra anterior se aplica MA sin cambios, con la reserva $r_{m-1}$ cuando corresponda. La cota del cambio de media de MA, (2), sigue valiendo en el paso final porque usa el valor absoluto de $W-c\mu_{m-1}$ y las cotas de los residuos. En particular no requiere que $W$ sea el máximo peso individual.

**Caso de un solo centro no libre.** Colocamos el bloque de $g$ en el extremo correspondiente a la entrada. Su zona está cubierta por el bloque extremo de masa suficiente. Todos los demás bloques son ordinarios de masa a lo sumo uno.

**Última fila en los dos sectores.** Para $m\ge2$ y $D\ge d C_m+p$ usamos literalmente MA, §3, sin pedir reserva $r_m$. El primer bloque bajo es $g$ y la reserva anterior cubre su zona. El paso de bajo a alto se estima con la cota absoluta del cambio de media. En el paso de alto a bajo de un bloque con zona, tanto la longitud de ese bloque como la de la letra que lo precede por nueva incorporación son $c$. La cota superior del avance de su inicio es $cL-1$ en la notación de MA, suficiente porque la zona no excede uno. La variante de NF usa su $L'$ y sus longitudes reescaladas en la misma cuenta. El extremo bajo da la salida solicitada.

**Última fila en el régimen de promedios.** Para $m\ge2$ y $D<dC_m+p$ la palabra anterior ya satisface (4) de MA en su propia lectura, sea por el enlace o por las filas posteriores. Se usa la lectura opuesta. Apartamos **siempre** el bloque de $g$ al final y no pedimos reserva al comienzo. A cada bloque restante se le resta por unidad de longitud auxiliar
$$
 \lambda=x_{m-1}=\frac{S_{m-1}-r_{m-1}}{C_{m-1}} .
$$
Los valores centrados suman cero pues
$$
 S_m-(W+r_{m-1})=S_{m-1}-r_{m-1}.
$$
La suma de las longitudes auxiliares restantes es $C'=C_{m-1}$.

Con $L$ la escala por unidad auxiliar usada en cada versión y $M$ la cota superior de las longitudes, se tiene
$$
 L\le\lambda\le L+\sigma+D/C',\qquad
 D<d(C'+c)+7Md .
$$
Para cada longitud restante $c_i$ se cumple $c_i\le C'$ y $c_i\le M$. De aquí
$$
 c_i(\lambda-L)\le M\sigma+c_i D/C'
 \le M\sigma+Md+cd+7Md\le10Md.
$$
La cota positiva de los valores centrados es $\sigma+1$. La ordenación por signos de MA da sumas parciales en $[0,11Md]$. Por tanto todo inicio $s$ de un bloque con zona, de longitud acumulada previa $k$, satisface
$$
 0\le s-kx_{m-1}\le11Md.
$$
Para el propio $g$ la igualdad inferior vale por la suma cero. Se cumple (5) de MA con margen incluso con $R=30Md$ de la variante lineal. La comparación contra (4) de la palabra anterior da las ventanas de todos los bloques, también si dos índices distintos difieren en solo $1/a$ en la versión de NF. No hay fila posterior para la que se necesite (4) en la última palabra. Ésta termina en el bloque máximo.

El uso de una entrada débil solo afecta la primera transición. El bloque del primer centro se coloca en un extremo, y su zona de longitud igual a la masa de la reserva queda cubierta por cualquier bloque antiguo en ese extremo de masa al menos igual. Las transiciones restantes tienen las reservas habituales.

## 3. Aplicación a NF

Las referencias se asignan y se dividen en grupos como en NF, §4, antes de ordenar los centros para la prueba. El centro $g$ elegido en §1 pertenece al grupo superior. En efecto, si hay grupos inferiores y $A$ es la mayor referencia de ellos, la referencia mínima $B$ del superior verifica $B\ge3F(H_j)A$ donde $j$ es el número de referencias superiores en ese grupo. Un centro inferior tiene bloque final de masa a lo sumo $(1+\eta_s)A+K\le3A<B$, mientras que cualquier letra del grupo superior pesa al menos $B$.

En todos los grupos anteriores al superior se usa NF, con el primer centro del grupo siguiente en el orden de §1 como libre provisional. El primer centro del grupo superior podría haber cambiado respecto del previo orden de pesos, pero se conoce antes de construir esa base y su peso libre no entra en las cotas del grupo anterior. La reserva de enlace en la palabra de ese primer centro se pide para el segundo de la aplicación superior, que podría ser el libre original. Se trata de un ordinario de $Q$ porque la recta por esos dos centros no tiene un tercero. Las mismas observaciones valen en los enlaces precedentes. La condición de entrada para toda la construcción es la del orden indicado en §1, incluso si el primer grupo tiene un solo centro.

En el último grupo aplicamos §2 sobre la base ampliada. Su masa máxima de grupo puede incluir un centro inferior y está acotada como en NF, §4. Ningún bloque de $g$ en la palabra de $f$ cambia de masa al pasar a la base ampliada, porque su recta con $f$ no contiene otro centro. Sigue siendo máximo incluso frente a los bloques ahora ordinarios. Así §2 proporciona el extremo deseado. Las palabras reales y la proyección inicial dan la misma serie y pureza que en las referencias. $\square$

[Revisión independiente](REVISION_SALIDA_MAXIMA_NF.md).
