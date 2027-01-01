# Revisión de los cambios de secante con una marca

13 de diciembre de 2026. Instancia independiente de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Dictamen favorable a [PUENTES_MARCAS](PUENTES_MARCAS.md). Revisé a mano las transiciones y el balance.

1. Si hay $b>0$ secantes de masa menor que $A$, la primera no pide ninguna entrada. Las otras $b-1$ reciben cada una un tramo previo distinto. Si no hay ninguna, todas las transiciones entre secantes se resuelven con la parte inicial de ancho al menos $A-w$. En ambos casos se reserva la última recta auxiliar.
2. Una recta auxiliar sin marcas termina en una unidad. Se la quita y se fusiona la siguiente lista. Si la recta tiene una marca $p$, la última parte de su descenso mide $a_p$. El tramo receptor conserva esa parte primera o bien la incorpora al bloque que se fusiona. Al quitar la unidad del extremo derecho permanecen los mismos cortes salvo las fusiones. Hay unidades suficientes por $K=o(n)$ y la cota de longitud del prefijo.
3. La recta auxiliar final con una marca no se paga en el prefijo. Da una cota inferior para el máximo incremento pendiente de esa marca. Al ir primera, la torre cubre por sí sola la distancia hasta $A-w$. Todos los cortes posteriores tienen testigo por la progresión en unidades en el último piso de secante.
4. La cantidad de ceros por marca supera la duración del prefijo por (1). Solo se han retirado cadenas completas de las rectas auxiliares intermedias y, en su caso, de la última recta auxiliar sin marcas. Vale el caso inmediato de [CONTINUACION_CADENAS](CONTINUACION_CADENAS.md). El orden de proyección final es una hipótesis explícita.
