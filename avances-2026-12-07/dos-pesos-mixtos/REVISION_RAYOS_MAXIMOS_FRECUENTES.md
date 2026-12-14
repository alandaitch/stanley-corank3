# Revisión independiente de los rayos máximos frecuentes

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [RAYOS_MAXIMOS_FRECUENTES](RAYOS_MAXIMOS_FRECUENTES.md). Revisé a mano el reparto de columnas, la compatibilidad de las listas binarias y la aplicación de [BANDAS_BINOMIALES](BANDAS_BINOMIALES.md), abreviada BB.

## 1. Coste inicial

Si $B>10n$, se conservan al menos dos centros reales entre los grandes y los binarios pequeños apartados. La suma de cargas de estos últimos es menor que $2l$. La longitud $n-1$ se paga con unos liberados y las otras tres longitudes superan a cada carga pequeña. Completando con cargas de uno dan la mayoración requerida. El coste $G$ de los cuatro saltos incluye tanto las cargas conservadas como las libres que se usaron. Así quedan exactamente $B-G$ unos de ese origen.

Una columna artificial de altura $h$ agrupa $l$ listas completas de alturas de uno a $h$. Los grupos unitarios adicionales completan los $n$ lugares de la partición y no añaden entradas positivas. El coste de la columna sobrante está acotado por $l\binom{H+2}3<n/100$. Tiene menos de $n$ entradas positivas y todas las alturas menores que su máximo. Sus saltos son distintos y sus longitudes no superan el coste. En particular no coinciden con los cuatro saltos de §2.1. Como $2G/n<4$ y $2R/n<1$, alcanza el cardinal de esos cuatro saltos para la cota con piso.

Con $B\le10n$, alargar la mayor longitud cuando $0<B<n/5$ da una diferencia binaria de masa $B$. Toda lista de cargas con esa suma se puede realizar sobre esas filas disjuntas. Para $n/5\le B\le3n/4$ basta la longitud única y el piso no supera uno. Para $3n/4<B<n$ el resto tras descontar $\lfloor0.55n\rfloor$ queda entre $0.20n$ y $0.45n+1$. Ambas longitudes superan las cargas y no tocan la columna inicial. Para $n\le B\le10n$ las dos a veinte longitudes cerca de la media también superan las cargas. Si $R>0$ la columna inicial da el salto extra que podría exigir el redondeo de $2(B+R)/n$. Las cargas cero no afectan ningún estado.

## 2. Listas de un bloque

Cada grande tiene una fracción mínima $\min(\eta,\gamma/2)$ de grupos de tamaño máximo respecto de $n$. Incluye los binarios grandes y las columnas artificiales. Las cotas individuales de coste y el resto total de orden $n^2$ dan una cantidad de orden $n$ de grandes.

Entre las de una misma altura se necesitan a lo sumo $O_H(n^{1/2})$ celdas. Se puede escoger una subfamilia creciente con el límite uniforme pedido. Cada grupo máximo aporta uno a la cantidad de entradas de cada valor de cero a $h$. Así se obtiene separación positiva entre todos los $y_j$ y también respecto de cero y uno en los extremos. El caso $h=1$ admite una sola lista sin umbral interior.

El número de prescripciones y prohibiciones originales es acotado antes de elegir $m$. Una vez fijado $m$ sigue siendo acotado el de todas las listas. Se pueden elegir las dos últimas longitudes a lados opuestos de la media y a distancia proporcional a $n$ de la media común con las cargas, porque el límite está en el interior del intervalo elegido. La suma exacta permite evitar a la vez las prohibiciones directas y reflejadas. La concavidad de las sumas parciales centradas da un margen de orden $n$ en todos los índices propios. Los desvíos acumulados de las cargas son $o(n)$ pues $m$ es fijo.

Las listas binarias tienen $m$ saltos y $m$ columnas cada una. Desde el último salto de una lista todas sus entradas de fila son uno. Hasta el primer salto de la siguiente sus entradas son cero. Por tanto, en cada paso hay a lo sumo una lista que pueda variar entre ambas filas. El prefijo de las listas ya completas difiere de su suma total en una constante común a ambas filas. Esto conserva (P) al sumar las tablas en las mismas columnas, también cuando un salto de una lista sigue inmediatamente al último de otra. El anidamiento de los soportes da exactamente las cargas de cada nivel.

## 3. Techo de la última fila

Los $2m$ centros o columnas de base cero extraídos tienen altura común $h$ y coste $E\le mhn$. Aportan $2mh$ saltos distintos entre sí y de $S$. Por tanto
$$
 |P|+|Q|\ge\lfloor 2F/n\rfloor+2mh
 \ge\lfloor2(F+E)/n\rfloor .
$$
Por disjunción, $k$ es no decreciente desde cero. El entero $n-1$ menos ese último piso es $\lceil M\rceil$. Se obtiene el tope exacto que permite BB. Por las sumas de costes se tiene $\sum k_r=nM/2$. Tanto $k_r-r$ como $Mr/n-r$ están acotados uniformemente. La cantidad de columnas restantes es de orden $n$. Los pasos de borde cumplen la alternancia y se aplican todas las hipótesis de BB.

La longitud $n-1$ al comienzo cuando se retiraron binarios garantiza la pared en todas las filas positivas. Se pueden reinsertar por refinamiento. La conclusión mantiene $H,\eta$ fijos y el peso exterior común. No cubre columnas de altura mayor que uno sin la condición de frecuencia.
