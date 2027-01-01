# Revisión independiente de cuatro marcas con una pareja pesada

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [CUATRO_TERNAS](CUATRO_TERNAS.md). Separé la comprobación aritmética de los cinco tamaños pequeños.

## Argumento

La terna sobre $uv$ ocupa un ordinario que ya no puede usarse en las otras ternas sobre $u$ o sobre $v$. En cada una de esas dos familias se usan pares disjuntos. Los pares tampoco se repiten entre familias ni en las ternas ordinarias. Resultan las dos cotas para $H_u,H_v$ y el margen $3V\le F$. Hay $n-1$ valores $c_s$ en a lo sumo tres tramos consecutivos descendentes. Cada tramo de largo $l$ aporta a lo sumo $(l+1)/2$ impares. Por tanto hay a lo sumo $(n+2)/2$ impares. Desde $n=7$ se tiene $(n-1)(n-2)\ge3(n+2)$, suficiente para la capacidad de parejas.

Medidos en $x$, los extremos del intervalo de cortes antes de las fusiones son $a+w\mathbf1_{s\le H_u}$ y $W-sw-b-w\mathbf1_{s\le H_v}$. Bajan en cero o $w$ por paso. Su diferencia es $wc_s$. Por eso un corte nuevo encuentra un candidato en la misma posición o una unidad después. Una pareja elimina solo el corte intermedio y deja los dos extremos. Esto preserva la ventana. La sustitución del último piso por la parte $a+b$ contabiliza exactamente la única aparición conjunta de las dos marcas al borrar ordinarios reales. Fuera de ese piso las dos marcas aparecen separadas. Las frecuencias de sus incrementos y de los doses ordinarios quedan fijadas por las ternas, y la masa fija la cantidad de unidades. El límite de cada proyección de (1) resulta de la parte opuesta en la escalera.

Cuando $pq$ evita las dos marcas del núcleo, la lista ordinaria inicial admite los saltos de una o dos unidades hasta $(n-\delta-i-j)w$. En ese rango el exceso de corte sobre $sw$ es a lo sumo $w\le a$ para la pared de $p$. Después se usa $L=(n-\delta-j)w+a$. El límite superior $s\le n-1$ y $\delta+j\le2$ dan $L\ge sw$. El límite inferior $s\ge n-\delta-i-j+1$ da $L-sw\le a+(i-1)w\le a$. Así el rectángulo de la pared contiene la proyección del piso. Para $q$ se usa el orden intercambiado y el peso $b$.

Si $pq$ pasa por $u$, esta marca sola da la clase final en ambas paredes. La otra recibe a lo sumo un ordinario. Quedan al menos $n-1$ ordinarios en las clases iniciales y los saltos anteriores bastan para ambas paredes. El argumento conserva en los dos casos la longitud exacta de arista $W-d$ para $d>0$. Cuando $d=0$ basta la inclusión en la arista de largo $W$. Para $n=1$, las dos marcas externas están fuera de la recta del núcleo, porque ya contiene tres puntos. Se aplica la variante de dos exteriores de [CUBO](../h-salto/CUBO.md).

Para el corolario asintótico, las cuatro marcas no son colineales. Si no hay pareja pesada en una secante, cada secante tiene dos marcas y la menor de ambas pesa menos que $w$. Valen $K\le3$ y $S\le6$. La proyección de cuatro marcas y [SECANTES_LOCALES](SECANTES_LOCALES.md) completan ese caso.

## Comprobación de la tabla

Recalculé por sustitución directa los márgenes $\sum_s\lfloor c_s/2\rfloor-\lfloor F/3\rfloor$. En orden creciente de $H_u$ y luego $0\le H_v\le H_u$ obtuve estas listas.

| $n$ | Márgenes |
|---|---|
| 2 | 0 |
| 3 | 0, 0, 0 |
| 4 | 0, 1, 0 |
| 5 | 1, 0, 1, 1, 1, 0 |
| 6 | 1, 2, 1, 1, 0, 1 |

El mínimo coincide en las cinco filas. La conclusión sin umbral de tamaño requiere la pareja pesada. El argumento asintótico no da un umbral efectivo.
