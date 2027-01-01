# Revisión matemática independiente del cierre de H

13 de diciembre de 2026. Otra instancia de Codex, de la misma familia que el autor. Ningún humano revisó este texto.

**Dictamen favorable.** La reducción de [CIERRE_H](CIERRE_H.md) cubre todo tamaño y ambos pesos enteros positivos. Revisé las desigualdades y su correspondencia con los casos del [verificador](cierre_h.cpp). La conclusión depende de la comprobación finita de §6. La ejecución completa se revisa por separado.

## 1. Casos previos

Si $Q$ es colineal sirve el producto triangular. Para $H\le3$ sirve [RY, Corolario 20](../../avances-2026-11-29/rayos/RESULTADO.md). Revisé las cotas de [SALIDAS_H](SALIDAS_H.md) y el cambio de tablero de [EXTERIOR_H](EXTERIOR_H.md). El pago duplicado de $z_2$ cuesta $z_1-z_2$ por encima de la demanda ponderada. Si el margen baja a $e-1$, el primer pago regular no tiene salto estricto y ahorra una unidad. Así el cierre de SALIDAS_H sigue valiendo para $H_2\le B+1$, aunque haya a lo sumo una salida inicial.

En los casos restantes, el primer tablero retira como final la recta de tamaño $K$ y conserva en las demandas las entradas $M,L$, con aporte nulo si $L=1$. Si $A<H$ se usa el Corolario 19 con $\theta=M-1$, admisible porque $M=\max(A,H_2)$. Si $A\ge H$ corresponde el Corolario 18. Los índices hasta $b$ pasan la prueba por demanda. Un índice que la impida exige dos rayos adicionales de tamaño al menos $i+2$. De ahí $C\ge b+3$, $4\le B\le J$. El cuarto tablero tiene demandas menores o iguales y umbral mayor o igual. Ambos prefijos son positivos en caso de fallo.

Rehice la suma de [UMBRAL_H](UMBRAL_H.md). El descuento $G_0$ suma $\min(j,b+1)$ para $0\le j<J-b$. Junto con $(J-2b)^2/2$ alcanza $J^2/10-J/4$. Para $J\ge2025$ el término $9J^{3/2}/2$ cabe en $J^2/10$ y la pendiente sobre $e-e_0$ cabe en $1/3$. La contradicción tiene holgura al menos $5J/4+6+2(e-e_0)/3$. La primera cota individual excluye $e\ge3J^2$.

## 2. Rondas y crédito

Cuando $u_1<k$, la fila $f_q$ también es menor que $k$. Después del retiro no queda una fila de longitud $k$. Como $q$ no aumenta, las rondas contadas forman un sufijo. Para $t<a$ hay que descontar la primera ronda de ese sufijo antes de usar el saldo menor que $te$. Para $t=a$ ya se descontó el pago inicial $k$. Esto explica por qué se puede usar $K_a-1$.

En cada ronda del sufijo, el pago cubre el número de filas libres menos uno. Dos retiros por ronda dan $l^2$. Para cada $j<t$ las filas de índice $j+1$ retiradas cuando $q>j$ son adicionales y distintas. Las primeras $r$ rondas minimizan su contribución acumulada y dan $r(r+1)/2$. Se obtiene (1) sin contar dos veces la misma fila dentro de una ronda.

Las ofertas iniciales iguales conservan las diferencias. Para $i\ge2$ sobreviviente, la cota de incidencias da $v\ge2a+1$. Al sustituir $3(v-1)/5$ en la cota de pagos previos, el exceso para $i=2$ es $(v^2+28v+21)/25>0$. Por integridad alcanza el crédito común. Al concentrar los huecos, el costo se maximiza en el índice $r$ indicado, incluso si el último término se trunca. Las reservas se cobran aparte. En el primer fallo, con $p'$ niveles, el área libre deja a lo sumo $p'$ tras compensar las reservas. La demanda pendiente supera $p'$. Así el margen es estrictamente menor que el costo acotado. Para margen $e-1$ y costo entero $F$ resulta $e\le F$.

## 3. Cobertura finita

Las secantes contadas en §4.1 evitan la intersección. Las rectas adicionales que pasan por ella son distintas y no repiten esas secantes. Si exactamente dos rayos adicionales impiden el pegado, $2J+2-y-2i\le D_i\le i$ da el techo de §4.2. Con tres o más, los huecos superiores tienen separación al menos tres. La separación de pedidos solo se aprovecha en las primeras $J-b$ salidas.

Al mover la fila duplicada, $A>B$ conserva los huecos inferiores. Si un intervalo contiene $z_2+1$ y al menos $B$ huecos, contiene $z_2,\ldots,z_B$. Entre estos hay al menos $(B-2)+(C-2)$ longitudes no huecas. Por tanto incluso el recargo de dos de (5) es conservador.

En el tramo corto $m\ge x$ si $A\ge M$ y $m\ge x-1$ en caso contrario. El reemplazo de $A$ por $M+m$ solo agranda la cota donde se usa. En el largo, $R(b,h,u,E)\le U+g(b,J)$ admite $b_4<b$. Al prolongar la suma se gana al menos $Jy/2$ sin usar las reservas. Una copia de la primera cota y dos de la segunda eliminan $u$. Sustituir $Jx\le e-e_0$ da exactamente (6). Los intervalos de §6 cubren todos los enteros, incluido el cambio en $J=150$. Recalculé los dos ejemplos de §7 con las sumas literales.
