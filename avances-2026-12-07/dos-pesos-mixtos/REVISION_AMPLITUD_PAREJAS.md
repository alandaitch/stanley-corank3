# Revisión independiente de AMPLITUD_PAREJAS

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [AMPLITUD_PAREJAS](AMPLITUD_PAREJAS.md) y su uso de PERFIL_BLOQUES, §5.

- El entero $E_i$ conserva todos los residuos en una misma fila. Las diferencias internas de los inicios siguen en $[M+2,M+2r+3)$. Cuando $E$ no cambia se mantienen exactamente los retrocesos de PERFIL_BLOQUES para las posiciones que siguen existiendo.
- En cada traslación, $C<2D+2r+6$ y $C\ge2D+2r+5$ dan $1<d<B-D-1$. La pareja trasladada empieza antes del inicio anterior. Llega desde allí a distancia $2B-d>M$ como mínimo. La individual trasladada alcanza más de una unidad por $B-d>1$. Así cubre también la posible prohibición de la segunda individual anterior del caso 2, incluso sin usar la identidad de esa marca. Para la primera posición, el inicio entero y el hueco de $C$ unidades antes de la nueva región marcada bastan.
- En cada tramo de $g+2$ parejas, la pareja adicional empieza en $m_*-1\ge2g+3$. Al caer a $g$, los tres miembros que quedan individuales proceden de al menos dos parejas distintas. Los bloques $L_2,\ldots,L_{g+1}$ terminan en $2g+2$, antes de la individual nueva del final incluso si quedan solo $2g+3$ marcas. Desde $g+1$ con $2g+2$ marcas hay que reservar la apertura del último bloque para que quepan las $g$ parejas iniciales. Con más marcas se puede abrir el primero. La salida de una disposición desplazada con $2g+2$ marcas admite la traslación. Con $2g+1$ marcas en disposición especial se puede volver a trasladar o pasar a cero. Al variar la paridad de $m_*$ no hay conflicto entre bloques de intervalos distintos porque se usa la retícula individual.
- El coste base de PERFIL_BLOQUES hasta la última parte marcada es a lo sumo $r+(r-2)(D+r+3)+1$. Agregar $rC$ unidades es suficiente para todo el desplazamiento acumulado. La diferencia entre $r(D+2r+2)-(r+2)$ y el coste base es $2D+r^2-r+3$, positiva. La cota sobre $n$ permite el gasto adicional y conserva las estimaciones de unidades sueltas y parejas ordinarias.

La prueba cubre la amplitud dos bajo las cotas explícitas. No se usó una búsqueda computacional.
