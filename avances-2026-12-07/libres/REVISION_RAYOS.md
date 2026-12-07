# Control de la pila de rayos de la configuración 175

7 de diciembre de 2026. Revisión por otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen.** La pila de [rayos.py](../gp5/rayos.py) es válida en todo el cono escrito en `hipotesis`. La cuenta funciona incluso cuando el peso de `r4` supera al de `r0`. Esta revisión cubre la pila y sus hipótesis. Por sí sola no cubre una cámara.

Llamo `x_i` al peso de `r_i` y `y_i` al de `u_i`. Los pesos son positivos. Se pide

- `x0 ≥ x1 ≥ x2 ≥ x3`.
- `y0, y4, y5, y6 ≥ x4`.
- `y1 ≥ x1 − x2` e `y2 ≥ x0 − x1`.

No se compara `y3` con otro peso.

## Prueba por cortes

El Lema 4 pide que cada corte propio `b` de la etapa siguiente tenga un corte propio `a` en la etapa actual con `0 ≤ a − b ≤ δ`. La ventana `δ` es el peso del punto que se borra en la etapa siguiente.

En las primeras cuatro etapas la ficha `4` acompaña al rayo `0`, después al `1`, al `2` y al `3`. El resto de la recta queda al final. En cada transición un corte baja en `x4`. Los demás quedan iguales.

Sea `T = x0 + x1 + x2 + x3 + x4`. Al pasar de `u6` a `u0`, los cortes pedidos son `x0+x1`, `T−x4` y `T`. Los testigos son `x0+x1`, `T` y `T`. En los dos pasos siguientes se reemplaza el primer corte por `x0+x2` y después por `x1+x2`. Las bajas son `x1−x2` y `x0−x1`. El segundo corte sigue en `T−x4`. El tercero, `T`, desaparece en la etapa de `u2`.

Al pasar de `u2` a `r1`, los cortes `x2` y `x2+x3` tienen el mismo testigo `x1+x2` porque `x3 ≤ x1`. El corte restante `x2+x3+x0` usa `T−x4`. En la cola de puntos de `R`, cada fila se obtiene de la anterior suprimiendo su primera clase unitaria. Cada corte pedido tiene testigo desplazado en toda la ventana. Quedan dos puntos. La pila empieza en `L` y admite todos los puntos libres por el Lema F.

## Control por otro método

[revisar_rayos.py](revisar_rayos.py) toma solamente la pila de `rayos.py` como dato. Rehace las incidencias del cuadrángulo con el XOR de los índices de las aristas. Los pares que usan `r4` se asignan al anfitrión privado. Comprueba particiones, colinealidad y rango.

Para los pesos usa la clausura del cono. Sus doce parámetros no negativos son las tres diferencias de `x0` a `x3`, los pesos `x3` y `x4`, y las siete holguras de las cotas de `y`. Para `y3` la cota inferior es cero. Poner un parámetro en uno y los demás en cero da un generador. El programa exige para cada corte **un mismo testigo en los doce generadores**. Por linealidad de las dos desigualdades, el mismo testigo vale en todo el cono. Este control no usa z3 ni las fórmulas de cobertura del autor.

Resultado de la ejecución con `python3 -B revisar_rayos.py` desde esta carpeta. Hay 10 etapas y 26 cortes pedidos. Todos tienen testigo. Los índices empiezan en 1.

| Paso | Índice de cada testigo en la fila anterior |
|---|---|
| `u3 → u4`, `u4 → u5`, `u5 → u6` | 1, 2, 3, 4 |
| `u6 → u0` | 2, 4, 4 |
| `u0 → u1` | 1, 2, 3 |
| `u1 → u2` | 1, 2 |
| `u2 → r1` | 1, 1, 2 |
| `r1 → r2` | 1, 3 |
| `r2 → r3` | 2 |
