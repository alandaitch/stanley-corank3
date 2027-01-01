# Revisión del tablero con una exterior final

13 de diciembre de 2026. Otra instancia de Codex, de la misma familia que el autor. Ningún humano revisó este texto.

**Dictamen favorable.** El tablero de [EXTERIOR_H](EXTERIOR_H.md) realiza el pegado prometido. El corolario para $H_2\le B+1$ se deduce a mano, aun si un rayo supera en tamaño a la exterior elegida.

## Cadena y pegado

Cada secundaria de $Q$ es una exterior distinta de $M$ o un rayo de tamaño al menos dos. Si $g_f=1$ se omite ese rayo de la lista de rectas. Los rayos distintos de $f$ aportan exactamente $z_{i+1}$ en el nivel $i$. Los $z_i$ positivos decrecen estrictamente y $z_1\le k$. Al retirar sus filas se pierden, por encima de los pagos,
$$
 \sum_{i\ge1}z_i-2z_2-\sum_{i\ge3}z_i=z_1-z_2.
$$
La cuenta incluye la cadena vacía y $z_1=k$. Restando esta cantidad del margen de todas las secundarias queda $e-1+[g_f\ge2]$.

Al reponer la cadena, las filas garantizan capacidad $W-s$ por piso. Para $\lambda_s\ge2$, algún rayo distinto de $f$ mide más de $\lambda_s$, de donde $s\le z_{\lambda_s}\le W-g_f-\lambda_s$. Ningún ladrillo llena el piso. La regla del [Lema 4 de RY](../../avances-2026-11-29/rayos/RESULTADO.md) conserva el forzado al final mientras vive. El conteo de partes de tamaño al menos $i+1$ da $R_i$, suficiente para el balance. La parte alta de la torre de umbral dos termina en $z_2\le k$ y coincide allí con la última parte de cada piso. En la baja solo hay descensos $1,0$ y ceros. Esto da ambas inclusiones del pegado y permite la dilatación independiente.

## Créditos y cierre

La cuenta de incidencias fuera de $M$ conserva la cota para los créditos. La unión de las tres rectas da $k\ge h+J'$ incluso si el mayor rayo restante es unitario, usando entonces ese punto. En un primer fallo con una fila de largo $k$ todavía libre quedarían al menos $p'-1$ filas menores. Así los largos libres son distintos y la cuenta de área subsiste. El posible hueco en $k$ solo reduce la multiplicidad superior.

Si no hay prefijo regular, la primera ronda termina el algoritmo. Para $b'\ge1$, la primera ronda paga $k$ en todo el prefijo regular y $D_1-k\le b'\beta_1-1$. La suma de impares limita los saltos estrictos a $\kappa_*-1$, compensando la posible unidad perdida del margen.

Con $f=4$, el prefijo ordinario llega al menos a $b'$ por la diferencia $H-\max(g_4,b'+1)$. Salvo pegado directo, [SALIDAS_H, §2](SALIDAS_H.md) da $C\ge b'+3$. Sus cuentas (3) y (4) admiten $J'-b'=0$ o $1$ con sumas vacías cuando corresponda. Para el cierre basta $b'\le B-3$ y $b'\le J'\le B-1$. Los tres primeros rayos siguen presentes en la cuenta de huecos. Esto justifica el reemplazo de parámetros sin suponer $b'\le J'-2$.
