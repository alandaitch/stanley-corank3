# Revisión independiente del transporte entre dos tablas

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [TRANSPORTE_INTERIOR](TRANSPORTE_INTERIOR.md). Revisé a mano ambos lemas y el uso de [BANDAS_CON_MARGEN](BANDAS_CON_MARGEN.md), abreviada BM. Para la lista vacía se entiende que el transporte usa longitud cero.

## 1. El movimiento y el intervalo necesario

Al reemplazar $a,b$ por $c,d$ se gana uno durante $s-g$ filas, dos durante $t$ y uno durante $g$. El coste ganado es $2t+s$. Como $1\le g<s$, la separación nueva está entre uno y $s-1$. Por el orden de tamaños los dos instantes siguen sirviendo dentro del bloque. Tras una pareja de columnas se suma a la separación la diferencia de los tamaños. La suma de esas diferencias sobre las parejas disjuntas es a lo sumo $L$. Esto justifica $\sum g_j\le J+2L$ incluyendo el posible bloque de una columna.

Al reordenar por coste no creciente, la distancia entre puntos medios consecutivos solo puede aumentar entre el comienzo y el fin de cada recorrido completo. La separación elegida excede la suma de los semianchos finales. Por eso, al mover un bloque, todos los anteriores ya están por debajo de su primer instante final. Los posteriores permanecen por encima del segundo instante inicial. Los recorridos individuales son decrecientes. La suma de los dos descensos de un bloque es su coste. Luego hace falta hacia abajo espacio a lo sumo $h+6L$, con $h=\lceil\sqrt D\rceil$ en esta sección. Todo el ancho, contando extremos, es a lo sumo $4J+10L+h+2\le5h+10L+10$. Cabe en (1).

## 2. Estados impuestos y totales

Los intervalos $I,J$ quedan disjuntos de los pasos de borde y de $P,Q$ para $n$ grande. En un paso de borde $X$ e $Y$ coinciden con $P$. Por la alternancia las dos sumas propias en (6) permanecen constantes. Tanto $H_P$ como $H_Y$ suben $b/2$ en cada mitad. El primer bloque acaba en $H_X$ y el segundo en $r-H_Q$. Los cuatro estados de entrada o salida tienen incrementos admisibles.

La suma de $H_X$ es $c(X)$ y la de $H_Y$ es $c(X)+D$. Las dos sumas de fila de (6) dan por tanto $E_1,E_2$ al sumar en $r$. Sin coincidencias, $P\subseteq X$ y $Y\cap Q=\varnothing$ implican que ambos $k$ son no decrecientes desde cero. En esa variante basta el tope en $n-1$. La diferencia de los extremos permitidos para $|X|$ es $|P|+|Q|+2W_1+2W_2-(n-1)$. En (4) es al menos dos. Los dos extremos son $n/2+o(n)$, pues $E_i=n^2/4-D/2+o(n^2)$ y $D=o(n^2)$. Se usa aquí que el transporte conserva el cardinal.

## 3. Ajustar dos objetivos en un solo intervalo

La diferencia de coste entre el objetivo de $X$ y el patrón de todos los pares es en valor absoluto a lo sumo $D/2+o(n^2)$. Las posiciones obligatorias fuera de $J$ modifican a lo sumo $h+|P|+|Q|$ términos, ahora con $h=|I|$. Para $T-a\bar u$ el coste de modificar un término y el de corregir el número elegido por su longitud media suman a lo sumo $2n$. El error del patrón de pares en $J$ respecto de la mitad de su coste es $O(n)$ uniformemente en $l$. Se obtiene (7) con errores independientes de $l$.

Los costes de $a$ longitudes distintas sucesivas más cortas y de las $a$ más largas difieren en $a(l-a)$. Subiendo de a un paso sin repetir longitudes se obtienen todos los enteros intermedios. Si $l/3\le a\le2l/3$, el semiancho es al menos $l^2/9$. Con margen, $D\le\kappa^2 n^2/1600$ y $2\kappa+\kappa^2/3200<\gamma^2/10$. Se alcanzan así ambos objetivos. Sin margen, si $u_n=o(n)$ y $v_n=o(n^2)$ son cotas no negativas de los lados derechos de (7), sirve, por ejemplo, redondear hacia arriba $\sqrt{n(1+u_n+\sqrt{v_n})}$ para $l$. Es $o(n)$ y permite los dos ajustes.

## 4. Aplicación de BM y límites

En toda fila el error de cada $k$ frente a $r/2$ es a lo sumo $h+l+o(n)$. Con coincidencias esto es menor que $n/10$ desde cierto índice. Solo pueden romperse la monotonía y el argumento directo de no negatividad después de $n/5$, donde $r/2>n/10$. Se conserva la no negatividad. Al comparar con $2W_i r/n$ se añade a lo sumo $D/n+o(n)$. En la variante con margen el coeficiente total está acotado por $\kappa+\gamma+\kappa^2/1600+o(1)<z$. Sin margen es $o(1)$ y vale el tope ya revisado. Las constantes $\epsilon,z$ de BM son comunes a ambos bloques y se eligen solo en función de $\rho$, por lo que también $\kappa$ se puede fijar sin usar $\eta$.

El argumento de unión requiere los dos tramos exteriores indicados en la nota. No prueba su existencia en una geometría arbitraria.
