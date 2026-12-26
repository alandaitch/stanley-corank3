# Revisión independiente de los bloques con pesos separados

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [BLOQUES_SEPARADOS](BLOQUES_SEPARADOS.md). Revisión a mano de la prueba final. Durante la redacción también sugerí usar la separación en la suma de las marcas.

- El bloque $j+1$ se usa hasta $i=r-2j$ como máximo. El término adicional cubre todos los retrocesos de su inicio. Al incluir el redondeo inicial queda la cota $2kM+k(r+1-k)w$ para el último inicio.
- Con $2k$ marcas en los primeros $k$ bloques, la separación ahorra $\binom{2k}2w$ frente a usar solo el mínimo. Con $2k-1$ marcas ahorra $\binom{2k-1}2w$. En el segundo caso el incompleto precede a una pareja fusionada y supera o iguala $2B+w$. Así $B\le D$. El último bloque no lleva ningún ordinario en ese caso. Al restar se obtiene exactamente la cota $F(k)$ del texto. Para $r=2k+1$ la holgura es $(k-1)(k-2)w$. Para $r$ mayor crece a razón $D+(1-k)w$ con $k,D$ fijos.
- En la ventana, una pareja sin la marca de peso $b$ y de masa al menos $b+t$ da dos marcas de peso al menos $t+w$. Si la primera parte nueva de índice $j$ no llega a esa cota, las $2j-2$ marcas indicadas ocupan los primeros $j-1$ bloques. Cuenta también la segunda parte de un bloque abierto porque es de masa a lo sumo la primera. De ahí la congruencia de los prefijos. Si el bloque de $b$ precedía al prohibido, la diferencia es $c-t$ módulo $w$ aun con unidades añadidas. El residuo pedido no excede $c-t$. Si era el mismo bloque, no hay retroceso.
- Verifiqué la reserva en paridad par, la retícula tras retirar la última marca y la capacidad ordinaria con $T=r$. En $n=12$ la cota usada alcanza justo. Los casos de una y dos marcas tienen la cobertura del sufijo indicada en [POSICIONES_PAREJAS](POSICIONES_PAREJAS.md).
- En el ejemplo de §6 la tercera masa total es $197$ y el espacio propuesto en el intento fallido sería $162$. Las dos fusiones provienen de ternas que solo comparten la primera marca.

La prueba usa la separación de los pesos y la cota de tres puntos por recta.
