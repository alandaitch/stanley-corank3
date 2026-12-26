# Revisión de la cota por el tercer rayo

7 de diciembre de 2026. Otra instancia de Codex revisó la construcción del autor. Ningún humano revisó este texto.

La cota propuesta alcanza. Sean `x_1≥x_2≥…` los pesos de los exteriores en posición general, V su suma, g su máximo común divisor y `B_i(u)` las masas de los rayos exteriores del anfitrión u en orden decreciente. Tomá cero para índices ausentes. Suponé al menos tres exteriores. Hay al menos dos rayos porque cada uno reúne a lo sumo dos puntos. Para menos exteriores sirve [el caso pequeño de la construcción anterior](../iguales/RESULTADO.md).

Se borran los anfitriones por `B_2` no decreciente. El primer rayo pesa `B_1`, el último `B_2` y entre ellos van los demás en cualquier orden. La clase restante de L va al final si existe. Sean u y v consecutivos. La hipótesis local suficiente es

```
a(v) ≥ max(0, B_1(u)−B_1(v), B_3(u)−g).
```

En efecto, si se pide el total V, es un corte propio en u porque todavía queda v. Los otros pedidos b verifican

```
B_1(v) ≤ b ≤ V−B_2(v) ≤ V−B_2(u).
```

Para `b≤B_1(u)` sirve el primer corte. Para b mayor, el primer corte que lo alcanza llega como máximo al final del penúltimo rayo. Si no coincide, el pedido ya avanzó al menos g desde el corte previo. El exceso es entonces a lo sumo `B_3(u)−g`. Con dos rayos el segundo caso es vacío. Los empates no cambian la prueba.

Como `x_1≤B_1(v)` y `B_1(u)≤x_1+x_2`, basta pedir `max(x_2, max_u B_3(u)−g)` a todos salvo el primero. El exento se elige entre los mínimos de `B_2`. Se puede omitir del máximo de `B_3` el último anfitrión.

Para filas fijas, la condición necesaria y suficiente en el paso u a v es que `a(v)` alcance el máximo, sobre los pedidos b, de la distancia al primer corte anterior mayor o igual que b. Es el [Lema 4](../../RESULTADO.md). La cota local de arriba puede ser estrictamente mayor.

Los libres se anteponen por [E2, P2](../../avances-2026-11-30/herramientas/RESULTADO_2.md). Si solo hay un anfitrión, ordená los libres primero, separando sus rayos en puntos individuales y conservando la clase de L al final. Si no hay anfitriones, repetí un mismo orden de exteriores. Al terminar se aplica [la unión al máximo](../iguales/RESULTADO.md), válida para cualquier orden de la última fila.

La cota exterior `B_3≤min(x_1+x_6,x_2+x_5,x_3+x_4)` también es correcta. Para cada `j=1,2,3`, dentro de los tres rayos mayores siguen disponibles al menos `4−j` rayos sin puntos de rango menor que j. Sus `8−2j` entradas, usando ceros distintos para completar los rayos individuales, tienen rango como mínimo j. La última en orden de pesos tiene rango al menos `j+(8−2j)−1=7−j`. En el rayo que la contiene, la otra entrada pesa como máximo `x_j`. Esto da las tres cotas, aun con empates. Si no hay tres rayos, basta `B_3=0`.
