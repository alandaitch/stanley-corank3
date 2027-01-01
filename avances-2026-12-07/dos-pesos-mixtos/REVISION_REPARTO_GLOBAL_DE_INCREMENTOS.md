# Revisión independiente de Reparto global de incrementos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera lectura

Revisé la prueba candidata de [Reparto global de incrementos](REPARTO_GLOBAL_DE_INCREMENTOS.md) antes de consultar el programa del autor.

- El argumento de series del §2 permite trasladar partes entre filas del mismo color porque el grado de llegada, suma del desplazamiento de la losa y la masa de la fila, es constante. La cantidad de partes adicionales de base cero también es global. Una columna de color uno contribuye una parte en cada fila, de modo que sus ceros como incrementos están determinados por el total de entradas positivas de ese color.
- El núcleo de rango tres del §2 se apoya en el resultado para el caso simple citado allí. La proyección antes de dilatar se sitúa en grados a lo sumo $m-3$, dentro de los de la escalera final de $m$ unos. La dilatación y la traslación en $nw$ llevan el grado maximal a $ma+nw-3$. En rango dos no se necesita núcleo.
- Para el §3, si una cadena tiene $h$ etiquetas, la posición principal empieza con $h+1$ y necesita a lo sumo $h$ depósitos diferentes a su derecha. Las etiquetas estrictas permiten a lo sumo una bajada en cada paso. Cada posición tiene sus unos en un intervalo. Hay que respetar el color del primer uno de cada principal porque antes había valores mayores en esa columna. Lo permite el número de apariciones de dos por color y la primera etiqueta nunca supera $n-2$. Una vez fijados esos unos, en cada intervalo se puede elegir cualquier cantidad de unos de color uno entre el mínimo y el máximo permitidos con un solo cambio. Los dos órdenes de las columnas desdobladas cubren las dos diferencias posibles del prefijo anterior.
- En el §4.1, si un nivel $i\ge2$ sigue pendiente, todos los pagos anteriores de su color allí y en el nivel previo fueron regulares. Para $B$ rectas de su color de tamaño al menos $i+2$, supongamos que ya hubo $B$ pagos. La cota inferior del texto sobre la suma de los primeros $B$ pagos menos la cota superior de $R_i^e$ es $(B-1)(2+iB)/2$ para el primer color e $iB(B-1)/2$ para el segundo. Ambas cantidades son no negativas. Esto descarta tal número de pagos y da el decrecimiento requerido. El intercambio de capacidades al reservar es válido porque la menor capacidad suficiente que se retira deja libre una al menos tan grande como ella, si la asignación previa era distinta.
- En el §4.2 las primeras $L$ reservas ocupan valores consecutivos desde uno. Si el nivel uno coincide con el final de esta lista, su reserva duplicada queda fuera de esas $L$.
- En el §4.3, entre dos capacidades libres cualquier lugar ya retirado fue una reserva. Los cargos de una reserva fija usan capacidades retiradas distintas, también cuando dos reservas corresponden al mismo valor pagado. Para las primeras $L$ no se cargan entre sí, lo que ahorra $\binom L2$. En la primera ronda fallida, si quedan $r\le p$ capacidades libres, su suma es $\binom{r+1}2+X$. La demanda restante queda acotada por
  $$
   \lfloor(n-1)/2\rfloor+\binom J2-\binom L2+p-b.
  $$
  Aplicar $p\le J-L$ da exactamente la hipótesis (1). El lado derecho sería no positivo y la demanda pendiente es positiva.
- Las cotas de incidencia del §5 valen porque las dos rectas mayores son distintas y en rango tres cada punto está en al menos dos rectas. La desigualdad de Cauchy usa $\sum d^2\le(n-K)(n-1)$. La función del intervalo $[2K,K^2]$ tiene derivada segunda $-2K^3/n^3$ y los valores finales indicados.

## Control independiente

Preparé el [programa propio](revision_reparto_global_de_incrementos/comprobar.py) y su [registro](revision_reparto_global_de_incrementos/comprobacion.log) antes de consultar el control del autor. Son comprobaciones finitas, separadas del argumento a mano.

- De uno a seis exteriores recorrí 395 familias etiquetadas de rectas completas, incluidas las restricciones de rango menor. Conservé un representante por lista de tamaños y todas las distribuciones de los dos colores por tamaño. Para cada caso dentro de hipótesis añadí un centro distinto por recta marcada y completé hasta al menos tres centros. Comparé el numerador por las rectas y los puntos de la geometría completa con el obtenido por los tramos de las escaleras y el núcleo. Probé centros colineales con $(a,w)=(2,5)$ y centros uniformes de rango tres con $(a,w)=(3,1)$. Coincidieron 462 series.
- De siete a once exteriores probé 429 listas numéricas que conservan la partición de los pares y varias cotas necesarias sobre tamaños e incidencias. No se presupone realizabilidad. Para los tamaños de tres en adelante probé todas las distribuciones por color y para las parejas probé ninguna, la mitad redondeada hacia abajo y todas las parejas marcadas. Agregué los perfiles de planos de órdenes $2,3,4,5,7$, con un color único a la vez.
- Tras atender una vez los dos colores disponibles, el programa elige primero el de menos niveles pendientes. Hace los depósitos en orden inverso de posición dentro de cada bloque. Reconstruye las columnas de colores fijos y comprueba todas las sumas de fila, las pérdidas por prefijo y los multiconjuntos de entradas por color. En conjunto resultaron 13 975 tablas, de ellas 11 247 con rectas grandes de ambos colores. Se hicieron 13 920 cambios de color. Las 5428 elecciones fuera de (1) se dejaron sin decidir.

## Segunda lectura

Leí el control del autor y cotejé el §7. La enumeración allí asigna colores por multiplicidades de cada tamaño. Las cuentas hasta siete exteriores dan 749 perfiles cubiertos y 107 fuera del criterio. En los perfiles de planos también se ensayan los casos fuera del alcance del teorema, de manera explícita en el registro. Reproduje ambos registros. Sin objeciones pendientes.
