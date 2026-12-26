# Revisión independiente de CUATRO_COLORES_TERNAS

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [CUATRO_COLORES_TERNAS](CUATRO_COLORES_TERNAS.md), incluidas las cuatro frecuencias simultáneas y la transición a los pisos de $B$.

- Los pares entre $A$ y cada clase $V$ dan $\sum_{e\ni V}X_e\le a|V|$. Las partes enteras caben con extremos disjuntos. Al compartir una letra opcional, los dos restos suman a lo sumo $a$, lo que permite la elección sucesiva en cada camino. Un ciclo solo puede ser el triángulo con una letra libre por clase. Entonces $b+c+d=2\sum k_e+3$. La cota del emparejamiento en cada contracción real de $A$ da $\sum r_e\le a$. Se pueden ordenar los pisos vacíos de opcionales al principio y reservar $CD$ para el final.
- Las aristas $CD$ de todos los caminos son disjuntas. Una letra de $C$ o $D$ de grado dos ya está marcada. En un camino con arista $CD$ solo se alcanza otra letra de esas clases pasando por una de $B$ y usando las dos aristas restantes. Sin arista $CD$, tener dos letras pendientes en la misma componente obliga al camino $C,B,D$. Es único si existe. Al borrar su punto central primero, sus dos extremos quedan juntos. Las demás parejas pendientes usan componentes distintas que se pueden orientar por separado. La cuenta total de pares disponibles es $\min(c,d)$.
- En el triángulo, dos pisos activos sucesivos tienen un solo corte interior cada uno. Si retrocede, el corte viejo queda a distancia a lo sumo $\alpha$ por la letra común. Si avanza, el final del intervalo queda al alcance. La última pareja $CD$ queda consecutiva con cualquier elección del primer pivote de $B$.
- Desde el último piso de $A$ se conserva la lista abierta salvo la letra que se borra. Un corte nuevo que dividía una pareja previa usa su final antes del borrado o su inicio después. En ambos casos la ventana alcanza ese extremo porque el peso borrado es máximo. También sirve al quitar el centro de $C,B,D$. Las parejas marcadas restantes siguen consecutivas al suprimir las demás letras de $B$. Hay $b\min(c,d)$ lugares para las $Y$ fusiones, suficientes por los pares $BC$ y $BD$.
- La corrección de la serie por pareja solo depende de los tres pesos. Las fusiones de cada tipo superior suman $ak_e+r_e$ y las del tipo restante suman $Y$. Se cubren también restos nulos, empates de pesos y pisos finales sin cortes propios.

La prueba admite cualquier frecuencia realizable bajo las hipótesis de cuatro clases y ternas de colores distintos. No se usó cómputo.
