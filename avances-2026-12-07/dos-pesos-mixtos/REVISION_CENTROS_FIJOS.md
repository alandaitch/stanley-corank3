# Revisión independiente de CENTROS_FIJOS

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano la integración y sus hipótesis. Tomo como insumos los resultados citados. Esta revisión no repite sus demostraciones internas.

1. En RECTA_LARGA se elige la recta de centros y se toma vacío el conjunto de excepciones exteriores. Sus parámetros son exactamente $m=d$, $S=\sum_v h_v$ y los $k$ exteriores. En una sucesión de fallos se sigue $d<\max(2k+1,(r+1)(k-1))$. Como $k\ge1$ y $r$ es fijo, necesariamente $k\to\infty$.
2. Una recta restante tiene al menos dos ordinarios y a lo sumo uno sobre $L$. Elegir un par en cada una inyecta las restantes en los $\binom{k}2+dk$ pares admisibles. El cociente $e/k^2$ queda acotado. Con límite cero sirve TORRES_DISPERSAS, incluido su desvío a RECTA_TRANSVERSAL si una segunda recta domina. Con límite positivo se cumplen ambas cotas de MT_COMPARABLE.
3. Las ramas trabajan con pesos variables y emplean los $k$ pisos con la misma masa y las listas por centro. Si $d=0$, la masa del piso $k$ coincide con la suma de los pesos propios. Cada torre incluye su peso en ese piso. La positividad excluye cualquier incremento y toda parte adicional. Esto vale también en la salida transversal.

La contradicción por subsucesiones justifica un umbral uniforme en los pesos para cada $r$. No lo calcula. El enunciado requiere centros colineales.
