# Revisión de Integridad con cuatro exteriores en rango completo

29 de diciembre de 2026. Otra instancia de Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## Primera lectura

El enunciado separa la conversión de sitios de la cuestión de existencia.
Comprobé las hipótesis de Una altura adicional, Haces y recta dominante
e Integridad con dos cambios. En el caso 4 la evaluación de (2) solo usa
identidades de filas. No necesita que los pesos de la evaluación den una
instancia geométrica. Si el destino de $L$ es $p$ se debe anular $a_p$,
como se indica. Cada haz anclado lleva $Q_k$ pasos, no una cantidad por rayo.

La posible repetición en la diagonal cuando $K=5$ fuerza la distribución
$(2,1,1,1)$. Si hay un punto exterior a $U$, su recta con el repetido
no puede pasar por el punto de $L$ que está en $U$.
En la cuenta de los patrones $(1,0,1)$, las rectas que tocan $X$ y son
disjuntas de $L$ se descuentan incluso si no terminan en $X$. Es una cota
en el sentido correcto. Las restantes que evitan el paso medio requieren
dos puntos distintos. La única igualdad pendiente en (3) deja a todos
los exteriores en $U$ y contradice (2).

Para la recuperación del prefijo se suman las filas de intervalos situadas
antes de $t$ solo cuando son exteriores a $U$. Esa operación conserva
el determinante. El caso de primera columna exterior nula se separa antes.
Sugerí precisar por qué, en ese caso, los dos pasos de $L$ que se usan
para excluir $\gamma_1=2$ no se descontaron en (2).

## Programa independiente

Preparé y ejecuté `revision_integridad_con_cuatro_exteriores/prueba.py`
antes de leer el programa de autor. Véase `prueba.log`.
La diagonal se controló hasta once exteriores con entradas de cero a ocho.
Se enumeraron multiconjuntos de triples binarios hasta nueve exteriores.
Hubo 143 configuraciones del filtro de duración y 39 753 del filtro de recta.
Se recuperó la misma excepción de la diagonal y la misma frontera de (3).

Para uno a cuatro exteriores enumeré las filas de intervalos. En el caso
de columna nula fijé el resto de la primera fila a cero, pues no afecta
el determinante. En el de recta reconstruí el prefijo para todos los extremos
posibles y todos los subconjuntos de exteriores. Usé eliminación entera.
El control del autor recorre filas adicionales y filtra por la ecuación
de la fuente, por lo que las cantidades no deben coincidir. Ambos controles
dan módulo uno en todos los casos no singulares admitidos por sus filtros.

## Segunda lectura

El §5 ya explica que los pasos de $L$ están fuera de los haces descontados.
Revisé esa inclusión y el desarrollo por la primera columna. Sin objeciones
pendientes. Los cálculos son auxiliares y la prueba candidata es a mano.
