# Revisión independiente de TRES_PAREJAS

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable** a [TRES_PAREJAS](TRES_PAREJAS.md). Revisé los casos a mano. El resultado permite un primer peso arbitrario. Para los restantes impone la desigualdad (1) y requiere rectas de hasta tres puntos.

## 1. Extremos e intervalo interior

En una transición los pesos de los puntos de $P$ son a lo sumo $b$. Por tanto, una parte mayor que $b$ tiene dos puntos y cada uno aporta al menos la masa de su parte menos $b$. Si se pierde uno de los cuatro puntos de las dos parejas mayores, quedan al menos tres. En $R$ hacen falta por lo menos dos partes para esos tres. Esto asegura el segundo testigo. Para la mayor pareja siempre queda al menos uno. Una parte de masa a lo sumo $b$ tiene intervalo prohibido vacío.

Con tres parejas grandes, normalizamos por $b$. Entre las dos parejas que no usan el punto inicial de peso uno, ninguna puede evitar a la vez a $x,y$, pues $z+t\le y+t\le1$. Tampoco pueden compartir un punto. La que toca $y$ tiene que usar $z$. Los otros dos compañeros se eligen entre los pesos a lo sumo $t$. Así se deducen $z>t$ y $x>y$, incluidas las posibles igualdades en los restantes pesos. Cada exceso es a lo sumo $z$. Como $x,y,z$ ocupan por lo menos dos partes de $R$, el segundo testigo alcanza incluso el mayor exceso. Esto verifica también la orientación cruzada.

Por reflexión, el salto interior de $P$ es el inmediatamente posterior a $P_2$. Su intervalo prohibido es $(L,U)$. Usar las sumas de las dos parejas $x+v,y+z$ y de las dos $1+u,y+z$ como cotas superiores para $P_2+P_3$ da ambas desigualdades (2).

## 2. Continuidad de la regla

Si $R_1\ge U$, se puede terminar con $R_3,R_2$ cuando sean necesarias tres grandes. Si $R_1<U$, el grupo de $x$ no puede contener $y$ ni $z$. Estos últimos tampoco pueden estar juntos por la unicidad de la recta que los contiene. Así los tres dan los límites inferiores de $R_1,R_2,R_3$. Sin $x$, toda pareja admisible pesa a lo sumo $y+t\le1$. Luego $R_2\le1$.

Cuando $R_2+R_3\ge U$, comenzar con $R_2,R_3$ respeta la regla aun si $R$ tiene tres partes grandes para su propia transición. En el caso contrario, como $U\le2x$, $R$ ya no puede tener tres partes mayores que $x$. Por eso se permite tanto poner $R_3$ tras $R_1$ como separarla de $R_2$.

En la última rama $u$ está solo porque la recta de $p,q$ ya contiene ese punto. Es distinto de las tres partes mayores pues $u<z\le R_3$. Si $1+u\le L$ queda $R_2+u\le L$. De lo contrario $1+u$ es la única mayor de las tres parejas. Las otras dos dan $L\ge x+v=1+\delta$ y $U=y+z+\delta$. Como $R_2+R_3<U$ y $R_3\ge z$, se obtiene $R_2+u<y+u+\delta\le1+\delta\le L$. El corte siguiente alcanza $U$ por $R_2+u+R_3\ge y+u+z$. Todos los casos evitan el intervalo abierto.

La reflexión se puede aplicar al análisis de una transición sin cambiar las listas previamente instaladas. Si la lista actual está en el sentido contrario al elegido en la prueba, se devuelve la lista construida en sentido reflejado. Reflejar ambas en masas que difieren en $b$ conserva la ventana. Esto justifica la concatenación, incluso cuando en dos transiciones sucesivas aparecen tres parejas grandes.

## 3. Límites

En el primer ejemplo negativo, las ventanas posibles son $[18,48]$ y $[30,60]$. Ninguna contiene 4 o 64. En el segundo los dos cortes de $R$ exigen el único corte de $P$ en $[33,34]$, donde no está ni 30 ni 59. Estas son obstrucciones a órdenes particulares. La prueba no requiere afirmar que la condición de pesos sea necesaria.
