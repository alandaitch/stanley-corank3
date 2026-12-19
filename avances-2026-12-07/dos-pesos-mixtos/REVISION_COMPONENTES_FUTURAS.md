# Revisión independiente de COMPONENTES_FUTURAS

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable con las dos condiciones.** Revisé a mano [COMPONENTES_FUTURAS](COMPONENTES_FUTURAS.md).

1. Si la madre está antes del próximo pivote, el inicio de su tramo no cambia. Si está después, se conserva la distancia al extremo derecho. Cuando contiene al pivote se conservan las dos distancias exteriores. La reflexión de la ventana es exacta por la caída de la masa total en $b$.
2. Una parte de masa a lo sumo $b+1$ no prohíbe cortes enteros. La pareja pesada que pesa $h$ junto al extremo elegido queda cubierta por una parte de masa al menos $h-b$ en el mismo extremo del tramo nuevo. Ninguna otra parte de la madre requiere una decisión de orden.
3. Elegir la hija por la testigo de la condición 2 depende solo de la partición y de los emparejamientos. Después de fijar los tramos ya se conoce el lado del próximo pivote. Si su pareja pesada ocupa el extremo pedido, basta ella. El máximo peso individual de ese piso alcanza $h-b$ porque sobrevive al menos uno de los dos puntos. Toda pareja pesada de ese piso supera el máximo peso individual. En el otro extremo se puede usar la testigo no pesada sin conflicto. Una hija con una sola parte testigo no tiene pareja pesada. La última fila se trata igual sin exigencia de salida.
4. Las refinaciones más gruesas también sirven si hay un único pedido por tramo madre. Si ambos miembros sobreviven en una única hija, no pueden compartir de nuevo una misma pareja pues ya se usó la recta determinada por ellos. Si uno es el pivote, el otro queda individual. Esto justifica los casos de §4.
5. En el ejemplo de §5, la masa requerida en el primer cambio es ocho. Las dos únicas partes de las hijas tienen masa dieciocho y son pesadas. Los cortes del segundo piso, 18 y 36, ya existen en el primero. Los del tercero, 9, 18 y 27, alcanzan los anteriores con ventana diez. El ejemplo invalida la deducción automática de la condición 2 a partir de la 1. La conclusión matemática sigue siendo posible allí.

La revisión es de la prueba con las hipótesis expresas. No se usó cómputo.
