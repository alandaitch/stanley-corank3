# Revisión independiente de LIMITE_DE_INTERVALOS

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [LIMITE_DE_INTERVALOS](LIMITE_DE_INTERVALOS.md), incluida la construcción de siete colores.

- Cada rama del mínimo de AI añade una posición adyacente a un extremo, ausente del conjunto del intervalo menor. Esto da los conjuntos interiores por inducción, también cuando hay empate. En cada producto los extremos y las posiciones interiores son distintos. Por tanto los exponentes por color no exceden sus multiplicidades. La hipótesis de sumas distintas hace inyectiva la sustitución en ese espacio de polinomios. El cambio de variables posterior es invertible.
- Con un color por punto, las tres posiciones de un monomio de grado tres determinan sus extremos. Los coeficientes fijan cada conjunto interior. Dos huecos consecutivos de una recta dejarían entre ellos un tramo no vacío de ella, con ambos vecinos interiores de los extremos elegidos fuera de la recta. Esto contradice la recurrencia. Las adyacencias internas usadas por rectas distintas son disjuntas.
- Con rectas de hasta tres puntos, un conjunto interior de cardinal al menos dos produciría un monomio de grado al menos cuatro con coeficiente positivo. Las repeticiones de color pueden sumar coeficientes, pero no cancelarlos. Por ello cada celda positiva paga una sola terna de colores.
- Las diferencias ordenadas de $0,1,3$ dan $\pm1,\pm2,\pm3$ módulo siete. Cada par de colores determina una sola terna. En ella dos de los índices $p,q,p+q$ determinan el restante por suma o resta, sin exigir que $m$ sea primo. Ningún par de puntos se repite. Las demás rectas son pares. Hay $7m^2$ ternas y la base $m+1$ distingue las sumas con multiplicidades hasta $m$.
- Una adyacencia que recibe una celda tiene dos colores distintos. La tercera posición solo ofrece $m$ alternativas. Fijada esa posición se conocen las tres y, por orden, una única celda. Aun asignando libremente los empates el máximo es $(7m-1)m$, inferior en $m$ a lo requerido.

La obstrucción vale para la recurrencia y la identidad numérica de AI en una palabra única. No refuta la conjetura de Stanley.
