# Revisión independiente de CENTROS_ALTERNADOS

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano el argumento y las variantes de [CENTROS_ALTERNADOS](CENTROS_ALTERNADOS.md).

## 1. Orden de cada lista

Al restar la media queda suma cero y amplitud $h$. Si la suma acumulada es $s$ y un positivo $d$ supera $h-s$, todo negativo está por encima de $-s$, porque la amplitud es a lo sumo $h$. Así se puede mantener la suma en $[0,h]$. Cuando queda solo un signo, cualquier parcial está entre la suma actual y el cero final. La inversión da la otra orientación.

Los pesos de las parejas completadas tienen amplitud a lo sumo $2\Delta$. Con número par de letras, ambas listas usan idéntica media. Se suma el error de cada una y se llega a $4\Delta$. Con cantidad impar hay al menos una letra suelta. Se pueden asignar las menores a las posiciones bajas porque se elige el orden de los centros. Las referencias difieren en $(1-j/k)(s_A-s_L)$, entre cero y $\Delta$. La comparación incluye los extremos, aun para $k=1$.

## 2. Cortes y proyecciones

Deshacer una pareja auxiliar agrega un corte que dista a lo sumo $B$ de cualquiera de sus dos extremos. Al pasar de baja a alta se usa el final de la pareja anterior y al pasar de alta a baja se usa su comienzo. La nueva lista conserva ambos cortes comparados en la versión completada. Por eso sólo se necesita el término $B$ si había aperturas en la lista anterior.

El incremento de masa entre las escaleras de dos centros sucesivos es el peso $a$ del centro anterior. El testigo debe aumentar un corte anterior en una cantidad entre cero y $a$. El prefijo se conserva y el sufijo gana exactamente $a$. En la zona del núcleo, al poner el centro anterior a la derecha en el primer sentido se usa la comparación hacia adelante. Al ponerlo a la izquierda en el segundo, la diferencia orientada tiene la forma $a-d$ con $0\le d\le a$. El testigo de un corte propio sigue siendo propio aun si era un extremo de la lista parcial del núcleo. La inclusión de rectángulos se obtiene porque el otro lado aumenta en el complemento hasta $a$.

La primera losa admite el núcleo uniforme por REDUCCION_PESOS, §5. De una palabra abierta, las fusiones disjuntas no quitan dos cortes consecutivos. En cada inserción la proyección queda exactamente igual a la nueva escalera puesto que ésta se usa en la losa y contiene la proyección precedente. La serie y el grado se conservan por borrado y contracción. La última inserción no requiere ninguna cota sobre el peso del último centro, con la libertad de orden correspondiente a cada caso.

## 3. Ejemplo y alcance

En el ejemplo, las parejas de la lista alta son $12+13,10+11$. En la baja son $10+13,11+12$. No comparten ninguna pareja. Los cortes $23,46$ no sirven para $25$ con incremento a lo sumo 12. En cambio $12+23=35$ sí sirve. También en el ejemplo de pesos entre 100 y 110 la cota $4\Delta\le40$ es correcta.

La extensión a núcleos arbitrarios está condicionada por la proyección del primer ideal. La revisión no da esa proyección fuera de las hipótesis enunciadas.
