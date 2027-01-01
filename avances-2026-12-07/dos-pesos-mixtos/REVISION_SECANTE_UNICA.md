# Revisión de la secante única

13 de diciembre de 2026. Instancia independiente de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Dictamen favorable a [SECANTE_UNICA](SECANTE_UNICA.md). Revisé a mano la extensión del tablero de [SECANTE_FINAL](SECANTE_FINAL.md).

## 1. Reservas en el límite

Cada marca exterior a la secante tiene al menos $g$ grupos distintos por los $g$ puntos de la recta. Esto justifica quitar esos ceros aun cuando no quede ninguno. En la región de ancho $O_r(K)$ cerca de $k$ los pedidos de una torre están separados por al menos $(k-O_r(K))/K$, que tiende a infinito. El argumento por bloques limita el desplazamiento allí a $2r$. Las marcas de $C$ tienen holgura divergente. Solo la primera etiqueta de una marca exterior puede tocar o pasar $k$. Si ocurre, $g\ge n/K-2r$ deja lugar para todas al truncar. La condición de una por lado es automática con dos marcas fuera y una de cada lado.

## 2. Las dos escalas de restantes

Al quitar de la cuenta el punto posible en $F$ de cada restante activa, el universo se reduce a $k$ ordinarios. Se obtiene (2) sin término en $g$. Los saltos de las ofertas superiores siguen acotados. Si un nivel sobrevive a su primer pago regular, $v\ge f_i/K$ diverge. La cota cuadrática de pagos posteriores menores que $k$ deja la diferencia de restos indicada en §3. Los pagos simultáneos iguales a $k$ no gastan crédito.

Con margen cuadrático las pérdidas regulares son $O_r(n+K^2)$, al contar las filas omitidas por los saltos a lo sumo una vez y cobrar la longitud del prefijo por omisión. Las salidas cuestan $O_r(nK)$ y el área restante en un primer fallo sería $O(nK)$. Todo es de orden menor que el margen. Con pocas restantes, los recuentos de incidencias dan $K=O(\sqrt e)$ y $n=O(e)$. En el caso que requiere recuperar el desplazamiento se mantiene la proporción positiva de restantes de cada tamaño mínimo fijo. La constante en la cota de Cauchy puede ser la misma porque el término descartado es $o(nK)$ para cada tamaño fijo. Se usan las mismas rondas y rectángulos de [TORRES_DISPERSAS](TORRES_DISPERSAS.md). Las filas truncadas no cambian el atraso hasta el piso $k$. Allí se asignan de una vez todos los pedidos pendientes.

## 3. Tres zonas y último paso

La única zona que pierde masa tiene origen fijo. Las demás conservan la masa y sus cortes tienen la traslación prescrita. La unidad que suelta una parte al disminuir queda del lado correcto para conservar los testigos. Hay a lo sumo dos corridas por parte especial. Se puede excluir el último piso de las reposiciones por su coste en la estimación del atraso.

En el piso $k$ cada extremo lleva a lo sumo una unidad adicional. Vale lo mismo para todo prefijo de la izquierda y todo sufijo de la derecha. Las ventanas hacia el tramo de $F$ se verifican desde el extremo respectivo. Para cuatro marcas con una terna y $C$ de dos marcas, la escalera de las tres colineales se agranda al sumar el peso exterior a la letra central. La proyección elegida es la de los dos ejes de esa escalera. Esto permite situar una torre a cada lado y completa los casos de §6.

El ejemplo de la tabla sin diagonal produce exactamente los dos grupos de torres sin holgura que motivan la separación. El resultado sigue exigiendo $K=o(n)$.
