# Intentos que no salieron y motivo

| Intento | Qué pasó | Motivo |
|---|---|---|
| Secciones del ideal del teorema A en los seis ejes, con la primera cadena al final. | Pegan en 3.172 pares (espacio, punto) sin puntos del infinito (`barrido.log`). Fallan en la grilla $m\times n$ con el punto del infinito de las columnas, $m\ge5$. | Hay $m$ rayos de tamaño $n$. Solo las columnas tienen $n$ puntos. $R_{n-2}$ queda chico. |
| Criterio lateral (primera cadena al final). | Lo redescubrimos. Ya estaba en `local/PARED_EN_NUCLEO_SIMPLE.md`. | No es nuevo. |
| D′ aplicado a $N$ con conteos firmados, sin poda. | Falla en $a=30$ en grillas $5\times5$ y $4\times7$ con punto del infinito. | Los niveles nulos $H-1,\dots,a-1$ siguen activos y piden demasiadas filas. |
| D′ sobre $N$ con poda de niveles nulos. | Funciona en todos los casos probados. Coincide con el tablero de rayos previo. | No es nuevo. Falta prueba general. |
| Dicotomía: presupuesto del tablero o criterio lateral. | 411 perfiles del barrido quedan fuera del presupuesto y el lateral los cubre. Pero $TD(t,q)$ en $AG(2,q)$ con $t\ge0{,}7q$ escapa a ambos (`familia_td.log`). | El presupuesto pierde $J(g_2-1)$ en los huecos. El lateral necesita rectas largas que no sean rayos. |
| Conos disjuntos de triángulos iguales (un tetraedro por recta). | Densidad máxima cercana a $1/2$ para lados grandes. | Triángulos de igual orientación no teselan. Un plano proyectivo pide densidad cercana a uno. |
| Pared de $TD(t,g)$ con distancia constante en cada cuadrado $g\times g$. | El histograma de niveles coincide, pero las distancias no. | Una celda del cuadrado de nivel 1 está a distancia $g-u$ de la marca más próxima, no a distancia 1. |
| Pila de contracciones con $p$ primero, para la grilla con punto del infinito. | La primera escalera no cabe en la de $p$. | Las unidades consecutivas exigen cortes de $p$ a distancia uno. Los cortes de $p$ distan $g$. |
| Torres con filas idénticas para rayos desiguales. | No se aplica. | Los bloques de ancho distinto rompen la división en cuadrados. |

Las fallas afectan solo a esas construcciones. Ninguna es un contraejemplo a la conjetura de Stanley.
