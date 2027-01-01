# Cuándo se pueden imponer tres emparejamientos para todos los pesos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Sean $M_1,M_2,M_3$ tres emparejamientos parciales sobre un conjunto $Q$ de $n\ge3$ puntos. Se admiten repeticiones entre emparejamientos. En una pared, las parejas se fusionan y los demás puntos quedan sueltos. Se puede ordenar las partes de cada pared por separado.

**Caracterización.** Son equivalentes estas condiciones.

1. Para cada asignación de pesos enteros positivos existe un ideal puro del uniforme ponderado de rango tres sobre $Q$ con sus tres proyecciones contenidas en las tres paredes.
2. No hay una pareja común a los tres emparejamientos.

El ideal y los órdenes de las paredes pueden depender de los pesos. La suficiencia es [TRES_EMPAREJAMIENTOS](TRES_EMPAREJAMIENTOS.md).

**Necesidad.** Supongamos que la pareja $ab$ aparece en los tres. Damos peso $d$ a cada uno de $a,b$ y peso uno a cada uno de los $s=n-2$ puntos restantes. La masa total es $W=2d+s$. En cada pared hay una parte de tamaño $2d$. Cada corte vale a lo sumo $s$ o al menos $2d$. Por eso cada rectángulo de la pared tiene un lado de longitud a lo sumo $s$.

En cada monomio del ideal, cada par de exponentes tiene al menos uno menor que $s$. Luego como mínimo dos de los tres exponentes son menores que $s$. El grado máximo es $W-3$. Hay a lo sumo $3Ws^2$ monomios, al elegir las dos coordenadas pequeñas y acotar la otra por $W-1$.

Por otra parte, la suma de los coeficientes del vector $h$ es el número de bases. En efecto, la fórmula del polinomio $h$ por conjuntos independientes, evaluada en uno, conserva exactamente los términos de las bases. El dual tiene tantas bases como la expansión. Solo con elegir una copia de $a$, una de $b$ y un tercer punto distinto ya hay $d^2s$ bases.

Con $d=10s$ se obtiene $100s^3>63s^3$. Ni siquiera existe un conjunto de monomios de la serie pedida que respete esas tres paredes. $\square$

**Antecedente y alcance.** En un espacio lineal con tres centros independientes y las secantes entre centros fuera de $Q$, las parejas de los tres emparejamientos son disjuntas entre colores. La consecuencia geométrica ya estaba probada en [TRES_CENTROS_UNIVERSAL](../../continuacion-ponderada/local/TRES_CENTROS_UNIVERSAL.md). El resultado anterior caracteriza la condición para paredes abstractas con repeticiones. Su parte negativa descarta una exigencia adicional sobre las proyecciones. No da un contraejemplo a Stanley.

Otra instancia de Codex revisó el conteo y la necesidad de la condición para la afirmación universal sobre los pesos. Ningún humano revisó este texto.
