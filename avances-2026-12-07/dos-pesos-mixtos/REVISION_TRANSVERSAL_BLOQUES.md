# Revisión de los cruces por bloques

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [TRANSVERSAL_BLOQUES](TRANSVERSAL_BLOQUES.md) a mano. Tomé como antecedentes las tandas y la salida de RT, la ventana de TS y la pared lateral.

## 1. Retiro

Los $g-1$ exteriores elegidos fuera de las dos rectas dan pares exclusivos de cada grupo. Los pares de todo el grupo tampoco se repiten y ocupan $m_v+C_v$ puestos en la última cota de (2). El logaritmo del producto se acota por $\sqrt{\pi}\sum a^{-3/2}/\sqrt\lambda$. Con $\lambda=X^{-2/3}$ se obtiene el exponente indicado, incluido el coste $\lambda X$.

Los centros con $C_v>X$ aportan como máximo $t^3/(2X)$ a la suma de $m_v$, que es a lo sumo $Kt/20$ por (1). Cuando hay que retirar, queda al menos $9Kt/20$ repartido entre a lo sumo $t^{7/100}$ formas. Reservar dos centros cuesta a lo sumo $2t$. Tras dividir por $t$, el exceso anterior de a lo sumo $(t-1)/2$ se absorbe porque $K/t^{7/100}$ domina incluso a $t^{9/5}$. Esto prueba (3).

## 2. Calendario

En el tramo de la primera fase $\sum h_v\le2\sum C_v/\sqrt H$. En la otra fase se puede repartir el resto de la división por $2H$ entre bloques diferentes. En cada bloque no especial se incrementa primero el sufijo de los mínimos y recién después el sufijo de los mayores. Si se incrementa algún mayor, todos los mínimos de ese bloque ya se incrementaron. La diferencia interna queda en cero o uno. La selección global de mínimos fuera del bloque especial, más el aumento del mínimo que contiene ese bloque, conserva la cota global. También la conserva el valor común nuevo del especial. Esto verifica que las salidas mantienen el orden, incluidas las fronteras.

Para el bloque especial las salidas tienen tiempos $s_0+1,\ldots,s_0+b$. En su instante $d$ las llegadas ya cubren al menos las primeras $\min(b,h+d-1)$ posiciones. Descontadas las $d-1$ salidas, hay lugar para la altura pedida. Cada descenso de un valor positivo a otro o a cero coincide con una salida. Para una posición ordinaria elegida la salida ocurre un instante después de la llegada. Los intervalos de bloques distintos quedan separados por $D>H+3$. Esto justifica que $B_i$ no baja, que $A_i$ sube a lo sumo una unidad y que $B_i\le A_{i-1}$. El primer centro tiene incluso todas las llegadas desde el comienzo. Una fase vacía puede omitirse.

## 3. Término de error y pared

Los centros especiales son a lo sumo $\binom t2$. Cada actualización especial cuesta a lo sumo $(2H+1)(H+2)$, aun si algunas posiciones no reciben valores positivos. El coste medio total excede $\sum m_v/t$ en a lo sumo $O(tH^2)$. El máximo suma a lo sumo $H+2$ por encima de esa media. Los tiempos de partida son $O(t)$ pues hay $O(t/H)$ bloques. La comparación con (3) deja lugar también para todas las tandas y para el desfase de un piso si no hay intersección.

Los grupos retirados de tamaño al menos tres son idénticos como listas de tamaños. Al reinsertar se pueden fijar sus posiciones y solo dividir pares en dos unidades. Los inicios que requieren control están en los primeros $2t$ pisos y la primera parte allí vale al menos $tw$. Alcanza hasta para tamaño $t+1$. Se preservan las inclusiones al crecer la masa final. No se usó una cota para el número de centros de forma vacía.
