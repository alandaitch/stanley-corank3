# Errata de Parejas de altura impar

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

En [Parejas de altura impar](PAREJAS_IMPARES.md), PIQ, §6,
la primera estimación de $\min(n_i,n_{i+1}+2)$ asignaba una
sola unidad de pérdida al pasar de $r_i=1$ a $r_{i+1}=0$.
Puede haber tres si las dos alturas comunes son iguales.
Lo mismo afecta el párrafo que empieza «Para la estimación
de (6)» de la [revisión inicial](REVISION_PAREJAS_IMPARES.md).

Se conserva (6) de PIQ con el argumento siguiente.
En cada intervalo de $e_i$ constante y para $i$ anterior
a su final, se tiene
$$
           \min(n_i,n_{i+1}+2)\ge n_{i+1}-3{\bf1}_{r_i>r_{i+1}}
$$
por $b_i\ge b_{i+1}$. Hay a lo sumo dos descensos de $r$
entre esos pares de índices. En efecto, las parejas de
altura común impar forman a lo sumo dos intervalos.
Se eligen en orden las primeras disponibles de altura
al menos tres. Una interrupción por las piezas no cuenta
como descenso al cambiar $e$. Cuando la altura baja de
tres ya no quedan parejas elegibles.

La última pareja tiene $n=0$ porque se completa con una
columna vacía. Por eso, al sumar en (5), el término que
la usa como pareja siguiente, si figura, no requiere ninguna
pérdida para acotar por abajo el cuádruple del sumando por
esa altura cero. Quedan a lo sumo $(W-3)/2$ términos, pues
hay $(W+1)/2$ parejas. Cada redondeo a múltiplo de cuatro
cuesta a lo sumo tres. Se omite al inicio de cada intervalo
una altura a lo sumo $s$, y hay a lo sumo $m$ intervalos.
Usando $2\sum n_i=A-72g-h-6\beta$ se obtiene
$$
 \begin{aligned}
 8T
 &\ge A-72g-h-6\beta-2ms-2\left(6+3\frac{W-3}2\right)\\
 &=A-72g-h-6\beta-2ms-3W-3 .
 \end{aligned}
$$
Esto basta para (6), cuya última constante es $-4$.

El resto de la deducción de PIQ1, incluidos (7) y el control
finito, se mantiene sin cambios. [Prefijos impares](PREFIJOS_IMPARES.md)
usa los §§4–5 de PIQ y cuenta sus propias pérdidas de capacidad
en su §6. Se puede seguir citando PIQ1 con esta corrección.

El [control auxiliar](control_errata_de_parejas_impares.py)
prueba la desigualdad local y la estimación total en perfiles
sintéticos. Se reproduce el [registro](errata_de_parejas_impares.log)
con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_errata_de_parejas_impares.py
~~~
