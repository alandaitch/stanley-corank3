# Cota por el tercer rayo con pesos arbitrarios

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea `N=L∪R` simple de rango tres. Supongamos que `R` está en posición general y tiene al menos tres puntos. Para cada anfitrión `u` de la recta, sean `B_1(u) ≥ B_2(u) ≥ B_3(u) ≥ …` los pesos de los rayos que forma en R, completados con ceros. Sea `g` el máximo común divisor de los pesos exteriores. Ordená los anfitriones por `B_2` creciente. Si para cada par consecutivo `u,v` en ese orden se cumple

```
a(v) ≥ max(0, B_1(u)−B_1(v), B_3(u)−g),
```

vale la Conjetura A literal. El primer anfitrión y los puntos libres pueden pesar cualquier cosa.

*Prueba.* En cada fila de la recta poné el mayor rayo primero y el segundo al final de los rayos. Los demás pueden ir en cualquier orden entre los dos. Si queda una clase de L, va después de todos los rayos. Hay al menos dos rayos porque cada uno reúne a lo sumo dos exteriores.

Sea `V=a(R)`. En una transición de `u` a `v`, el total V está disponible en la fila anterior pues v todavía pertenece a la clase de la recta. Cualquier otro corte pedido b cumple

```
B_1(v) ≤ b ≤ V−B_2(v) ≤ V−B_2(u).
```

Si `b ≤ B_1(u)`, sirve el primer corte de u. Se pasa a lo sumo en `B_1(u)−B_1(v)`. Si b es mayor, tomá el primer corte que lo alcanza. Como máximo se llega al principio del rayo final, por la desigualdad de la derecha. Cada uno de esos saltos intermedios mide a lo sumo `B_3(u)`. El pedido avanzó al menos g desde el corte previo. Por eso el exceso es a lo sumo `B_3(u)−g`. Ambos casos cumplen el [Lema 4](../../RESULTADO.md).

Tras el último anfitrión aplica [la unión al máximo](../iguales/RESULTADO.md) y los libres se anteponen por [E2, P2](../../avances-2026-11-30/herramientas/RESULTADO_2.md). Si solo hay libres, usá siempre el mismo orden exterior y la clase de la recta al final. ∎

**Cota sin elegir órdenes.** Sean `x_1≥x_2≥…` los pesos exteriores. Alcanza con pedir

```
a(v) ≥ max(x_2, max_u B_3(u)−g)
```

para todos salvo un anfitrión que minimice `B_2`. En efecto, `x_1 ≤ B_1(v)` y `B_1(u) ≤ x_1+x_2`. En particular, si cada anfitrión aloja a lo sumo dos pares, entonces `B_3(u) ≤ x_1`. Se puede usar `max(x_2,x_1−g)`.

Un límite que solo usa los pesos exteriores es

```
B_3(u) ≤ min(x_1+x_6, x_2+x_5, x_3+x_4),
```

con pesos faltantes iguales a cero. Para verlo, tomá los tres mayores rayos y completá los individuales con ceros. Para cada `j=1,2,3` descartá los rayos que contienen alguno de los primeros `j−1` puntos. Quedan al menos `4−j` parejas disjuntas, con ambas entradas de peso a lo sumo `x_j`. Entre las `2(4−j)` entradas de esas parejas hay una de peso a lo sumo `x_{7−j}`. Su pareja pesa a lo sumo `x_j+x_{7−j}` y al menos `B_3(u)`. Con solo dos rayos el tercer peso vale cero.

La [revisión independiente](REVISION.md) comprueba la condición local. Para [dos pesos exteriores](BINARIOS.md) basta el segundo peso más grande de R, cualquiera sea el número de rayos grandes. El [teorema RP](../../avances-2026-12-04/w2-fichas/RESULTADO.md) y la [construcción sobre dos listas](../../continuacion-ponderada/raiz/DOS_LISTAS_EN_UNA_RECTA.md) son antecedentes con otras cotas y otras elecciones de excepciones.
