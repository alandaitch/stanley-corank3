# Revisión de las bandas de alturas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [BANDAS_DE_ALTURAS](BANDAS_DE_ALTURAS.md) y su uso de [RECTAS_POR_FRECUENCIAS](RECTAS_POR_FRECUENCIAS.md) y [ALTURAS_POR_INTERVALOS](ALTURAS_POR_INTERVALOS.md). No usé enumeración.

## 1. Rectángulos y pérdidas

En la fila $u$ y columna local $j=0,\ldots,h$ el valor es $\max(0,j-\max(0,u-p))$. Si es positivo, la celda de la izquierda tiene exactamente uno menos y la de abajo tiene el mismo valor o uno menos. La primera columna y la última fila son nulas. Así cada aplicación del mínimo se verifica dentro de su propio rectángulo, incluso en las pendientes. La celda positiva más cercana a la diagonal tiene al menos una letra interior.

Para cada valor $j\ge1$ hay $p$ apariciones en las filas iniciales y $h-j$ en el descenso si $j\le h$. Esto gasta $p$ unidades de la diferencia de nivel $h$ y una de cada diferencia menor. Los saldos inferiores siguen en orden porque los rectángulos ya puestos quitaron lo mismo en todos esos niveles. La cantidad de rectángulos nuevos no supera el saldo actual. El procedimiento realiza exactamente los $L_j$, pues el siguiente nivel tras el último está vacío.

Cada recta monocroma de longitud $k$ exige $k-1-j$ términos de pérdida $jv$ para $1\le j\le k-2$. En las mixtas se conservan los segmentos por productos de RECTAS_POR_FRECUENCIAS. Sus vecinos necesarios también quedan dentro de cada segmento. La suma da la identidad (5) de ALTURAS_POR_INTERVALOS por tipos. La recurrencia (6) y la cota de masa interior dan la pureza.

## 2. Área y uniformidad

La suma de anchos ponderados por las diferencias es $\sum_h(h+1)\alpha_h=\sum_k(\binom k2-1)F_k$. El redondeo cuesta a lo sumo $BK^2$. El factor $B/(B-K)$ cubre todos los denominadores $B-h$. Al abandonar una banda el ancho perdido es menor que $K$ mientras queden rectángulos. Esto justifica la condición finita aun para la última banda completa.

Por disjunción de pares, el ahorro de una unidad por recta permite el factor $1-1/C$. Para $B=4KC$, tras pagar las pendientes el ahorro relativo es al menos $3/(4C)$. El gasto de letras mixtas en cualquier color es a lo sumo $m/(8C)$ por el reparto en productos. Por ello la pérdida relativa al pasar de $M^2$ a $t^2$ es a lo sumo $1/(4C)$. La aproximación por bandas cuesta a lo sumo $B+K$ por fila, además de la diferencia lineal entre el triángulo y $t^2/2$.

Al dividir los dos errores por $M^2/C$ se obtienen cotas absolutas $O(K^7/m^2)$ y $O(K^5/m)$. Ambas tienden a cero bajo la hipótesis. No se suman errores sobre colores. El mismo índice sirve para todos, aun con cantidad variable de colores. El corolario requiere las cotas fijas de longitudes y colores y la proporción mínima indicada. No se concluye para mezclas densas arbitrarias.
